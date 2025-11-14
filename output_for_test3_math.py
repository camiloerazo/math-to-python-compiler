import math
try:
    from sympy import Symbol, diff, integrate, sympify
except ImportError:
    # Fallback if sympy is not available
    def Symbol(name): return name
    def diff(expr, var): return f'd/d{var}({expr})'
    def integrate(expr, var): return f'∫({expr})d{var}'

angle = 0
t0 = 3.14159 / 2
angle = t0
sinVal = 0
t1 = math.sin(angle)
sinVal = t1
print(sinVal)
sqrtVal = 0
t2 = math.sqrt(16)
sqrtVal = t2
print(sqrtVal)
absVal = 0
t3 = 0 - 10
t4 = abs(t3)
absVal = t4
print(absVal)