# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 3 | Question 14: Remove leading and trailing spaces
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

s = "    Hello Python    "
print(repr(s))
print(repr(s.strip()))
print(repr(s.lstrip()), repr(s.rstrip()))
