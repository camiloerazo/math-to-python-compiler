# Code Generator Module

This module implements Intermediate Representation (IR) / Three Address Code (TAC) generation and translation to Python 3.

## Components

### IRGenerator.py
Generates Three Address Code (TAC) from the Abstract Syntax Tree (AST). It visits the AST and produces a sequence of TAC instructions including:
- Arithmetic operations (ADD, SUB, MUL, DIV, POW)
- Variable assignments (ASSIGN)
- Function definitions and calls (FUNC_START, FUNC_END, CALL)
- Print statements (PRINT)
- Math functions (SIN, COS, TAN, LOG, LN, SQRT, ABS)
- Calculus operations (DERIV, INTEGRAL)

### PythonCodeGenerator.py
Translates IR/TAC instructions to executable Python 3 code. It:
- Generates Python function definitions
- Translates TAC instructions to Python statements
- Handles expressions, control structures, and function calls
- Produces executable Python 3 code

## Usage

The code generation is integrated into the main compiler pipeline in `main.py`:

```python
python main.py [input_file] [output_file]
```

Example:
```bash
python main.py test_input.txt output.py
```

## Features

- **Expressions**: Arithmetic operations, parentheses, function calls
- **Variables**: Declaration and assignment
- **Functions**: Function definitions with parameters and function calls
- **Control Structures**: (Currently limited to sequential execution)
- **Math Functions**: sin, cos, tan, log, ln, sqrt, abs
- **Calculus**: Derivatives and integrals (using sympy)

## Generated Code Structure

The generated Python code includes:
1. Import statements for math and sympy
2. Function definitions (if any)
3. Main program code

## Notes

- Derivatives and integrals use sympy for symbolic computation
- The generated code is executable Python 3 code
- Temporary variables are generated automatically during IR generation

