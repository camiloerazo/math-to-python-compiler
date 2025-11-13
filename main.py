# run_semantic.py
from antlr4 import FileStream, CommonTokenStream
from generated.MathLangLexer import MathLangLexer
from generated.MathLangParser import MathLangParser
from semantic_analizer.SemanticVisitor import SemanticVisitor
from semantic_analizer.SymbolTable import Symbol, SymbolTable

text = open("input.txt", "r").read()
input_stream = FileStream("input.txt")
lexer = MathLangLexer(input_stream)
tokens = CommonTokenStream(lexer)
parser = MathLangParser(tokens)
tree = parser.program()

visitor = SemanticVisitor()
visitor.visit(tree)

if visitor.errors:
    print("Semantic errors found:")
    for e in visitor.errors:
        print(" -", e)
else:
    print("No semantic errors detected.")
