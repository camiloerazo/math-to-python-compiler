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
            self.visit(stmt)
        return None

    # -------------- Declarations --------------
    def visitDeclaration(self, ctx: MathLangParser.DeclarationContext):
        var_name = ctx.ID().getText()
        if not self.table.insert(var_name, Symbol(var_name, kind="var")):
            self.error(ctx, f"Variable '{var_name}' already declared.")

        if ctx.expr():
            self.visit(ctx.expr())
        return None

    # -------------- Assignments --------------
    def visitAssignment(self, ctx: MathLangParser.AssignmentContext):
        var_name = ctx.ID().getText()
        symbol = self.table.lookup(var_name)
        if symbol is None:
            self.error(ctx, f"Variable '{var_name}' not declared before assignment.")
        self.visit(ctx.expr())
        return None

    # -------------- Expression Statement --------------
    def visitExprStmt(self, ctx: MathLangParser.ExprStmtContext):
        self.visit(ctx.expr())
        return None

    # -------------- Expression Tree --------------
    def visitExpr(self, ctx: MathLangParser.ExprContext):
        for child in ctx.getChildren():
            self.visit(child)
        return None

    def visitTerm(self, ctx: MathLangParser.TermContext):
        for child in ctx.getChildren():
            self.visit(child)
        return None

    def visitPower(self, ctx: MathLangParser.PowerContext):
        for child in ctx.getChildren():
            self.visit(child)
        return None

    def visitFactor(self, ctx: MathLangParser.FactorContext):
        if ctx.NUMBER():
            return None
        elif ctx.ID():
            var_name = ctx.ID().getText()
            if not self.table.lookup(var_name):
                self.error(ctx, f"Variable '{var_name}' not declared.")
        elif ctx.expr():
            self.visit(ctx.expr())
        elif ctx.funcCall():
            self.visit(ctx.funcCall())
        elif ctx.derivative():
            self.visit(ctx.derivative())
        elif ctx.integral():
            self.visit(ctx.integral())
        elif ctx.commonFunc():
            self.visit(ctx.commonFunc())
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
            self.visit(stmt)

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
                self.visit(a)

        expected_arity = func_symbol.info.get("arity", 0)
        if arg_count != expected_arity:
            self.error(
                ctx,
                f"Function '{func_name}' called with {arg_count} args, expected {expected_arity}.",
            )
        return None

    # -------------- Print Statement -------------- 
    def visitPrintStmt(self, ctx: MathLangParser.PrintStmtContext):
        self.visit(ctx.expr())
        return None

    # -------------- Return Statement -------------- 
    def visitReturnStmt(self, ctx: MathLangParser.ReturnStmtContext):
        if ctx.expr():
            self.visit(ctx.expr())
        return None

    # -------------- Derivative / Integral --------------
    def visitDerivative(self, ctx: MathLangParser.DerivativeContext):
        self.visit(ctx.expr())
        var_name = ctx.ID().getText()
        if not self.table.lookup(var_name):
            self.warn(ctx, f"Variable '{var_name}' used in derivative not declared.")
        return None

    def visitIntegral(self, ctx: MathLangParser.IntegralContext):
        self.visit(ctx.expr())
        var_name = ctx.ID().getText()
        if not self.table.lookup(var_name):
            self.warn(ctx, f"Variable '{var_name}' used in integral not declared.")
        return None

    # -------------- Common Math Functions --------------
    def visitCommonFunc(self, ctx: MathLangParser.CommonFuncContext):
        self.visit(ctx.expr())
        return None
