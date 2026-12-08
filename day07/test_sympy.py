#from sympy import symbols, I, solve
from sympy import *
A, B, C, E, G, SHOVEL, F, D, H = symbols('A C B E G SHOVEL F D H')
A = 10606 + 13707 * I
B = (17 - 161 * I) + A
C = (-91 + 60 * I) + D
E = 10379 + 13888 * I
G = (0 - 0 * I) + H
SHOVEL = (F + C) / 2
F = 9960 + 13817 * I
D = (E + B) / 2
print(SHOVEL)
print(D / 2)
print(F / 2)
print(F.evalf())
print(SHOVEL.evalf())
