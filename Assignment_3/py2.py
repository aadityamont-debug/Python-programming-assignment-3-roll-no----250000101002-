# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 3 | Question 2: Count vowels
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

s = input("Enter a string: ")
print("Vowels =", sum(1 for ch in s.lower() if ch in "aeiou"))
