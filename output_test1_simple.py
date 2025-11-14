import math
try:
    from sympy import Symbol, diff, integrate, sympify
except ImportError:
    # Fallback if sympy is not available
    def Symbol(name): return name
    def diff(expr, var): return f'd/d{var}({expr})'
    def integrate(expr, var): return f'∫({expr})d{var}'

a = 0
a = 5
b = 0
b = 10
result = 0
t0 = a + b
result = t0
print(result)
t1 = a * b
result = t1
print(result)