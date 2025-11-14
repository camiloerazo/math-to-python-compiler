# IRGenerator.py
# Generates Intermediate Representation (IR) / Three Address Code (TAC) from AST

from typing import List, Dict, Optional, Any
from generated.MathLangVisitor import MathLangVisitor
from generated.MathLangParser import MathLangParser


class IRInstruction:
    """Represents a single TAC instruction"""
    def __init__(self, op: str, arg1: Optional[str] = None, 
                 arg2: Optional[str] = None, result: Optional[str] = None,
                 label: Optional[str] = None):
        self.op = op  # operation: ASSIGN, ADD, SUB, MUL, DIV, POW, CALL, PRINT, etc.
        self.arg1 = arg1
        self.arg2 = arg2
        self.result = result
        self.label = label  # for function definitions
    
    def __repr__(self):
        if self.label:
            return f"{self.label}: {self.op}({self.arg1}, {self.arg2}, {self.result})"
        if self.result:
            if self.arg2 is not None:
                return f"{self.result} = {self.op}({self.arg1}, {self.arg2})"
            elif self.arg1 is not None:
                return f"{self.result} = {self.op}({self.arg1})"
            else:
                return f"{self.result} = {self.op}()"
        else:
            if self.arg1:
                return f"{self.op}({self.arg1})"
            return f"{self.op}()"


class IRGenerator(MathLangVisitor):
    """Generates Three Address Code (TAC) from the AST"""
    
    def __init__(self):
        super().__init__()
        self.instructions: List[IRInstruction] = []
        self.temp_counter = 0
        self.label_counter = 0
        self.function_definitions: Dict[str, Dict[str, Any]] = {}  # {name: {"params": [...], "instructions": [...]}}
        self.current_function: Optional[str] = None
        self.current_function_instructions: List[IRInstruction] = []
        self.current_function_params: List[str] = []
        self.last_expression_result: Optional[str] = None  # Track last expression in function for implicit return
        self.has_explicit_return: bool = False  # Track if function has explicit return
    
    def new_temp(self) -> str:
        """Generate a new temporary variable name"""
        temp = f"t{self.temp_counter}"
        self.temp_counter += 1
        return temp
    
    def new_label(self) -> str:
        """Generate a new label name"""
        label = f"L{self.label_counter}"
        self.label_counter += 1
        return label
    
    def emit(self, instruction: IRInstruction):
        """Emit an instruction to the current instruction list"""
        if self.current_function:
            self.current_function_instructions.append(instruction)
        else:
            self.instructions.append(instruction)
    
    # -------------- Program -------------- 
    def visitProgram(self, ctx: MathLangParser.ProgramContext):
        statements = ctx.statement()
        for stmt in statements:
            # Call visitStatement directly since self.visit() isn't routing correctly
            self.visitStatement(stmt)
        return None
    
    # -------------- Statement -------------- 
    def visitStatement(self, ctx: MathLangParser.StatementContext):
        # Route to the appropriate visit method based on statement type
        if ctx.declaration():
            decl_ctx = ctx.declaration()
            return self.visitDeclaration(decl_ctx)
        elif ctx.assignment():
            assign_ctx = ctx.assignment()
            return self.visitAssignment(assign_ctx)
        elif ctx.function():
            func_ctx = ctx.function()
            return self.visitFunction(func_ctx)
        elif ctx.printStmt():
            print_ctx = ctx.printStmt()
            return self.visitPrintStmt(print_ctx)
        elif ctx.returnStmt():
            return_ctx = ctx.returnStmt()
            return self.visitReturnStmt(return_ctx)
        elif ctx.exprStmt():
            expr_ctx = ctx.exprStmt()
            return self.visitExprStmt(expr_ctx)
        return None
    
    # -------------- Declarations -------------- 
    def visitDeclaration(self, ctx: MathLangParser.DeclarationContext):
        var_name = ctx.ID().getText()
        
        if ctx.expr():
            # var x = expr;
            expr_ctx = ctx.expr()
            result_temp = self.visitExpr(expr_ctx)
            self.emit(IRInstruction("ASSIGN", arg1=result_temp, result=var_name))
        else:
            # var x;
            # Initialize to 0 in Python
            self.emit(IRInstruction("ASSIGN", arg1="0", result=var_name))
        return None
    
    # -------------- Assignments -------------- 
    def visitAssignment(self, ctx: MathLangParser.AssignmentContext):
        var_name = ctx.ID().getText()
        expr_ctx = ctx.expr()
        result_temp = self.visitExpr(expr_ctx)
        self.emit(IRInstruction("ASSIGN", arg1=result_temp, result=var_name))
        # Track assignment result for implicit return
        if self.current_function:
            self.last_expression_result = var_name
        return None
    
    # -------------- Expression Statement -------------- 
    def visitExprStmt(self, ctx: MathLangParser.ExprStmtContext):
        # Evaluate expression but don't store result
        # However, track it for implicit return in functions
        expr_ctx = ctx.expr()
        result_temp = self.visitExpr(expr_ctx)
        if self.current_function and result_temp:
            self.last_expression_result = result_temp
        return None
    
    # -------------- Return Statement -------------- 
    def visitReturnStmt(self, ctx: MathLangParser.ReturnStmtContext):
        self.has_explicit_return = True
        if ctx.expr():
            expr_ctx = ctx.expr()
            result_temp = self.visitExpr(expr_ctx)
            self.emit(IRInstruction("RETURN", arg1=result_temp))
        else:
            # Return None
            self.emit(IRInstruction("RETURN", arg1="None"))
        return None
    
    # -------------- Expression Tree -------------- 
    def visitExpr(self, ctx: MathLangParser.ExprContext):
        """Handle addition and subtraction"""
        # Check if this is a binary operation (has operator) or just a term
        if ctx.getChildCount() == 1:
            # Single term
            term_ctx = ctx.term()
            return self.visitTerm(term_ctx)
        
        # Binary operation: expr op term
        expr_ctx = ctx.expr()
        term_ctx = ctx.term()
        left_temp = self.visitExpr(expr_ctx)
        right_temp = self.visitTerm(term_ctx)
        result_temp = self.new_temp()
        
        op = ctx.getChild(1).getText()
        if op == '+':
            self.emit(IRInstruction("ADD", arg1=left_temp, arg2=right_temp, result=result_temp))
        elif op == '-':
            self.emit(IRInstruction("SUB", arg1=left_temp, arg2=right_temp, result=result_temp))
        
        return result_temp
    
    def visitTerm(self, ctx: MathLangParser.TermContext):
        """Handle multiplication and division"""
        if ctx.getChildCount() == 1:
            # Single power
            power_ctx = ctx.power()
            return self.visitPower(power_ctx)
        
        # Binary operation: term op power
        term_ctx = ctx.term()
        power_ctx = ctx.power()
        left_temp = self.visitTerm(term_ctx)
        right_temp = self.visitPower(power_ctx)
        result_temp = self.new_temp()
        
        op = ctx.getChild(1).getText()
        if op == '*':
            self.emit(IRInstruction("MUL", arg1=left_temp, arg2=right_temp, result=result_temp))
        elif op == '/':
            self.emit(IRInstruction("DIV", arg1=left_temp, arg2=right_temp, result=result_temp))
        
        return result_temp
    
    def visitPower(self, ctx: MathLangParser.PowerContext):
        """Handle exponentiation"""
        # Check if there's a second factor (exponentiation)
        factors = ctx.factor()
        if len(factors) == 1:
            # Single factor (no exponentiation)
            factor_ctx = factors[0]
            return self.visitFactor(factor_ctx)
        
        # Binary operation: factor ^ factor
        left_temp = self.visitFactor(factors[0])
        right_temp = self.visitFactor(factors[1])
        result_temp = self.new_temp()
        
        self.emit(IRInstruction("POW", arg1=left_temp, arg2=right_temp, result=result_temp))
        return result_temp
    
    def visitFactor(self, ctx: MathLangParser.FactorContext):
        """Handle factors: numbers, variables, parentheses, function calls, etc."""
        if ctx.NUMBER():
            # Return the number directly (no temp needed for literals)
            return ctx.NUMBER().getText()
        elif ctx.ID():
            # Variable reference
            return ctx.ID().getText()
        elif ctx.expr():
            # Parenthesized expression
            expr_ctx = ctx.expr()
            return self.visitExpr(expr_ctx)
        elif ctx.funcCall():
            func_call_ctx = ctx.funcCall()
            return self.visitFuncCall(func_call_ctx)
        elif ctx.derivative():
            deriv_ctx = ctx.derivative()
            return self.visitDerivative(deriv_ctx)
        elif ctx.integral():
            integral_ctx = ctx.integral()
            return self.visitIntegral(integral_ctx)
        elif ctx.commonFunc():
            common_func_ctx = ctx.commonFunc()
            return self.visitCommonFunc(common_func_ctx)
        return None
    
    # -------------- Function Declaration -------------- 
    def visitFunction(self, ctx: MathLangParser.FunctionContext):
        func_name = ctx.ID().getText()
        
        # Save current state
        old_function = self.current_function
        old_instructions = self.current_function_instructions
        old_params = self.current_function_params
        
        # Start new function
        self.current_function = func_name
        self.current_function_instructions = []
        self.has_explicit_return = False
        self.last_expression_result = None
        
        # Get parameters
        params = []
        if ctx.paramList():
            params = [p.getText() for p in ctx.paramList().ID()]
        self.current_function_params = params
        
        # Emit function start label
        func_label = f"func_{func_name}"
        self.emit(IRInstruction("FUNC_START", label=func_label))
        
        # Process function body
        statements = ctx.statement()
        for stmt in statements:
            # Call visitStatement directly since self.visit() isn't routing correctly
            self.visitStatement(stmt)
        
        # If no explicit return, return the last expression result (if any)
        if not self.has_explicit_return:
            if self.last_expression_result:
                self.emit(IRInstruction("RETURN", arg1=self.last_expression_result))
            else:
                # Return None if no return value
                self.emit(IRInstruction("RETURN", arg1="None"))
        
        # Emit function end
        self.emit(IRInstruction("FUNC_END"))
        
        # Save function definition with parameters
        self.function_definitions[func_name] = {
            "params": params,
            "instructions": self.current_function_instructions.copy()
        }
        
        # Restore state
        self.current_function = old_function
        self.current_function_instructions = old_instructions
        self.current_function_params = old_params
        
        return None
    
    # -------------- Function Call -------------- 
    def visitFuncCall(self, ctx: MathLangParser.FuncCallContext):
        func_name = ctx.ID().getText()
        
        # Evaluate arguments
        args = []
        if ctx.argList():
            for arg_expr in ctx.argList().expr():
                arg_temp = self.visitExpr(arg_expr)
                args.append(arg_temp)
        
        # Generate call instruction
        result_temp = self.new_temp()
        args_str = ",".join(args) if args else ""
        self.emit(IRInstruction("CALL", arg1=func_name, arg2=args_str, result=result_temp))
        
        return result_temp
    
    # -------------- Print Statement -------------- 
    def visitPrintStmt(self, ctx: MathLangParser.PrintStmtContext):
        expr_ctx = ctx.expr()
        result_temp = self.visitExpr(expr_ctx)
        self.emit(IRInstruction("PRINT", arg1=result_temp))
        return None
    
    # -------------- Derivative -------------- 
    def visitDerivative(self, ctx: MathLangParser.DerivativeContext):
        # For now, we'll use a placeholder function
        # In a real implementation, you might use sympy or similar
        expr_ctx = ctx.expr()
        expr_temp = self.visitExpr(expr_ctx)
        var_name = ctx.ID().getText()
        result_temp = self.new_temp()
        
        # Emit derivative call
        self.emit(IRInstruction("DERIV", arg1=expr_temp, arg2=var_name, result=result_temp))
        return result_temp
    
    # -------------- Integral -------------- 
    def visitIntegral(self, ctx: MathLangParser.IntegralContext):
        # For now, we'll use a placeholder function
        expr_ctx = ctx.expr()
        expr_temp = self.visitExpr(expr_ctx)
        var_name = ctx.ID().getText()
        result_temp = self.new_temp()
        
        # Emit integral call
        self.emit(IRInstruction("INTEGRAL", arg1=expr_temp, arg2=var_name, result=result_temp))
        return result_temp
    
    # -------------- Common Math Functions -------------- 
    def visitCommonFunc(self, ctx: MathLangParser.CommonFuncContext):
        func_name = ctx.getChild(0).getText()  # sin, cos, tan, etc.
        expr_ctx = ctx.expr()
        expr_temp = self.visitExpr(expr_ctx)
        result_temp = self.new_temp()
        
        # Map to uppercase for IR
        func_upper = func_name.upper()
        self.emit(IRInstruction(func_upper, arg1=expr_temp, result=result_temp))
        return result_temp
    
    def get_ir(self) -> Dict[str, Any]:
        """Get the complete IR representation"""
        return {
            "main": self.instructions,
            "functions": self.function_definitions
        }

