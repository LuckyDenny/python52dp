# Оператори розгалужень
# Частина 1
# Рівень 1

# Завдання 1
# Користувач вводить з клавіатури три числа. Залежно від вибору користувача програма виводить на екран суму трьох чисел або добуток трьох чисел.
# a = int(input("Please enter the first number: "))
# b = int(input("Please enter the second number: "))
# c = int(input("Please enter the third number: "))
# action = input("Please enter the action + or * : ")
# if action == "+":
#     print(a + b)
# elif action == "*":
#     print(a * b)
# else:
#     print("Please enter the action + or *")


# Завдання 2
# Користувач вводить з клавіатури три числа. Залежно від вибору користувача програма виводить на екран максимум із трьох, мінімум із трьох або середньоарифметичне трьох чисел.

# a = int(input("Please enter the first number: "))
# b = int(input("Please enter the second number: "))
# c = int(input("Please enter the third number: "))
# action = input("What do you want to output, the maximum number, the minimum number or the average? ")
# if action == "maximum" and b > a and b > c:
#     print(f"The maximum number is {b}")
# elif action == "maximum" and a > b and a > c:
#     print(f"The maximum number is {a}")
# elif action == "maximum" and c > b and c > a:
#     print(f"The maximum number is {c}")
# if action == "minimum" and b < a and b < c:
#     print(f"The minimum number is {b}")
# elif action == "minimum" and a < b and a < c:
#     print(f"The minimum number is {a}")
# elif action == "minimum" and c < b and c < a:
#     print(f"The minimum number is {c}")
# elif action == "average":
#     print(f"Okay {(a + c + b) / 3}")

# Рівень 2

# Завдання 3
# Користувач вводить число, що представляє оцінку за шкалою від 1 до 5. Програма повинна вивести текстову інтерпретацію оцінки:
# Дуже погано.
# Погано.
# Задовільно.
# Добре.
# Відмінно.

# mark = int(input("Please enter your mark from 1 to 5: "))
# if mark == 5:
#     print("Відмінно.")
# elif mark == 4:
#     print("Добре.")
# elif mark == 3:
#     print("Задовільно.")
# elif mark == 2:
#     print("Погано.")
# elif mark == 1:
#     print("Дуже погано.")



# Завдання 4
# Користувач вводить з клавіатури кількість метрів. Програма має запропонувати кілька варіантів перекладу і, залежно від вибору користувача, перевести метри в одну або кілька одиниць виміру. Можливі варіанти:
# Перевести в одну з одиниць на вибір: милі, дюйми або ярди.
# Перевести одразу в усі три одиниці (милі, дюйми та ярди) і вивести результати для кожної.
# Перевести в кілометри та сантиметри, якщо користувач обирає цей варіант.

# metric = int(input("Enter the number of meters: "))
# resource = input(f"Який результат потрібен: \n1 - Перевести в одну з одиниць на вибір: милі, дюйми або ярди \n2 - Перевести одразу в усі три одиниці \n3 - Перевести в кілометри та сантиметри \n")
# if resource == "1":
#     xi = int(input("Який результат потрібен: \n1 - милі \n2 - дюйми \n3 - ярди \n"))
#     if xi == 1:
#         print(f"{metric * 0.000621371} mili")
#     elif xi == 2:
#         print(f"{metric * 39.3701} дюйма")
#     elif xi == 3:
#         print(f"{metric * 1.09361} ярда")
# elif resource == "2":
#     print(f"{metric * 0.000621371} мілей, {metric * 39.3701} дюмів, {metric * 1.09361} ярдів")
# elif resource == "3":
#     print(f"{metric * 0.001}км, {metric * 100} см")


# Рівень 3


# Завдання 5
# Користувач вводить два числа і вибирає операцію (додавання, віднімання, множення, ділення, знаходження залишку, піднесення до степеня). Програма повинна виконати вибрану операцію і вивести результат.

# a = int(input("please input a number: "))
# b = int(input("please input b number: "))
# resource = input("please input resource: \n1 - додавання \n2 - віднімання \n3 - множення  \n4 - ділення \n5 - знаходження залишку \n6 - піднесення до степеня \n")
# if resource == "1":
#     print(f"{a} + {b} = {a+b}")
# elif resource == "2":
#     print(f"{a} - {b} = {a-b}")
# elif resource == "3":
#     print(f"{a} * {b} = {a*b}")
# elif resource == "4":
#     print(f"{a} / {b} = {a/b}")
# elif resource == "5":
#     print(f"{a} % {b} = {a%b}")
# elif resource == "6":
#     print(f"{a} ** {b} = {a**b}")



# Завдання 6
# Користувач вводить тризначне число. Програма повинна визначити, чи всі цифри числа однакові. Якщо всі цифри однакові, вивести «Всі цифри однакові», інакше — «Цифри різні».

# a = input("Введіть тризначне число: ")
# if a[0] == a[1] == a[2]:
#     print("Всі цифри однакові")
# else:
#     print("Цифри різні")