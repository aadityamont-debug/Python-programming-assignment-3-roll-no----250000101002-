# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 3 | Question 20: format() and f-strings
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

name, marks = NAME, 92.456
print("Name: {}, Marks: {:.2f}".format(name, marks))
print("{0} scored {1} ({0} again)".format(name, 92))
print(f"Name: {name}, Marks: {marks:.1f}")
print(f"{name:>10}|{name:<10}|{name:^10}|")
