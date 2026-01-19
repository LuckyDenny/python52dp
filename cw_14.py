# import os
# os.mkdir("F:\ITstep\Lessons", 0o755)

# try:
#     file = open("test.txt", 'w')
#     data = "Hello from python\n"
#     for i in range(5):
#         file.write(str(i) +data)
#     file.close()
# except FileNotFoundError as e:
#     print(e)
#
# str_lists = ['a\n', 'b\n', 'c\n']
#
# try:
#     file = open("test.txt", 'w')
#     file.writelines(str_lists)
#     file.close()
# except FileNotFoundError as e:
#     print(e)

# try:
#     file = open('test.txt', 'r')
#     data = file.read(15)
#     print(data)
#     data = file.read(15)
#     print(data)
#
#
#     line1 = file.readline()
#     print(line1)
#     lines = file.readlines()
#     print(lines)
#     file.close()
# except FileNotFoundError as e:
#     print(e)
#
#
# f = open('test.txt', 'a', encoding='utf-8')
# f.write('Додали новий рядок')
# f.close()
#
#
# with open('test.txt', 'r', encoding='utf-8') as file, open('newdata.txt', 'w', encoding='utf-8') as newfile:
#     data = file.read()
#     newfile.write(data)

#
# def replaceTextInFile(fileName, oldText, newText):
#     with open(fileName, encoding='utf-8') as file:
#         data = file.read()
#         data = data.replace(oldText, newText)
#
#     with open(fileName, 'w', encoding='utf-8') as file:
#         file.write(data)
#
#
# def readFromFile(fileName):
#     with open(fileName, encoding='utf-8') as file:
#         data = file.read()
#         print(data)
#
# try:
#     replaceTextInFile('test.txt', '0Hello from python', 'Python')
#     readFromFile('test.txt')
# except:
#     pass
#
#
# def wordCounter(nameFile):
#     nWords = 0
#     with open(nameFile, encoding='utf-8') as file:
#         data = file.read()
#         words = data.split()
#         for word in words:
#             if not word.isnumeric():
#                 nWords += 1
#     return nWords
#
# print(wordCounter('test.txt'))

# Завдання 1
# Напишіть програму, яка створює текстовий файл output.txt і записує в нього рядок "Hello, world!".

# with open('output.txt', 'w', encoding='utf-8') as f:
#     f.write('Hello World!')


# Завдання 2
# Напишіть програму, яка відкриває файл output.txt, читає його вміст і виводить у консоль.

# with open('output.txt', 'r', encoding='utf-8') as f:
#     print(f.read())

# Завдання 3
# Напишіть програму, яка підраховує кількість рядків у файлі data.txt і виводить результат.

# with open('data.txt', 'w', encoding='utf-8') as f:
#     f.write('He235th32q4!\n rthgrth\n ertgt\n')
#
# with open("data.txt", 'r', encoding='utf-8') as f:
#     lines = f.readlines()
#     count = len(lines)
#     print(count)

# Завдання 4
# Напишіть програму, яка відкриває файл data.txt, аналізує його вміст і створює звіт summary.txt, у якому вказується кількість рядків, слів і символів у файлі.

# def createNewFailStatistic(oldFile):
#     with open(oldFile, 'r') as f:
#         lines = f.readlines()
#         countLines = len(lines)
#         f.seek(0)
#         data = f.read()
#         words = data.split()
#         nWords = len(words)
#     return (countLines, nWords)
#
# print(createNewFailStatistic('data.txt'))





# Завдання 5: “Щоденник настрою”
#  Умова
# Програма запитує у користувача:
# ім’я
# настрій (happy / sad / tired / excited тощо)
# Записує інформацію у файл mood.txt у форматі:
# Ім'я: Олена | Настрій: happy
# Якщо файл уже існує — дописує новий рядок
# Після запису програма:
# читає весь файл
# виводить його вміст на екран - Порахуй, скільки разів зустрічається кожен настрій