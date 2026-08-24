print("Questions for KBC!")

x = input("Enter your name: ")

print("Welcome to KBC", x)

q = [
    "Which is the even number?",
    "Which is the odd number?",
    "Which is an easy programming language?"
]

o = [
    ["1", "2", "3", "5"],
    ["2", "4", "7", "8"],
    ["Python", "C++", "Java", "HTML"]
]

a = ["2", "7", "Python"]

score = 0
total = 0


# Q1

print(q[0])

print("A", o[0][0])
print("B", o[0][1])
print("C", o[0][2])
print("D", o[0][3])

ua = input("Enter your answer: ")

if ua == a[0]:
    print("Congratulations", x, "you won ₹1000")
    score = score + 1
    total = total + 1000
else:
    print("Galat jawab")


# Q2

print(q[1])

print("A", o[1][0])
print("B", o[1][1])
print("C", o[1][2])
print("D", o[1][3])

ua = input("Enter your answer: ")

if ua == a[1]:
    print("Congratulations", x, "you won ₹1000")
    score = score + 1
    total = total + 1000
else:
    print("Galat jawab")


# Q3

print(q[2])

print("A", o[2][0])
print("B", o[2][1])
print("C", o[2][2])
print("D", o[2][3])

ua = input("Enter your answer: ")

if ua == a[2]:
    print("Congratulations", x, "you won ₹1000")
    score = score + 1
    total = total + 1000
else:
    print("Galat jawab")


# Final Result

print("\n========== RESULT ==========")

print("Player:", x)
print("Correct Answers:", score)
print("Total Amount Won: ₹", total)