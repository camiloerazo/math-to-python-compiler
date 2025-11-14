import math
try:
    from sympy import Symbol, diff, integrate, sympify
except ImportError:
    # Fallback if sympy is not available
    def Symbol(name): return name
    def diff(expr, var): return f'd/d{var}({expr})'
    def integrate(expr, var): return f'∫({expr})d{var}'

def add(a, b):
    t0 = a + b
    return t0

def multiply(x, y):
    t1 = x * y
    return t1

result = 0
t2 = multiply(3, 4)
t3 = multiply(2, 5)
t4 = add(t2, t3)
result = t4
print(result)
t5 = multiply(2, 3)
t6 = add(10, t5)
result = t6
print(result)