# 1.Використовуючи функцію map, створіть новий список, у якому кожен елемент буде зводитись у квадрат. Вихідний список: [1, 2, 3, 4, 5].

# num = [1, 2, 3, 4, 5]
# kvadrat = 2
# result = list(map(lambda x: x**kvadrat, num))
# print(result)


# 2.Використовуючи функцію map, перетворіть список рядків на список їх довжин. Вихідний список: ["apple", "banana", "cherry"].

# str1 = ["apple", "banana", "cherry"]
# result = list(map(len, str1))
# print(result)



# 3.Використовуючи функцію filter, відфільтруйте список чисел, залишивши лише парні числа. Вихідний список: [1, 2, 3, 4, 5].

# num = [1, 2, 3, 4, 5]
# result = list(filter(lambda x: x % 2 == 0, num))
# print(result)




# 4.Використовуючи функцію filter, відфільтруйте список рядків, залишивши лише рядки, що починаються з літери "a". Вихідний список: ["apple", "banana", "cherry"].

# str1 = ["apple", "banana", "cherry"]
#
#
# def startA(a):
#     return a.startswith('a')
#
# filterStr = list(filter(startA, str1))
# print(filterStr)




# 5.Використовуючи функції map і filter, створіть новий список, у якому залишаться лише числа, що поділяються на 3. Вихідний список: [1, 2, 3, 4, 5].

# num = [1, 2, 3, 4, 5]
# result = list(filter(lambda x: x % 3 == 0, num))
# print(result)




# 6.Використовуючи функцію zip, об'єднайте два списки чисел до списку пар чисел. Вихідні списки: [1, 2, 3] та [4, 5, 6].
#
# num1 = [1, 2, 3]
# num2 = [4, 5, 6]
# result = list(zip(num1, num2))
# print(result)




# 7.Використовуючи функцію map, перетворіть два списки чисел на список їх творів. Вихідні списки: [1, 2, 3] та [4, 5, 6].


# num1 = [1, 2, 3]
# num2 = [4, 5, 6]
# result = list(map(lambda x, y: x / y, num1, num2))
# print(result)





# 8.Використовуючи функцію filter, відфільтруйте список пар чисел, залишивши лише пари, в яких перше число більше за друге.
#  Вихідний список: [(1,2), (3, 1), (4, 4), (5, 3)].


# num = [(1,2), (3, 1), (4, 4), (5, 3)]
# result = list(filter(lambda num: num[0] > num[1], num))
# print(result)




# Завдання 9
# Даний список чисел, відфільтрувати тільки позитивні

# import random
# num = [random.randint(-10,10) for i in range(10)]
# result = list(filter(lambda x: x > 0, num))
# print(num)
# print(result)






# Завдання 10
# Даний список чисел, відфільтрувати числа в діапазоні вказаним користувачем

# import random
# num1 = int(input("Введіть перше число: "))
# num2 = int(input("Введіть друге число: "))
# if num1 > num2:
#     num1, num2 = num2, num1
# num = [random.randint(-10,10) for i in range(10)]
# result = list(filter(lambda x: num1 <= x <= num2, num ))
# print(num)
# print(result)




# Завдання 11
# Даний список чисел, відфільтрувати всі цілі значення
# Не зрозумів



# Завдання 12
# Даний список логінів користувачів, додайте кожному логіну приставку "$"


# user_login = ['admin', 'user', 'student']
# result = list(map(lambda x: '$' + x, user_login))
# print(result)



# Завдання 13
# На основі трьох списків різних значень, сформувати список, елемент якого містить набір із елементів інших списків.

# import random
# num1 = [random.randint(0,10) for i in range(5)]
# num2 = [random.randint(0,10) for i in range(5)]
# num3 = [random.randint(0,10) for i in range(5)]
# print(num1)
# print(num2)
# print(num3)
# result = list(zip(num1, num2, num3))
# print(result)




# Завдання 14
# Напишіть програму, яка приймає список цілих чисел і повертає список рядків, які представляють ці числа.