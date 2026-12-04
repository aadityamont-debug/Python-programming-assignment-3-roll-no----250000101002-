# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 3 | Question 50: Set operations
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7}
print("Union                :", a | b, a.union(b))
print("Intersection         :", a & b, a.intersection(b))
print("Difference (a - b)   :", a - b, a.difference(b))
print("Symmetric difference :", a ^ b, a.symmetric_difference(b))
