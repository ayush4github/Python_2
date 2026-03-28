number = int(input())
while number > 9:
    sum = 0
    while number > 0:
        sum = sum + (number % 10)
        number = number // 10
    number = sum
print(number)