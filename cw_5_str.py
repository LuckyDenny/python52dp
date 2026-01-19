# userMessege = "python"
# userMessegeEnc = userMessege.encode('utf-8')
# print(userMessegeEnc)
# print(userMessege)
#
# userMessegeDec = userMessegeEnc.decode('utf-8')
# print(userMessegeDec)
#
# my_str = 'some text'
# print(my_str)
# print(type(my_str))
# print(id(my_str))
# my_str = "new text"
# print(id(my_str))
#
# # indexis
# print(my_str[0])
# print(my_str[1])
# print(my_str[-1])
# # slices
# print(my_str[0:4])
# print(my_str[:5])
# print(my_str[5:])
# print(my_str[:len(my_str) // 2])
# print(len(my_str))
#
# # + *
#
# str1 = "first"
# str2 = "second"
# print(str1 + " " + str2 + str(10)) # concat str
# print("2" * 3)
#
#
# my_str = "n e w t e x t new"
# print(my_str)
# print(my_str.lower())
# print(my_str.upper())
# print(my_str.title())
# print(my_str.capitalize())
# print(my_str.swapcase())
#
# print(my_str.count("new"))
# print(my_str.find("new"))
# print(my_str.index("new"))
# print(my_str.rfind("new"))
#
# print(my_str.endswith("new"))
# print(my_str.startswith("SOME"))
# print(my_str.replace(" ", ''))
#
#
# print(my_str.islower())
# print(my_str.isupper())
# print(my_str.isdigit())


# import string
# import random
# print(string.digits)
# print(string.ascii_letters)
# all_symbols = string.digits + string.ascii_letters + string.punctuation
# print(all_symbols)
#
# length_pass = int(input("Enter length of password: "))
# password = ""
# for i in range(length_pass):
#     password += random.choice(all_symbols)
# print(password)
# check_digit = False
# check_lower = False
# check_upper = False
# check_punctuation = False
# if len(password) > 7:
#     for s in password:
#         if s.isdigit():
#             check_digit = True
#         elif s.islower():
#             check_lower = True
#         elif s.isupper():
#             check_upper = True
#         elif s.isascii():
#             check_punctuation = True
# else:
#     print("Password is too short")
#
#
# if check_upper and check_lower and check_punctuation and check_digit:
#     print("Password is correct")
# else:
#     print("Password not valid!")

# Завдання 1
# Користувач вводить з клавіатури рядок. Порахуйте кількість букв, цифр у рядку. Виведіть обидві кількості на екран.
# count_letter = 0
# count_digit = 0
# str = input("Введіть будьласка рядок: ")
# for i in str:
#     if i.isdigit():
#         count_digit += 1
#     if i.islower():
#         count_letter += 1
#     if i.isupper():
#         count_letter += 1
# print(count_digit)
# print(count_letter)
# Завдання 2
# Користувач вводить з клавіатури рядок і символ для пошуку. Порахуйте скільки разів у рядку зустрічається шуканий символ. Отримане число виведіть на екран.
