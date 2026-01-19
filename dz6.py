# Завдання 1
# Користувач вводить 5 чисел у список.
# Вивести:
# сам список
# перший та останній елемент

# count = 0
# step = 0
# num = []
# while step != 5:
#     count += 1
#     num_list = int(input(f"Введіть число {count}: "))
#     step += 1
#     num.append(num_list)
# print(num)
# print(num[0])
# print(num[-1])




# Завдання 2
# Задано список чисел:
# numbers = [3, 7, 2, 9, 4]
# Знайти:
# максимальне число
# мінімальне число
# суму елементів

# numbers = [3, 7, 2, 9, 4]
# print(max(numbers))
# print(min(numbers))
# print(sum(numbers))





# Завдання 3
# Користувач вводить слова через пробіл.
# Створити список слів та вивести кожне на новому рядку.миры

# words = input("Введіть слова через пробіл ")
# words = words.split()
# for i in words:
#     print(i)


# Завдання 4
# Є список:
# fruits = ["apple", "banana", "orange"]
# Додати новий фрукт, введений користувачем.
# Вивести оновлений список.

# fruits = ["apple", "banana", "orange"]
# new_fruits = input("Введіть новий фрукт: ")
# fruits.append(new_fruits)
# print(fruits)



# Завдання 5
# Є список:
# nums = [2, 4, 6, 8, 10]
# Замінити другий елемент списку на число 100
# Вивести новий список.

# nums = [2, 4, 6, 8, 10]
# nums[1] = 100
# print(nums)




# Завдання 6
# Користувач вводить числа.
# Сформувати список і вивести тільки парні числа.

# num_list = input("Введіть  числа через пробіл: ")
# new_list = num_list.split()
# list_num = []
# for i in new_list:
#     num = int(i)
#     if num % 2 == 0:
#         list_num.append(i)
# print(list_num)




# Завдання 7
# Створити список з 10 будь-яких чисел.
# Вивести список у зворотному порядку (не змінюючи сам список).

# nums = [1, 3, 9, 2, 7, 4, 5, 8, 10]
# print(nums[::-1])



# Завдання 8
# Є список символів:
# letters = ['a', 'b', 'c', 'd']
# Видалити останній елемент і вивести список.

# letters = ['a', 'b', 'c', 'd']
# letters.pop()
# print(letters)


# Завдання 9
# Є список:
# nums = [1, 1, 2, 3, 3, 3, 4]
# Порахувати, скільки разів зустрічається число 3.

# nums = [1, 1, 2, 3, 3, 3, 4]
# print(nums.count(3))



# Завдання 10
# Користувач вводить 7 чисел, додати їх у список
# і вивести середнє арифметичне елементів.

# count = 0
# list_nums = []
# while count != 7:
#     count += 1
#     nums = int(input(f"Введіть {count} число: "))
#     list_nums.append(nums)
# print(list_nums)
# print(f"Середнє арифметичне елементів: {sum(list_nums) / len(list_nums)}")



# Завдання 11
# У списку цілих, заповненому випадковими числами, визначити мінімальний, додатний елемент і максимальний,
# від'ємний елемент, порахувати кількість від'ємних елементів, порахувати кількість додатних елементів, порахувати кількість нулів. Результати вивести на екран.

# import random
# count_plus = 0
# count_minus = 0
# count_nul = 0
# min_plus = 0
# max_minus = 0
# list_num = [random.randint(-10, 10) for i in range(10)]
# print(list_num)
# for i in list_num:
#     if i > 0:
#         count_plus += 1
#     elif i < 0:
#         count_minus += 1
#     elif i == 0:
#         count_nul += 1
# print(f"Кількість додатних елементів {count_plus}, кількість від'ємних елементів {count_minus},кількість нулів {count_nul}")