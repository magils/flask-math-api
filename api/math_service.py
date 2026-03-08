def check_is_prime(value):
    return value % 2 == 0

def check_is_palindrome(value):
    v = str(value)
    return v == v[::-1]

def to_binary(number):
    return bin(number)[2:]

def to_hexadecimal(number):
    return hex(number)[2:]

def to_octal(number):
    return oct(number)[2:]

def convert_to_base(number, base):
    conversions = {
        'binary': to_binary,
        'hexadecimal': to_hexadecimal,
        'octal': to_octal
    }

    if base not in conversions:
        raise ValueError(f"Unsupported base: {base}. Use 'binary', 'hexadecimal', or 'octal'")

    return conversions[base](number)

import math

def check_is_square(n):
    if n < 0: return False
    root = math.isqrt(n)
    return root * root == n

def check_is_cube(value):
    root = round(abs(value) ** (1 / 3))
    return root**3 == abs(value)

def check_is_perfect(value):
    if value < 2: return False
    divisors_sum = 1
    for i in range(2, int(value ** 0.5) + 1):
        if value % i == 0:
            divisors_sum += i
            if i*i != value:
                divisors_sum += value // i
    return divisors_sum == value

def check_is_fibonacci(n):
    if n < 0: return False
    return check_is_square(5 * n**2 + 4) or check_is_square(5 * n**2 - 4)