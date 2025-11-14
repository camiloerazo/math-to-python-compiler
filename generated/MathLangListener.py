# Generated from MathLang.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .MathLangParser import MathLangParser
else:
    from MathLangParser import MathLangParser

# This class defines a complete listener for a parse tree produced by MathLangParser.
class MathLangListener(ParseTreeListener):

    # Enter a parse tree produced by MathLangParser#program.
    def enterProgram(self, ctx:MathLangParser.ProgramContext):
        pass

    # Exit a parse tree produced by MathLangParser#program.
    def exitProgram(self, ctx:MathLangParser.ProgramContext):
        pass


    # Enter a parse tree produced by MathLangParser#statement.
    def enterStatement(self, ctx:MathLangParser.StatementContext):
        pass

    # Exit a parse tree produced by MathLangParser#statement.
    def exitStatement(self, ctx:MathLangParser.StatementContext):
        pass


    # Enter a parse tree produced by MathLangParser#declaration.
    def enterDeclaration(self, ctx:MathLangParser.DeclarationContext):
        pass

    # Exit a parse tree produced by MathLangParser#declaration.
    def exitDeclaration(self, ctx:MathLangParser.DeclarationContext):
        pass


    # Enter a parse tree produced by MathLangParser#assignment.
    def enterAssignment(self, ctx:MathLangParser.AssignmentContext):
        pass

    # Exit a parse tree produced by MathLangParser#assignment.
    def exitAssignment(self, ctx:MathLangParser.AssignmentContext):
        pass


    # Enter a parse tree produced by MathLangParser#exprStmt.
    def enterExprStmt(self, ctx:MathLangParser.ExprStmtContext):
        pass

    # Exit a parse tree produced by MathLangParser#exprStmt.
    def exitExprStmt(self, ctx:MathLangParser.ExprStmtContext):
        pass


    # Enter a parse tree produced by MathLangParser#expr.
    def enterExpr(self, ctx:MathLangParser.ExprContext):
        pass

    # Exit a parse tree produced by MathLangParser#expr.
    def exitExpr(self, ctx:MathLangParser.ExprContext):
        pass


    # Enter a parse tree produced by MathLangParser#term.
    def enterTerm(self, ctx:MathLangParser.TermContext):
        pass

    # Exit a parse tree produced by MathLangParser#term.
    def exitTerm(self, ctx:MathLangParser.TermContext):
        pass


    # Enter a parse tree produced by MathLangParser#power.
    def enterPower(self, ctx:MathLangParser.PowerContext):
        pass

    # Exit a parse tree produced by MathLangParser#power.
    def exitPower(self, ctx:MathLangParser.PowerContext):
        pass


    # Enter a parse tree produced by MathLangParser#factor.
    def enterFactor(self, ctx:MathLangParser.FactorContext):
        pass

    # Exit a parse tree produced by MathLangParser#factor.
    def exitFactor(self, ctx:MathLangParser.FactorContext):
        pass


    # Enter a parse tree produced by MathLangParser#function.
    def enterFunction(self, ctx:MathLangParser.FunctionContext):
        pass

    # Exit a parse tree produced by MathLangParser#function.
    def exitFunction(self, ctx:MathLangParser.FunctionContext):
        pass


    # Enter a parse tree produced by MathLangParser#paramList.
    def enterParamList(self, ctx:MathLangParser.ParamListContext):
        pass

    # Exit a parse tree produced by MathLangParser#paramList.
    def exitParamList(self, ctx:MathLangParser.ParamListContext):
        pass


    # Enter a parse tree produced by MathLangParser#funcCall.
    def enterFuncCall(self, ctx:MathLangParser.FuncCallContext):
        pass

    # Exit a parse tree produced by MathLangParser#funcCall.
    def exitFuncCall(self, ctx:MathLangParser.FuncCallContext):
        pass


    # Enter a parse tree produced by MathLangParser#argList.
    def enterArgList(self, ctx:MathLangParser.ArgListContext):
        pass

    # Exit a parse tree produced by MathLangParser#argList.
    def exitArgList(self, ctx:MathLangParser.ArgListContext):
        pass


    # Enter a parse tree produced by MathLangParser#printStmt.
    def enterPrintStmt(self, ctx:MathLangParser.PrintStmtContext):
        pass

    # Exit a parse tree produced by MathLangParser#printStmt.
    def exitPrintStmt(self, ctx:MathLangParser.PrintStmtContext):
        pass


    # Enter a parse tree produced by MathLangParser#returnStmt.
    def enterReturnStmt(self, ctx:MathLangParser.ReturnStmtContext):
        pass

    # Exit a parse tree produced by MathLangParser#returnStmt.
    def exitReturnStmt(self, ctx:MathLangParser.ReturnStmtContext):
        pass


    # Enter a parse tree produced by MathLangParser#derivative.
    def enterDerivative(self, ctx:MathLangParser.DerivativeContext):
        pass

    # Exit a parse tree produced by MathLangParser#derivative.
    def exitDerivative(self, ctx:MathLangParser.DerivativeContext):
        pass


    # Enter a parse tree produced by MathLangParser#integral.
    def enterIntegral(self, ctx:MathLangParser.IntegralContext):
        pass

    # Exit a parse tree produced by MathLangParser#integral.
    def exitIntegral(self, ctx:MathLangParser.IntegralContext):
        pass


    # Enter a parse tree produced by MathLangParser#commonFunc.
    def enterCommonFunc(self, ctx:MathLangParser.CommonFuncContext):
        pass

    # Exit a parse tree produced by MathLangParser#commonFunc.
    def exitCommonFunc(self, ctx:MathLangParser.CommonFuncContext):
        pass



del MathLangParser