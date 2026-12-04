# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 3 | Question 4: Reverse without built-in reverse
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

s = input("Enter a string: ")
rev = ""
for ch in s:
    rev = ch + rev
print("Reversed =", rev)
