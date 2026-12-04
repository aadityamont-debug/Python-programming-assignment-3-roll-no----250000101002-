# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 3 | Question 7: Digits, alphabets, special characters
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

s = input("Enter a string: ")
d = a = sp = 0
for ch in s:
    if ch.isdigit():
        d += 1
    elif ch.isalpha():
        a += 1
    else:
        sp += 1
print("Digits =", d, "| Alphabets =", a, "| Special =", sp)
