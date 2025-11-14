# main.py - Compiler pipeline: Lexing -> Parsing -> Semantic Analysis -> Code Generation
from antlr4 import FileStream, CommonTokenStream
from generated.MathLangLexer import MathLangLexer
from generated.MathLangParser import MathLangParser
from semantic_analizer.SemanticVisitor import SemanticVisitor
from code_generator.IRGenerator import IRGenerator
from code_generator.PythonCodeGenerator import PythonCodeGenerator
import sys
import os
import glob

def compile_file(input_file, output_file, verbose=False):
    """Compile a single MathLang file to Python"""
    if not os.path.exists(input_file):
        print(f"Error: File '{input_file}' not found.")
        return False
    
    # Step 1: Lexing and Parsing
    if verbose:
        print(f"\n{'='*60}")
        print(f"Processing: {input_file}")
        print(f"{'='*60}")
    print(f"Reading from {input_file}...")
    try:
        input_stream = FileStream(input_file, encoding='utf-8')
        lexer = MathLangLexer(input_stream)
        tokens = CommonTokenStream(lexer)
        parser = MathLangParser(tokens)
        tree = parser.program()
    except Exception as e:
        print(f"Error during parsing: {e}")
        if verbose:
            import traceback
            traceback.print_exc()
        return False
    
    # Step 2: Semantic Analysis
    print("Performing semantic analysis...")
    semantic_visitor = SemanticVisitor()
    semantic_visitor.visitProgram(tree)
    
    if semantic_visitor.errors:
        print("\nSemantic errors found:")
        for e in semantic_visitor.errors:
            print(" -", e)
        print("\nCode generation aborted due to semantic errors.")
        return False
    
    if semantic_visitor.warnings:
        print("\nWarnings:")
        for w in semantic_visitor.warnings:
            print(" -", w)
    
    print("No semantic errors detected.")
    
    # Step 3: Code Generation (IR/TAC)
    if verbose:
        print("\nGenerating Intermediate Representation (IR/TAC)...")
    try:
        ir_generator = IRGenerator()
        # Call visitProgram directly
        ir_generator.visitProgram(tree)
        ir = ir_generator.get_ir()
        if verbose:
            print(f"Generated IR - main: {len(ir.get('main', []))} instructions, functions: {len(ir.get('functions', {}))}")
    except Exception as e:
        print(f"Error during IR generation: {e}")
        if verbose:
            import traceback
            traceback.print_exc()
        return False
    
    # Step 4: Python Code Generation
    if verbose:
        print("\nGenerating Python 3 code...")
    try:
        python_generator = PythonCodeGenerator()
        python_code = python_generator.generate(ir)
        if verbose:
            print(f"Generated {len(python_code.split(chr(10)))} lines of Python code")
    except Exception as e:
        print(f"Error during Python code generation: {e}")
        if verbose:
            import traceback
            traceback.print_exc()
        return False
    
    # Step 5: Write output
    print(f"Writing generated code to {output_file}...")
    try:
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(python_code)
        print(f"✓ Code generation complete! Output written to {output_file}")
        return True
    except Exception as e:
        print(f"Error writing output file: {e}")
        return False

def show_menu():
    """Display the main menu"""
    print("\n" + "="*60)
    print("MathLang Compiler - Code Generation System")
    print("="*60)
    print("1. Compile test_input.txt (comprehensive test)")
    print("2. Compile a custom .txt file")
    print("3. Run all test files (test1-test6 + test_input)")
    print("4. Exit")
    print("="*60)

def get_test_files():
    """Get list of all test files"""
    test_files = []
    # Look for test files
    for i in range(1, 7):
        test_file = f"test{i}_*.txt"
        matches = glob.glob(test_file)
        if matches:
            test_files.extend(matches)
    
    # Add test_input.txt if it exists
    if os.path.exists("test_input.txt"):
        test_files.append("test_input.txt")
    
    return sorted(test_files)

def main():
    # Check for command line arguments (for backward compatibility)
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else "output.py"
        compile_file(input_file, output_file, verbose=True)
        return
    
    # Interactive menu
    while True:
        show_menu()
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            # Compile test_input.txt
            if os.path.exists("test_input.txt"):
                compile_file("test_input.txt", "output.py", verbose=False)
                print("\nYou can run the generated code with: python output.py")
            else:
                print("Error: test_input.txt not found.")
        
        elif choice == "2":
            # Compile custom file
            filename = input("Enter the .txt filename (e.g., test1_simple.txt): ").strip()
            if not filename.endswith('.txt'):
                filename += '.txt'
            
            # Generate output filename
            base_name = os.path.splitext(filename)[0]
            output_file = f"output_{base_name}.py"
            
            compile_file(filename, output_file, verbose=False)
            print(f"\nYou can run the generated code with: python {output_file}")
        
        elif choice == "3":
            # Run all test files
            test_files = get_test_files()
            
            if not test_files:
                print("No test files found!")
                continue
            
            print(f"\nFound {len(test_files)} test file(s):")
            for i, test_file in enumerate(test_files, 1):
                print(f"  {i}. {test_file}")
            
            confirm = input("\nProceed with compiling all? (y/n): ").strip().lower()
            if confirm != 'y':
                continue
            
            print("\n" + "="*60)
            print("Batch Compilation")
            print("="*60)
            
            success_count = 0
            for test_file in test_files:
                # Generate output filename
                base_name = os.path.splitext(test_file)[0]
                # Remove 'test' prefix and clean up
                if base_name.startswith('test'):
                    output_name = base_name.replace('test', 'output_for_test', 1)
                    if output_name == 'output_for_test_input':
                        output_name = 'output'
                else:
                    output_name = f"output_{base_name}"
                output_file = f"{output_name}.py"
                
                print(f"\n[{test_file}] -> [{output_file}]")
                if compile_file(test_file, output_file, verbose=False):
                    success_count += 1
                else:
                    print(f"  ✗ Failed to compile {test_file}")
            
            print("\n" + "="*60)
            print(f"Batch compilation complete: {success_count}/{len(test_files)} successful")
            print("="*60)
        
        elif choice == "4":
            print("Exiting...")
            break
        
        else:
            print("Invalid choice. Please enter 1-4.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
