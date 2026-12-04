# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 3 | Question 5: Palindrome check
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

s = input("Enter a string: ")
t = s.lower().replace(" ", "")
rev = ""
for ch in t:
    rev = ch + rev
print("Palindrome" if t == rev else "Not a palindrome")
