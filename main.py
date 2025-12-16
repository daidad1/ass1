first_name = input("Your first name? ")
last_name = input("Your last name? ")
age = input("How old are you? ")
phone = input("Your phone number? ")

print("Your first name, last name:", first_name, last_name)
print("Your age:", age)
print("Your phone number:", phone)
##2
salaries = list(map(int, input().split()))
print(max(salaries) - min(salaries))


##3
a = float(input())

integer_part = int(a)
fraction_part = int(round((a - integer_part) * 100))

new_number = fraction_part + integer_part / 100

print(new_number)




##4
n = int(input())

total = 0

if n >= 1:
    for i in range(1, n + 1):
        total += i
else:
    for i in range(n, 2):
        total += i

print(total)




##5
result = int(input())

step1 = result / 2
step2 = step1 - 8
number = step2 / 5

print(int(number))




##6
a = float(input("First number: "))
op = input("Operation: ")
b = float(input("Second number: "))

if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    print(a / b)
else:
    print("Unknown operation")


##7
a = float(input())
op = input()
b = float(input())

if op == "+":
    print(a + b)

if op == "-":
    print(a - b)

if op == "*":
    print(a * b)

if op == "/":
    if b == 0:
        print("Cannot divide by zero")
    else:
        print(a / b)


##8
word = input()
n = int(input())

for ch in word:
    print(ch * n)


##9
ticket = input()

sum1 = int(ticket[0]) + int(ticket[1]) + int(ticket[2])
sum2 = int(ticket[3]) + int(ticket[4]) + int(ticket[5])

if sum1 == sum2:
    print("YES")
else:
    print("NO")