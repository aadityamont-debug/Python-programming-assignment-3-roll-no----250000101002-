# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 3 | Question 25: Equality ignoring case
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

a = input("Enter first string: ")
b = input("Enter second string: ")
print("Equal (ignoring case)" if a.lower() == b.lower() else "Not equal")
