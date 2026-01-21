<<<<<<< HEAD
# # bool - True / False
# # >, <, >=, <=, ==, !=
#
# print(f"1 > 10 = {1 > 10}")
# print(f"1 < 10 = {1 < 10}")
# print(f"10 >= 10 = {10 >= 10}")
# print(f"1 != 0 = {1 != 0}")
#
# print(bool("qwe"))
# print(bool(0))
# print(bool(100))
#
#
# # if else
# car_speed = int(input("Enter car speed: "))
#
# if car_speed > 60:
#     # body if
#     print("Speed to high!")
# else:
#     # body else
#     print("Speed is normal!")
#
# # and or not
#
# if 0 < car_speed < 60:
#     print("Speed is normal!")
#
# year = 2000
# if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
#     print(f"Year {year} is leap year!")
# else:
#     print(f"Year {year} is not leap year!")
#
#
# print(not True)
# print(not False)
#
# password = "admin"
# user_password = input("Enter password: ")
# if user_password == password:
#     print("Welcome!")
# else:
#     print("Error password!")

# elif
# temp = 20
# if -15 < temp < 50:
#     if temp > 35:
#         print("Temp is very hot!")
#     elif temp > 15:
#         print("Temp is warm!")
#     elif temp > 0:
#         print("Temp is cold!")
# else:
#     print("Error temp!")
#
# score = 0
# print("Math victorins!")
# ans1 = float(input("Question 1: 2+2 = ?"))
# if ans1 == 4:
#     print("Cool! You are right! Go next!")
#     score += 1
#     print(f"Your score is {score}")
# else:
#     print("Not right!")
#
# ans1 = float(input("Question 1: 2*2 = ?"))
# if ans1 == 4:
#     print("Cool! You are right! Go next!")
#     score += 1
#     print(f"Your score is {score}")
# else:
#     print("Not right!")
#
# if score == 2:
#     print("Your mark is 12")
# elif score == 1:
#     print("Your mark is 10")
# else:
#     print("Your mark is 0! Try again!")
#

# a = int(input("Enter num: "))
# if a % 2 == 0:
#     print("Even number")
# else:
#     print("Odd number")
#
# a = int(input("Enter num: "))
# if a % 7 == 0:
#     print("Number is multiple 7")
# else:
#     print("Number is not multiple 7")

# a = int(input("Enter num1: "))
# b = int(input("Enter num2: "))
# if a > b:
#     print(a)
# elif b > a:
#     print(b)
#
# a = int(input("Enter num1: "))
# b = int(input("Enter num2: "))
# if a < b:
#     print(a)
# elif b < a:
#     print(b)

# a = int(input("Enter num1: "))
# b = int(input("Enter num2: "))
# c = input("Що потрібно показати +, -, /, * ?")
# if c == "+":
#     print(a + b)
# elif c == "-":
#     print(a - b)
# elif c == "*":
#     print(a * b)
# elif c == "/":
#     print(a / b)
#
# summ = int(input("Enter please summ $: "))
# valuta = input("Яка валюта Вам потрібна EUR, GBP, JPY?")
# curs = int(input("Який курс обраної валюти?"))
# if valuta == "EUR":
#     print(f"Ваші {summ*curs}EUR")
# if valuta == "GBP":
#     print(f"Ваші {summ * curs}GBP")
# if valuta == "JPY":
#     print(f"Ваші {summ * curs}JPY")

# month = int(input("Enter nomber month: "))
# if month <= 2:
#     print("Winter")
# elif month == 12:
#     print("Winter")
# elif month >= 3 and month <= 5:
#     print("Spring")
# elif month >= 6 and month <= 8:
#     print("Summer")
# elif month >= 9 and month <= 11:
#     print("Autumn")

# ball = int(input("Enter mark: "))
# if 90 <= ball <= 100:
#     print("Відмінно")
# elif 70 <= ball <= 89:
#     print("Добре")
# elif 50 <= ball <= 69:
#     print("Задовільно")
# elif 50 > ball:
#     print("Незадовільно")
# elif ball < 0:
#     print("Error")
# elif ball > 100:
#     print("Error")
=======
# bool - True / False
# >, <, >=, <=, ==, !=

print(f"1 > 10 = {1 > 10}")
print(f"1 < 10 = {1 < 10}")
print(f"1 >= 10 = {10 >= 10}")
print(f"1 != 0 = {1 != 0}")

print(bool("qwe"))
print(bool(0))
print(bool(100))

# if else
# car_speed = int(input("Enter car speed - "))
#
# if car_speed > 60:
#     # body if
#     print("Speed to high !")
# else:
#     # body else
#     print("Speed is normal !")
#
# # and or  not
#
# if car_speed > 0 and car_speed < 60:
#     print("Speed is normal!")
#
# if 0 < car_speed < 60:
#     print("Speed is normal!")
#
# year = 2003
# if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
#     print(f"Year {year} is leap!")
# else:
#     print(f"Year {year} is no leap!")
#
# print(not True)
# print(not False)
#
# password = "admin"
# user_password = input("Enter pass ")
# if user_password == password:
#     print("Welcome !")
# else:
#     print("Error password !")

# elif
temp = 40

if -15 < temp < 50:
    if temp > 35:
        print("Temp is very hot !")
    elif temp > 15:
        print("Temp is warm !")
    elif temp > 0:
        print("Temp is cold !")
else:
    print("error temp !")

score = 0
print("Math victorins !")
ans1 = float(input("Question 1: 2+2 = ?"))
if ans1 == 4:
    print("Cool ! You are right ! Go next !")
    score += 1
    print(f"Your score is {score}")
else:
    print("Not right !")

ans1 = float(input("Question 1: 2*2 = ?"))
if ans1 == 4:
    print("Cool ! You are right ! Go next !")
    score += 1
    print(f"Your score is {score}")
else:
    print("Not right !")

if score == 2:
    print("Your mark is 12")
elif score == 1:
    print("Your score is 10")
else:
    print("Bad mark ! Try again !")
>>>>>>> c44851fdb129e28b76b2e9ae8f479bea8e4b4eca
