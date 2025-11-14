import math
try:
    from sympy import Symbol, diff, integrate, sympify
except ImportError:
    # Fallback if sympy is not available
    def Symbol(name): return name
    def diff(expr, var): return f'd/d{var}({expr})'
    def integrate(expr, var): return f'∫({expr})d{var}'

def double(n):
    result = 0
    t0 = n * 2
    result = t0
    return result

x = 0
x = 5
doubled = 0
t1 = double(x)
doubled = t1
print(doubled)