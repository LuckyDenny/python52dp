# Завдання 1:
# Створи декоратор @debug_info, який перед виконанням функції виводить "Start function",
# а після — "End function".

# def debug_info(func):
#     def wrapper():
#         print("Start function")
#         func()
#         print("End function")
#     return wrapper
#
#
# @debug_info
# def sayHi():
#     print("Hello")
#
# sayHi()






# Завдання 2:
# Створи декоратор @check_login, який не дозволяє виконати функцію, якщо user_logged_in = False.

#
# user_logged_in = False
#
# def check_login(func):
#     def wrapper():
#         if user_logged_in == True:
#             return func()
#     return wrapper
#
# @check_login
# def show_profile():
#     print("Welcome to your profile!")
#
# show_profile()






# Завдання 3:
# Напиши декоратор @lower_text, який робить результат функції маленькими літерами.

# def lower_text(func):
#     def wrapper(text):
#         return func(text).lower()
#     return wrapper
#
#
# @lower_text
# def mystr1(text):
#     return text
#
# print(mystr1('SJHFBEWNJQFNQWEFK'))








# Завдання 4:
# Створи декоратор @repeat_three_times, який запускає функцію тричі.

# def repeat_three_times(func):
#     def wrapper():
#         step = 0
#         while step < 3:
#             step += 1
#             func()
#     return wrapper
#
# @repeat_three_times
# def say_hello():
#     print("Hello World")
# say_hello()






# Завдання 5:
# Створи декоратор @repeat(n), який приймає параметр — скільки разів виконати функцію.

# nrepeat = int(input('Введіть кількість разів потрібно виконати функцію: '))
#
# def repeat(n):
#     def decorator(func):
#         def wrapper():
#             for i in range(n):
#                 func()
#         return wrapper
#     return decorator
#
# @repeat(nrepeat)
# def sayHi():
#     print("Hi")
#
# sayHi()