number = int(input())
odd_sum = 0
even_sum = 0

digits = len(str(number))

while number > 0:
    digit = number % 10
    if digit % 2 != 0:
        odd_sum = odd_sum + digit
        number = number // 10
    else:
        even_sum = even_sum + digit
        number = number // 10
print("Odd sum is: ", odd_sum)
print("Even sum is: ", even_sum)