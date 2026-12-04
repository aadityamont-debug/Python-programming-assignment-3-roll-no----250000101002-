# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 3 | Question 18: Longest word
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

s = "Programming in Python is extraordinarily simple"
longest = ""
for w in s.split():
    if len(w) > len(longest):
        longest = w
print("Longest word =", longest, f"({len(longest)} letters)")
