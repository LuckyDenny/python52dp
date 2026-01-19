# print(1)
# print(2)
# print(3)
# print(4)
# print(5)

# for i in nums:
# print(i)

# num = 0

# for num in 1, 2, 3, 4, 5:
#     print(num)

# for num in range(5):
#     print(num)
#
# print("--------------")
#
# for num in range(1, 6):
#     print(num)
#
# print("--------------")
#
# for num in range(1, 10, 2):
#     if num == 5:
#         break
#     print(num)
#
# for s in "python":
#     print(s, end=" - ")
#
# print("---------------------")
#
# for num1 in range(1,11):
#     for num2 in range(1,11):
#         print(num1 * num2, end=' | ')
#     print("\n")


#  while умова:
    #дія

# count = 0
# while count < 5:
#     print(count)
#     count += 1

# user_num = -1
# sum = 0
# while user_num != 0:
#     user_num = int(input("Enter num - : "))
#     print(f"Your number is {user_num}")
#     sum += user_num
# print(f"Your sum is {sum}")

# break - stop, continue - next iter

# while True:
#     unm = int(input("Enter a number: "))
#     if unm == 0:
#         break
#     elif unm == 10:
#         break
#     print(unm)

# for num in range(100):
#     if num % 3:
#         continue
#     print(num)
#

# floor = 1
# energy = 23
# print(f"I am on the floor {floor}!")
# while floor != 5:
#     step = 0
#     if floor == 3:
#         print("I will take an elevator!")
#         break
#     while step != 20:
#         step += 1
#         energy -= 1
#         print(f"Step: {step}, Energy: {energy}")
#         if energy <= 0:
#             print("I am tired! Need a rest!")
#             energy += 10
#     floor += 1
#     print(f"I am on the floor {floor}!")

# Користувач вводить із клавіатури два числа. Потрібно показати всі числа в зазначеному діапазоні.
# num1 = int(input("Enter a number: "))
# num2 = int(input("Enter another number: "))
# for num1 in range(num1, num2+1):
#     print(num1)

# Користувач вводить з клавіатури два числа. Потрібно показати всі парні числа в зазначеному діапазоні в спадному порядку
# a = int(input("Enter a number: "))
# b = int(input("Enter another number: "))
# for a in range(a, b, -1):
#     if a % 2 == 0:
#         print(a)


# 4 Створіть програму, яка відображає меню з опціями для вибору: 1 — додавання двох чисел, 2 — віднімання двох чисел, 3 — ділення двох чисел, 4 — вихід.
# Програма має запитувати в користувача номер опції і, якщо обрано пункт 1, 2 або 3, запитувати введення двох чисел, після чого виконувати обрану операцію:
# додавати (якщо обрано 1), віднімати (якщо обрано 2) або ділити (якщо обрано 3) введені числа. Результат операції має бути виведено на екран.
# У разі вибору пункту 4 програма завершує роботу, виводячи повідомлення про вихід. Якщо введено некоректну опцію, програма має повідомити про помилку і знову показати меню.
# Програма має працювати в циклі, повторюючи виведення меню і виконання дій доти, доки не буде обрано вихід.