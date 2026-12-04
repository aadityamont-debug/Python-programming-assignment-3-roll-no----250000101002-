# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 3 | Question 49: Immutability
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

t = (1, 2, 3)
try:
    t[0] = 10
except TypeError as e:
    print("Error:", e)
t = t + (4, 5)
print("New tuple via concatenation:", t)
t = t[:1] + (99,) + t[2:]
print("Modified element:", t)
