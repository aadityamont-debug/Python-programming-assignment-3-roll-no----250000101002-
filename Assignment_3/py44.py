# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 3 | Question 44: copy() vs assignment
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

a = [1, 2, 3]
b = a
c = a.copy()
a.append(99)
print("a:", a)
print("b (assignment):", b, "-> changed")
print("c (copy)      :", c, "-> unchanged")
print(a is b, a is c)
