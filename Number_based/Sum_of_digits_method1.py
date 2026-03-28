number = int(input("Enter your number: "))

digits = len(str(number))
sum = 0

for i in range(digits):
    sum = sum + (number % 10)
    number = number // 10
print(sum)