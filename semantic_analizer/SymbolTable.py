# SymbolTable.py
from dataclasses import dataclass
from typing import Dict, List, Optional, Any

@dataclass
class Symbol:
    name: str
    kind: str            # 'var' or 'func'
    type: str = 'number' # simplistic: everything numeric = 'number'
    info: Optional[Any] = None  # e.g. for functions: {'params': ['a','b'], 'arity': 2}

class SymbolTable:
    def __init__(self):
        # list of dicts -> each dict is a scope. last is current scope.
        self.scope_stack: List[Dict[str, Symbol]] = [{}]

    def enter_scope(self):
        self.scope_stack.append({})

    def exit_scope(self):
        if len(self.scope_stack) > 1:
            self.scope_stack.pop()
        else:
            # don't pop global scope
            pass

    def insert(self, name: str, symbol: Symbol) -> bool:
        """
        Insert into current scope.
        Returns False and does NOT insert if name already declared in current scope.
        """
        current = self.scope_stack[-1]
        if name in current:
            return False
        current[name] = symbol
        return True

    def lookup(self, name: str) -> Optional[Symbol]:
        # search from current scope outward
        for scope in reversed(self.scope_stack):
            if name in scope:
                return scope[name]
        return None

    def lookup_in_current(self, name: str) -> Optional[Symbol]:
        return self.scope_stack[-1].get(name)
