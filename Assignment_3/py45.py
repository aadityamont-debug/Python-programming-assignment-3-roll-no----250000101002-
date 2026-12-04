# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 3 | Question 45: append, extend, insert
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

lst = [1, 2]
lst.append(3)
print("append(3)      :", lst)
lst.append([4, 5])
print("append([4,5])  :", lst)
lst = [1, 2, 3]
lst.extend([4, 5])
print("extend([4,5])  :", lst)
lst.insert(0, 0)
print("insert(0, 0)   :", lst)
