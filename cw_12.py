# # dictionary
#
# nums = [1, 2, 3, 4, 5]
#
# student = ['Bob', 23, '380951242442', 'fgdwsf@gmail.com']
#
# student_dict = {'name': 'Bob',
#                 'age': 23,
#                 'tel': '380951242442',
#                 'email': 'fgdw@gmail.com'}
#
# print(student)
# print(student_dict)
#
# dict3 = dict(name='Bob', age=23, tel='380951242442')
# print(dict3)
#
# dict4 = dict([('a', 1), ('b', 2), ('c', 3)])
# print(dict4)
#
# my_dict = {'key1': 1, 'key2': 2, 'key3': 3}
#
# print(my_dict)
# print(my_dict['key1'])
#
# bookInfo = {
#     'auther': 'Gvido',
#     'title': 'Python',
#     'price': 33,
#     'pages': 345
# }
# # add new pair in dict
# bookInfo['lang'] = 'en'
#
# # change value in dict
# if 'lang' in bookInfo:
#     bookInfo['lang'] = 'du'
#
# print(bookInfo)
#
# for key in bookInfo:
#     print(key, ':', bookInfo[key])
#
# for key, value in bookInfo.items():
#     print(key, value)
#
# print(bookInfo.values())
# print(bookInfo.keys())
#
# print(bookInfo.get('title2'))
#
# bookInfo.update({'qwerty': 123})
# print(bookInfo)
#
# bookInfo.pop('qwerty')
# print(bookInfo)
#
# # find in dictionary
#
# users = [
#     {'name': 'Hanna', 'age': 25, 'login': 'qweqwe123'},
#     {'name': 'Mark', 'age': 27, 'login': 'asd123'},
#     {'name': 'Bob', 'age': 35, 'login': 'stud43'},
#     {'name': 'Jack', 'age': 45, 'login': 'rockkk4'},
# ]
#
# def findUser(users, keyName, keyValue):
#     isElementFound = False
#     for user in users:
#         if user.get(keyName) == keyValue:
#             print('User is found!')
#             for key, value in user.items():
#                 print(f"{key}- {value}")
#             isElementFound = True
#             break
#
#     if not isElementFound:
#         print('User is not found!')
#
#
# findUser(users, 'name', 'Bob')
# findUser(users, 'age', 35)
#
#
# print(bookInfo)
#
# sortedBook = sorted(bookInfo.items(), key=lambda x: x[0])
# print(sortedBook)
# for elem in sortedBook:
#     print(elem[0], elem[1])
#
#
# sortedUsersByName = sorted(users, key=lambda x: x['name'])
# for user in sortedUsersByName:
#     print(user)
#

# 1. Напиши функцію add_or_update(data, key, value), яка:
# додає нову пару ключ–значення
# якщо ключ уже існує — оновлює значення

# users = {'name': 'Hanna', 'age': 25, 'login': 'qweqwe123'}
#
# def add_or_update(data, key, value):
#     data[key] = value
#
#
# users.update({'value':'Denys'})
# users.update({'name':'Denys'})
#
# print(users)


# Напиши функцію count_values(data), яка:
# приймає список значень
# повертає словник {значення: кількість}

# fruts = ["apple", "banana", "apple"]
#
# def count_values(data):
#     result = {}
#     for item in data:
#         if item in result:
#             result[item] += 1
#         else:
#             result[item] = 1
#     return result
#
#
# print(count_values(fruts))

