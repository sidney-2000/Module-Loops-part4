# Task 3: FizzBuzz

# Demander les bornes de la plage
start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range: "))

# Parcourir tous les nombres dans la plage
for number in range(start, end + 1):
    if number % 3 == 0 and number % 5 == 0:
        print("Fizz Buzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)
