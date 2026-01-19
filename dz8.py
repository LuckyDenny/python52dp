# Завдання 1
# Напишіть рекурсивну функцію, яка обчислює суму
# всіх чисел у діапазоні від a до b. Користувач вводить a та b. Покажіть приклад роботи функції.

# def sumDiap(a, b):
#     if a == b:
#         return a
#     else:
#         return b + sumDiap(a, b-1)
# a= int(input("Введітиь перше число: "))
# b= int(input("Введіть друге число: "))
# print(sumDiap(a, b))



# Завдання 2
# Напишіть рекурсивну функцію, яка виводить в рядок
# N зірочок, число N задає користувач. Покажіть приклад роботи функції.

# def dispStar(n):
#     if n == 0:
#         return ""
#     else:
#         result = "*"
#         return result + dispStar(n-1)
# n = int(input("Скільки * вивести: "))
# print(dispStar(n))





# Завдання 3
# Створити список із трьох різних функцій square, cube, negate.
# Попросити користувача вибрати 1–3 і застосувати відповідну функцію до числа.

# def square(num):
#     return num ** 2
#
# def cube(num):
#     return num ** 3
#
# def negate(num):
#     return -num
#
#
# def userChoice(check):
#     if check == "1":
#         return square
#     elif check == "2":
#         return cube
#     elif check == "3":
#         return negate
#
# x = 2
#
# for i in range(3):
#     userC = input("Enter your choice: ")
#     myCulculation = userChoice(userC)
#     print(myCulculation(x))






# Додаткові по бажанню *
# Завдання 4 *
# Створіть гру «Хрестики-Нулики».





# Завдання 5 *
# Напишіть рекурсивну функцію знаходження найбільшого загального дільника двох цілих чисел.





# Завдання 6 *
# Напишіть рекурсивну функцію, яка приймає список із 100 цілих чисел, отриманих випадковим чином, і
# знаходить позицію, з якої починається послідовність з 10 чисел, сума яких мінімальна.