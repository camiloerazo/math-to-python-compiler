# semantic_analizer/__init__.py
# Marks this directory as a Python package.
# You can also expose shortcuts or initialize things here if you want.

from .SymbolTable import Symbol, SymbolTable
from .SemanticVisitor import SemanticVisitor

__all__ = ["Symbol", "SymbolTable", "SemanticVisitor"]
