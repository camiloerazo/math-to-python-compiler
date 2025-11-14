# SemanticVisitor.py
from typing import Optional
from generated.MathLangVisitor import MathLangVisitor
from generated.MathLangParser import MathLangParser
from .SymbolTable import SymbolTable, Symbol


class SemanticVisitor(MathLangVisitor):
    def __init__(self):
        super().__init__()
        self.table = SymbolTable()
        self.errors = []
        self.warnings = []

    # -------------- Utility helpers --------------
    def error(self, ctx, message: str):
        line = getattr(ctx.start, "line", "?")
        self.errors.append(f"[Line {line}] Semantic Error: {message}")

    def warn(self, ctx, message: str):
        line = getattr(ctx.start, "line", "?")
        self.warnings.append(f"[Line {line}] Warning: {message}")

    # -------------- Program --------------
    def visitProgram(self, ctx: MathLangParser.ProgramContext):
        for stmt in ctx.statement():
            self.visitStatement(stmt)
        return None

    # -------------- Statement --------------
    def visitStatement(self, ctx: MathLangParser.StatementContext):
        # Route to the appropriate visit method based on statement type
        if ctx.declaration():
            return self.visitDeclaration(ctx.declaration())
        elif ctx.assignment():
            return self.visitAssignment(ctx.assignment())
        elif ctx.function():
            return self.visitFunction(ctx.function())
        elif ctx.printStmt():
            return self.visitPrintStmt(ctx.printStmt())
        elif ctx.returnStmt():
            return self.visitReturnStmt(ctx.returnStmt())
        elif ctx.exprStmt():
            return self.visitExprStmt(ctx.exprStmt())
        return None

    # -------------- Declarations --------------
    def visitDeclaration(self, ctx: MathLangParser.DeclarationContext):
        var_name = ctx.ID().getText()
        if not self.table.insert(var_name, Symbol(var_name, kind="var")):
            self.error(ctx, f"Variable '{var_name}' already declared.")

        if ctx.expr():
            self.visitExpr(ctx.expr())
        return None

    # -------------- Assignments --------------
    def visitAssignment(self, ctx: MathLangParser.AssignmentContext):
        var_name = ctx.ID().getText()
        symbol = self.table.lookup(var_name)
        if symbol is None:
            self.error(ctx, f"Variable '{var_name}' not declared before assignment.")
        self.visitExpr(ctx.expr())
        return None

    # -------------- Expression Statement --------------
    def visitExprStmt(self, ctx: MathLangParser.ExprStmtContext):
        self.visitExpr(ctx.expr())
        return None

    # -------------- Expression Tree --------------
    def visitExpr(self, ctx: MathLangParser.ExprContext):
        # Check if this is a binary operation or just a term
        if ctx.getChildCount() == 1:
            # Single term
            if ctx.term():
                self.visitTerm(ctx.term())
        else:
            # Binary operation: expr op term
            if ctx.expr():
                self.visitExpr(ctx.expr())
            if ctx.term():
                self.visitTerm(ctx.term())
        return None

    def visitTerm(self, ctx: MathLangParser.TermContext):
        # Check if this is a binary operation or just a power
        if ctx.getChildCount() == 1:
            # Single power
            if ctx.power():
                self.visitPower(ctx.power())
        else:
            # Binary operation: term op power
            if ctx.term():
                self.visitTerm(ctx.term())
            if ctx.power():
                self.visitPower(ctx.power())
        return None

    def visitPower(self, ctx: MathLangParser.PowerContext):
        # Visit all factors (can be 1 or 2 for exponentiation)
        factors = ctx.factor()
        for factor in factors:
            self.visitFactor(factor)
        return None

    def visitFactor(self, ctx: MathLangParser.FactorContext):
        if ctx.NUMBER():
            return None
        elif ctx.ID():
            var_name = ctx.ID().getText()
            symbol = self.table.lookup(var_name)
            if symbol is None:
                self.error(ctx, f"Variable '{var_name}' not declared.")
        elif ctx.expr():
            self.visitExpr(ctx.expr())
        elif ctx.funcCall():
            self.visitFuncCall(ctx.funcCall())
        elif ctx.derivative():
            self.visitDerivative(ctx.derivative())
        elif ctx.integral():
            self.visitIntegral(ctx.integral())
        elif ctx.commonFunc():
            self.visitCommonFunc(ctx.commonFunc())
        return None

    # -------------- Function Declaration --------------
    def visitFunction(self, ctx: MathLangParser.FunctionContext):
        func_name = ctx.ID().getText()

        if not self.table.insert(func_name, Symbol(func_name, kind="func")):
            self.error(ctx, f"Function '{func_name}' already declared.")
            return None

        # Register function info
        params = []
        if ctx.paramList():
            params = [p.getText() for p in ctx.paramList().ID()]
        func_symbol = self.table.lookup(func_name)
        func_symbol.info = {"params": params, "arity": len(params)}

        # Enter new scope for function body
        self.table.enter_scope()
        for p in params:
            self.table.insert(p, Symbol(p, kind="var"))

        for stmt in ctx.statement():
            self.visitStatement(stmt)

        self.table.exit_scope()
        return None

    # -------------- Function Call --------------
    def visitFuncCall(self, ctx: MathLangParser.FuncCallContext):
        func_name = ctx.ID().getText()
        func_symbol = self.table.lookup(func_name)
        if func_symbol is None:
            self.error(ctx, f"Function '{func_name}' not declared.")
            return None

        if func_symbol.kind != "func":
            self.error(ctx, f"'{func_name}' is not a function.")
            return None

        # Count args
        arg_count = 0
        if ctx.argList():
            args = ctx.argList().expr()
            arg_count = len(args)
            for a in args:
                self.visitExpr(a)

        expected_arity = func_symbol.info.get("arity", 0)
        if arg_count != expected_arity:
            self.error(
                ctx,
                f"Function '{func_name}' called with {arg_count} args, expected {expected_arity}.",
            )
        return None

    # -------------- Print Statement --------------
    def visitPrintStmt(self, ctx: MathLangParser.PrintStmtContext):
        self.visitExpr(ctx.expr())
        return None

    # -------------- Return Statement --------------
    def visitReturnStmt(self, ctx: MathLangParser.ReturnStmtContext):
        if ctx.expr():
            self.visitExpr(ctx.expr())
        return None

    # -------------- Derivative / Integral --------------
    def visitDerivative(self, ctx: MathLangParser.DerivativeContext):
        self.visitExpr(ctx.expr())
        var_name = ctx.ID().getText()
        symbol = self.table.lookup(var_name)
        if symbol is None:
            self.error(ctx, f"Variable '{var_name}' used in derivative not declared.")
        elif symbol.kind != "var":
            self.error(ctx, f"'{var_name}' is not a variable (cannot be used in derivative).")
        return None

    def visitIntegral(self, ctx: MathLangParser.IntegralContext):
        self.visitExpr(ctx.expr())
        var_name = ctx.ID().getText()
        symbol = self.table.lookup(var_name)
        if symbol is None:
            self.error(ctx, f"Variable '{var_name}' used in integral not declared.")
        elif symbol.kind != "var":
            self.error(ctx, f"'{var_name}' is not a variable (cannot be used in integral).")
        return None

    # -------------- Common Math Functions --------------
    def visitCommonFunc(self, ctx: MathLangParser.CommonFuncContext):
        self.visitExpr(ctx.expr())
        return None
