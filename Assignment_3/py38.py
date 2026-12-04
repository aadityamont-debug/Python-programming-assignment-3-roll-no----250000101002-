# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 3 | Question 38: Remove duplicates
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

lst = [1, 2, 2, 3, 4, 4, 5, 1]
result = []
for x in lst:
    if x not in result:
        result.append(x)
print(result)
