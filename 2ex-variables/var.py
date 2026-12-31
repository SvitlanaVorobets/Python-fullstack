age = 30
price = 19.99
name = "Ada"
is_active = True
nothing = None
for v in (age, price, name, is_active, nothing):
    print(repr(v), type(v), isinstance(v, int))
print(True + True)
print(issubclass(bool, int))

# Answers: 
# 1) isinstance(True, int) is True because bool is a subclass of int: 
#    issubclass(bool, int) → True, True + True → 2.

# 2) type(x) returns the exact class. isinstance(x, T) also accepts subclasses. 
#    Prefer isinstance; better use type(x) is int if there is a need to exclude bool.

user_name = 1       # valid, snake_case
_private = 2        # valid
# 2fast = 3         # SyntaxError, (starts with a digit)
# my-var = 4        # SunatxError, (python read it as (my - var))
# class = 5         # SyntaxError, (keyword)
import keyword; print(keyword.kwlist)

# Answers:
# 1) Name and name are different variables.

# 2) PEP 8: user_age, max_retry_count, TAX. TAX is already correct if it's a constant.

x = 10
print(type(x), id(x))
x = "ten"
print(type(x), id(x))
a = [1, 2]
b = a
b.append(3)
print(a, a is b)

# Answer:
# a and b refer to the same list, and append mutates that list.

int("42"); 
int(3.9); 
# int("3.9"); ValueError
float("1e3"); 
str(42); 
bool(""); 
bool("0")
# int("abc"); ValueError
# int(None) TypeError
print(round(2.5))
print(round(3.5))

def parse_int(text, default=0):
    try:
        return int(text);
    except (ValueError or TypeError):
        return default;

# Answer:
# int(3.9) will truncate -> the result is 3
# round(2.5) -> 2; round(3.5) -> 4

7 / 2; # 3.5
7 // 2; # 3
7 % 2; # 1
-7 // 2; # -4
-7 % 2; # 1
2 ** 3 ** 2; # 512
-2 ** 2; # -4
(-2) ** 2 # 4
0.1 + 0.2 == 0.3 # False

import math; 
math.isclose(0.1 + 0.2, 0.3) # True

from decimal import Decimal; 
Decimal("0.1") + Decimal("0.2") # Decimal('0.3')

# Answers:
# -7 // 2 is -4 because // rounds down (floor), not toward zero
# 0.1 and 0.2 have no exact binary representation, so the sum is 0.30000000000000004
# For money use Decimal (built from strings) or integer cents. float accumulates rounding errors.

1 < 2 < 3; # True
1 < 3 < 2; # False
3 == 3.0;  # True
"a" < "b"; # True
[1, 2] < [1, 3] # True
True or 1/0; # True
False and 1/0; # False
None or "default"; # "default"
0 or [] or "x"; # "x"
1 and 2 and 3 # 3

# Answers:
# Short-circuit: evaluation stops once the result is known; 
# and / or return one of the operands, not necessarily a bool
# not a or b means (not a) or b, so it is not equal to not (a or b)

# a	b	not a or b	not (a or b)
# T	T	T	        F
# T	F	F	        F
# F	T	T	        F
# F	F	T	        T

for v in [0, 0.0, "", " ", [], [0], {}, set(), None, False, "False", 0j]:
    print(repr(v), bool(v))

# Answers:
# Falsy: 0, 0.0, "", [], {}, set(), None, False, 0j
# Truthy: " ", [0], "False"

# Rule: zero, empty containers, None and False are falsy. Most other objects are truthy.
# if items: is preferred because it is shorter, follows PEP 8, and states the intent ("is there anything here?") directly by relying on Python's built-in truthiness, with no need to call len() and compare the result to zero. 
# It bites when a function returns 0 or "" as a valid value and None for "missing", because if not result: treats all three the same, so it's better to write if result is None: instead.

a = [1, 2]; 
b = [1, 2]; 
c = a;
a == b; # True
a is b; # False
a is c; # True
x = 256; y = 256; x is y # True (CPython caches integers from -5 to 256)
x = 10_000; y = 10_000; x is y     # usually False when typed line by line in the REPL, True in a file (the compiler reuses the constant)
value = None; value is None; value == None # True

# It's better to use "is" to check identity. Integer caching depends on the implementation, so never rely on it. 
# The classic idiomatic case is "x is None", because None is a singleton and == can be overridden.