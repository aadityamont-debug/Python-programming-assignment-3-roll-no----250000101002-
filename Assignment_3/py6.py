# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 3 | Question 6: Uppercase/lowercase count
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

s = input("Enter a string: ")
up = sum(1 for ch in s if ch.isupper())
low = sum(1 for ch in s if ch.islower())
print("Uppercase =", up, "| Lowercase =", low)
