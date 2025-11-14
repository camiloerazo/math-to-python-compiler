# PythonCodeGenerator.py
# Translates IR/TAC to Python 3 executable code

from typing import List, Dict, Any
from .IRGenerator import IRInstruction


class PythonCodeGenerator:
    """Converts IR/TAC instructions to Python 3 code"""
    
    def __init__(self):
        self.indent_level = 0
        self.indent_str = "    "  # 4 spaces
    
    def indent(self):
        """Increase indentation"""
        self.indent_level += 1
    
    def dedent(self):
        """Decrease indentation"""
        if self.indent_level > 0:
            self.indent_level -= 1
    
    def get_indent(self) -> str:
        """Get current indentation string"""
        return self.indent_str * self.indent_level
    
    def generate(self, ir: Dict[str, Any]) -> str:
        """Generate Python 3 code from IR"""
        lines = []
        
        # Add imports for math functions
        lines.append("import math")
        lines.append("try:")
        lines.append("    from sympy import Symbol, diff, integrate, sympify")
        lines.append("except ImportError:")
        lines.append("    # Fallback if sympy is not available")
        lines.append("    def Symbol(name): return name")
        lines.append("    def diff(expr, var): return f'd/d{var}({expr})'")
        lines.append("    def integrate(expr, var): return f'∫({expr})d{var}'")
        lines.append("")
        
        # Generate function definitions first
        functions = ir.get("functions", {})
        for func_name, func_data in functions.items():
            func_code = self.generate_function(func_name, func_data)
            lines.extend(func_code)
            lines.append("")
        
        # Generate main code
        main_instructions = ir.get("main", [])
        if main_instructions:
            main_code = self.generate_instructions(main_instructions)
            lines.extend(main_code)
        
        return "\n".join(lines)
    
    def generate_function(self, func_name: str, func_data: Dict[str, Any]) -> List[str]:
        """Generate Python function definition from IR instructions"""
        lines = []
        
        # Extract function data
        params = func_data.get("params", [])
        instructions = func_data.get("instructions", [])
        
        # Filter out FUNC_START and FUNC_END
        func_body = [inst for inst in instructions 
                    if inst.op not in ("FUNC_START", "FUNC_END")]
        
        # Generate function signature
        param_str = ", ".join(params) if params else ""
        lines.append(f"def {func_name}({param_str}):")
        self.indent()
        
        # Generate function body
        if func_body:
            for inst in func_body:
                code = self.generate_instruction(inst)
                if code:
                    lines.append(self.get_indent() + code)
        else:
            # Empty function body
            lines.append(self.get_indent() + "pass")
        
        self.dedent()
        return lines
    
    def generate_instructions(self, instructions: List[IRInstruction]) -> List[str]:
        """Generate Python code from a list of IR instructions"""
        lines = []
        
        # First pass: find which temp variables are actually used (as arguments or in assignments)
        used_temps = set()
        for inst in instructions:
            # Check if temp is used as an argument
            if inst.arg1 and inst.arg1.startswith('t'):
                used_temps.add(inst.arg1)
            if inst.arg2 and inst.arg2.startswith('t'):
                used_temps.add(inst.arg2)
            # Check if temp is assigned to a variable (used as source)
            if inst.op == "ASSIGN" and inst.arg1 and inst.arg1.startswith('t'):
                used_temps.add(inst.arg1)
            # Check if temp is used in function call arguments (arg2 contains comma-separated args)
            if inst.op == "CALL" and inst.arg2:
                args = inst.arg2.split(",") if inst.arg2 else []
                for arg in args:
                    arg = arg.strip()
                    if arg.startswith('t'):
                        used_temps.add(arg)
        
        # Second pass: generate code, optimizing unused function call results
        for inst in instructions:
            # Optimize: if CALL result is unused temp, just call without assignment
            if inst.op == "CALL" and inst.result and inst.result.startswith('t') and inst.result not in used_temps:
                args = inst.arg2.split(",") if inst.arg2 else []
                args_str = ", ".join([self.format_value(a.strip()) for a in args if a.strip()])
                code = f"{inst.arg1}({args_str})"
                lines.append(code)
            else:
                code = self.generate_instruction(inst)
                if code:
                    lines.append(code)
        
        return lines
    
    def generate_instruction(self, inst: IRInstruction) -> str:
        """Generate Python code for a single IR instruction"""
        op = inst.op
        arg1 = inst.arg1
        arg2 = inst.arg2
        result = inst.result
        
        if op == "ASSIGN":
            # result = arg1
            return f"{result} = {self.format_value(arg1)}"
        
        elif op == "ADD":
            # result = arg1 + arg2
            return f"{result} = {self.format_value(arg1)} + {self.format_value(arg2)}"
        
        elif op == "SUB":
            # result = arg1 - arg2
            return f"{result} = {self.format_value(arg1)} - {self.format_value(arg2)}"
        
        elif op == "MUL":
            # result = arg1 * arg2
            return f"{result} = {self.format_value(arg1)} * {self.format_value(arg2)}"
        
        elif op == "DIV":
            # result = arg1 / arg2
            return f"{result} = {self.format_value(arg1)} / {self.format_value(arg2)}"
        
        elif op == "POW":
            # result = arg1 ** arg2
            return f"{result} = {self.format_value(arg1)} ** {self.format_value(arg2)}"
        
        elif op == "PRINT":
            # print(arg1)
            return f"print({self.format_value(arg1)})"
        
        elif op == "CALL":
            # result = func_name(arg1, arg2, ...)
            args = arg2.split(",") if arg2 else []
            args_str = ", ".join([self.format_value(a.strip()) for a in args if a.strip()])
            return f"{result} = {arg1}({args_str})"
        
        elif op == "SIN":
            # result = math.sin(arg1)
            return f"{result} = math.sin({self.format_value(arg1)})"
        
        elif op == "COS":
            # result = math.cos(arg1)
            return f"{result} = math.cos({self.format_value(arg1)})"
        
        elif op == "TAN":
            # result = math.tan(arg1)
            return f"{result} = math.tan({self.format_value(arg1)})"
        
        elif op == "LOG":
            # result = math.log10(arg1)
            return f"{result} = math.log10({self.format_value(arg1)})"
        
        elif op == "LN":
            # result = math.log(arg1)
            return f"{result} = math.log({self.format_value(arg1)})"
        
        elif op == "SQRT":
            # result = math.sqrt(arg1)
            return f"{result} = math.sqrt({self.format_value(arg1)})"
        
        elif op == "ABS":
            # result = abs(arg1)
            return f"{result} = abs({self.format_value(arg1)})"
        
        elif op == "DERIV":
            # result = derivative of arg1 with respect to arg2
            # Note: This is a simplified version. For full symbolic differentiation,
            # you'd need to build the expression tree properly from the AST
            # Use the expression value directly instead of converting temp name to string
            expr_str = self.format_value(arg1)
            var_name = arg2
            # Use the variable/expression directly - if it's a temp, it contains the numeric value
            # For symbolic math, we'd need the original expression, but for now use the value
            return f"{result} = diff({expr_str}, Symbol('{var_name}'))"
        
        elif op == "INTEGRAL":
            # result = integral of arg1 with respect to arg2
            # Note: This is a simplified version. For full symbolic integration,
            # you'd need to build the expression tree properly from the AST
            # Use the expression value directly instead of converting temp name to string
            expr_str = self.format_value(arg1)
            var_name = arg2
            return f"{result} = integrate({expr_str}, Symbol('{var_name}'))"
        
        elif op == "RETURN":
            # return arg1
            return f"return {self.format_value(arg1)}"
        
        elif op == "FUNC_START":
            # Function start - handled separately
            return None
        
        elif op == "FUNC_END":
            # Function end - handled separately
            return None
        
        else:
            # Unknown operation
            return f"# Unknown operation: {op}"
    
    def format_value(self, value: str) -> str:
        """Format a value for Python code generation"""
        if value is None:
            return "None"
        
        # If it's a number (can be converted to float), return as-is
        try:
            float(value)
            return value
        except (ValueError, TypeError):
            pass
        
        # Otherwise, it's a variable or expression
        return value

