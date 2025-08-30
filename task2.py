# Task 2: Analyze numbers in a given range

# Demander les bornes de la plage
start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range: "))

# Créer la liste de tous les nombres dans la plage
numbers = list(range(start, end + 1))

# 1️⃣ Tous les nombres dans la plage
print("All numbers in the range:")
print(numbers)

# 2️⃣ Tous les nombres dans la plage en ordre décroissant
print("\nNumbers in descending order:")
print(numbers[::-1])

# 3️⃣ Tous les nombres multiples de 7
multiples_of_7 = [n for n in numbers if n % 7 == 0]
print("\nNumbers that are multiples of 7:")
print(multiples_of_7)

# 4️⃣ Nombre de nombres multiples de 5
multiples_of_5_count = sum(1 for n in numbers if n % 5 == 0)
print("\nCount of numbers that are multiples of 5:", multiples_of_5_count)
