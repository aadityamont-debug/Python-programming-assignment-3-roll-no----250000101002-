# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 3 | Question 30: Even and odd count
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
even = len([n for n in nums if n % 2 == 0])
print("Even =", even, "| Odd =", len(nums) - even)
