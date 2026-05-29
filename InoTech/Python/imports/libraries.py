import math
print(math.pi)      # 3.141592653589793
print(math.e)       # 2.718281828459045
print(math.inf)     # Infinity
print(math.nan)     # Not a Number

print(math.sqrt(25))       # 5.0
print(math.pow(2, 3))      # 8.0 (2^3)
print(math.exp(2))         # e^2 ≈ 7.389
print(math.log(100, 10))   # 2.0 (log base 10)
print(math.log10(100))     # 2.0
print(math.log2(8))        # 3.0

# Trigonometry
angle = math.radians(90)    # Convert degrees to radians
print(math.sin(angle))      # 1.0
print(math.cos(angle))      # 6.123e-17 (≈0)
print(math.tan(angle))      # Very large number (approaching infinity)

# Rounding # Ceiling / floor
print(math.ceil(4.2))      # 5 (round up)
print(math.floor(4.9))     # 4 (round down)
print(math.trunc(-4.9))    # -4 (truncate toward zero)
print(math.isclose(0.1 + 0.2, 0.3))  # True (floating point comparison)

# other
print(math.factorial(5))   # 120
print(math.gcd(12, 18))    # 6
print(math.comb(5, 2))     # 10 (n choose k)
print(math.dist((0,0), (3,4)))  # 5.0 (distance between points)

