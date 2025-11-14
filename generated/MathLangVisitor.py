# Generated from MathLang.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .MathLangParser import MathLangParser
else:
    from MathLangParser import MathLangParser

# This class defines a complete generic visitor for a parse tree produced by MathLangParser.

class MathLangVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by MathLangParser#program.
    def visitProgram(self, ctx:MathLangParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MathLangParser#statement.
    def visitStatement(self, ctx:MathLangParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MathLangParser#declaration.
    def visitDeclaration(self, ctx:MathLangParser.DeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MathLangParser#assignment.
    def visitAssignment(self, ctx:MathLangParser.AssignmentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MathLangParser#exprStmt.
    def visitExprStmt(self, ctx:MathLangParser.ExprStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MathLangParser#expr.
    def visitExpr(self, ctx:MathLangParser.ExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MathLangParser#term.
    def visitTerm(self, ctx:MathLangParser.TermContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MathLangParser#power.
    def visitPower(self, ctx:MathLangParser.PowerContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MathLangParser#factor.
    def visitFactor(self, ctx:MathLangParser.FactorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MathLangParser#function.
    def visitFunction(self, ctx:MathLangParser.FunctionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MathLangParser#paramList.
    def visitParamList(self, ctx:MathLangParser.ParamListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MathLangParser#funcCall.
    def visitFuncCall(self, ctx:MathLangParser.FuncCallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MathLangParser#argList.
    def visitArgList(self, ctx:MathLangParser.ArgListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MathLangParser#printStmt.
    def visitPrintStmt(self, ctx:MathLangParser.PrintStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MathLangParser#returnStmt.
    def visitReturnStmt(self, ctx:MathLangParser.ReturnStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MathLangParser#derivative.
    def visitDerivative(self, ctx:MathLangParser.DerivativeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MathLangParser#integral.
    def visitIntegral(self, ctx:MathLangParser.IntegralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MathLangParser#commonFunc.
    def visitCommonFunc(self, ctx:MathLangParser.CommonFuncContext):
        return self.visitChildren(ctx)



del MathLangParser