# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 3 | Question 37: Second-largest element
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

lst = [12, 45, 2, 41, 45, 31]
unique = sorted(set(lst))
print("Second largest =", unique[-2] if len(unique) > 1 else "Not available")
