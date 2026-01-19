# # try except
# try:
#     print(2 / 0)
# except:
#     print("number cant be 0")
# try:
#     amount = int(input("Enter the amount of received item - "))
#     item_type = input("Enter type of item - ")
#     parts_number = int(input("Enter the number of parts - "))
#     parts_amount = amount / parts_number
# except (ValueError, TypeError):
#     print("Amount should be an interger!")
# except ZeroDivisionError:
#     print("Cannt devide by zero!")
# except Exception as ex:
#     print(ex)
# finally:
#     print("Finished !")
#

#
# Створіть програму для розрахунку фінальної ціни товару.
# Запитайте в користувача введення вихідної ціни та відсотка знижки.
# Оберніть перетворення введених даних і обчислення підсумкової ціни в блок try.
# Якщо відбувається помилка перетворення (наприклад, ValueError), перехопіть її в блоці except і виведіть повідомлення про помилку.
# У блоці finally (за необхідності) виведіть повідомлення про завершення обчислень.


# def calculatorPrice():
#     try:
#         price = int(input("Введіть ціну товару: "))
#         sale = int(input("Введіть % знижки: "))
#         if price < 0:
#             raise ValueError("Ціна не може буди відємною!!")
#         if 0 <= sale >=100:
#             raise Exception("Error")
#
#         print(price * (sale / 100))
#         return price, sale
#     except ValueError as e:
#         print("Have error with value",e)
#     except Exception as e:
#         print("Some Error", e)
#     else:
#         print("Operation finished without error")
#     finally:
#         print("Testing finished!")
#
# calculatorPrice()



# try:
#     age = int(input("Enter your age: "))
#     if age < 18:
#         raise Exception("Age must be >= 18")
# except ValueError:
#     print("Error input age")
# except Exception as ex:
#     print(ex)

# Завдання 2
# Розробіть додаток, який запитує суму в доларах і курс обміну на євро, потім обчислює суму в євро.
# Помістіть перетворення вхідних даних і обчислення результату в блок try.
# Перехопіть ValueError для некоректного введення.
# Якщо курс обміну дорівнює нулю, до обчислень перевірте цю умову або згенеруйте виняток (наприклад, raise Exception("Курс обміну не може дорівнювати нулю")).
# У блоці finally виведіть повідомлення про завершення операції.











# def buy_ticket(age, balance, price):
#     try:
#         age = int(age)
#         balance = float(balance)
#
#         if age < 18:
#             raise ValueError("Age must be >= 18")
#
#         if balance < price:
#             raise Exception("Balance must be >= price")
#
#         print("Ticket was paid!")
#     except ValueError as e:
#         print("Have error with value",e)
#     except Exception as e:
#         print("Some Error", e)
#     else:
#         print("Operation finished without error")
#     finally:
#         print("Testing finished!")
#
# buy_ticket(16, 500, 300)
# buy_ticket(26, 500, 300)

#
# buy_ticket("45 ", 500, 300)


# Запитайте в користувача введення оцінок студентів через пробіл (наприклад, "85 90 78").
# У блоці try перетворіть рядок на список чисел і обчисліть середнє значення.
# Перехопіть ValueError, якщо будь-яке значення не вдається перетворити, і ZeroDivisionError, якщо список оцінок виявиться порожнім.
# У блоці finally виведіть повідомлення "Завершення обчислень".





# Симулюйте роботу банкомату, де у користувача запитується сума для зняття.
# У блоці try отримайте суму, перетворіть її на число і перевірте, що сума кратна 10 і не перевищує заданий баланс (наприклад, 1000).
# Перехопіть ValueError, якщо введення некоректне.
# Якщо сума не відповідає вимогам, за допомогою raise згенеруйте виняток (наприклад, raise Exception("Некоректна сума для зняття")) і перехопіть його в блоці except.
# У блоці finally виведіть повідомлення про завершення транзакції.












