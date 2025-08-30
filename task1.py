# Task 1: Print multiples of 7 in a given range

# Demander à l'utilisateur les bornes de la plage
start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range: "))

# Parcourir tous les nombres dans la plage
for number in range(start, end + 1):  # end + 1 pour inclure le nombre final
    if number % 7 == 0:
        print(number)
