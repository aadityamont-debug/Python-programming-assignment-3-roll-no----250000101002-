# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 3 | Question 3: Vowels and consonants separately
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

s = input("Enter a string: ")
v = c = 0
for ch in s.lower():
    if ch.isalpha():
        if ch in "aeiou":
            v += 1
        else:
            c += 1
print("Vowels =", v, "| Consonants =", c)
