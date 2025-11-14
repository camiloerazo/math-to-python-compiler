import math
try:
    from sympy import Symbol, diff, integrate, sympify
except ImportError:
    # Fallback if sympy is not available
    def Symbol(name): return name
    def diff(expr, var): return f'd/d{var}({expr})'
    def integrate(expr, var): return f'∫({expr})d{var}'

x = 0
x = 10
y = 0
y = 5
result = 0
t0 = x + y
t1 = t0 * 2
result = t1
print(result)
t2 = x ** 2
t3 = y ** 2
t4 = t2 + t3
result = t4
print(result)
t5 = x * y
t6 = x / y
t7 = t5 - t6
result = t7
print(result)