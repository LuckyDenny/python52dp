# Завдання 1
# Є словник: capitals = {"Україна": "Київ", "Польща": "Варшава", "Німеччина": "Берлін"}
#
# Виведи усі ключі (назви країн).
# Виведи усі значення (столиці).
# Додай до словника ще одну країну.

# capitals = {"Україна": "Київ", "Польща": "Варшава", "Німеччина": "Берлін"}
# print(list(capitals.keys()))
# print(list(capitals.values()))
# capitals["Турція"] = "Анкара"
# print(list(capitals.keys()))
# print(list(capitals.values()))



# Завдання 2
#
# Створи словник prices, де зберігаються товари і їхня ціна:
#
# {"яблуко": 15, "банан": 20, "груша": 18}
#
# Попроси користувача ввести назву товару і виведи його ціну.
# Якщо товару немає — повідом: Такого товару немає в магазині.
#
# prices = {"яблуко": 15, "банан": 20, "груша": 18}
# ask = input("Введіть назву товару: ")
# if ask in prices:
#     print(prices[ask])
# else:
#     print("Данного товару не має")



# Завдання 3
# Створіть програму «Фірма», яка зберігає інформацію про працівників: ПІБ, телефон, корпоративний email, назва посади,
# номер кабінету, Skype. Реалізуйте можливість додавати, видаляти, знаходити та змінювати дані. Використовуйте словник
# для збереження інформації.
#
# firma = {}
# while True:
#     print("\n--- Меню фірми ---")
#     print("1. Додати працівника")
#     print("2. Видалити працівника")
#     print("3. Знайти працівника")
#     print("4. Змінити дані")
#
#     ask = input('Виберіть дію: ')
#
#     if ask == '1':
#         pib = input("Введіть ПІБ: ")
#         firma[pib] = {
#             "Phone": input("Телефон: "),
#             "Email": input("Email: "),
#             "Posada": input("Посада: "),
#             "Room": input("Номер кабінету: "),
#             "Skype": input("Skype: ")
#         }
#
#     elif ask == "2":
#         pib = input("Введіть ПІБ працівника для видалення: ")
#         if pib in firma:
#             firma.pop(pib)
#         else:
#             print("Працівника не знайдено.")
#
#     elif ask == "3":
#         pib = input("Кого шукаємо? (ПІБ): ")
#         worker = firma.get(pib)
#         if worker:
#             print(f"\nІнформація про {pib}:")
#             for key, value in worker.items():
#                 print(f"{key}: {value}")
#         else:
#             print("Працівника не знайдено.")
#
#     elif ask == "4":
#         pib = input("ПІБ працівника, дані якого треба змінити: ")
#         if pib in firma:
#             print("Що саме змінити? (Phone, Email, Posada, Room, Skype)")
#             field = input("Введіть назву поля: ")
#             if field in firma[pib]:
#                 new_value = input(f"Введіть нове значення для {field}: ")
#                 firma[pib][field] = new_value
#         else:
#             print("Працівника не знайдено.")
#     print(firma)



# Завдання 4
# Напишіть функцію, яка об'єднує два словники. Якщо у них є спільні ключі, значення повинні складатися.
#

# def merge_and_sum(dict1, dict2):
#     result = dict1.copy()
#
#     for key, value in dict2.items():
#         if key in result:
#             result[key] += value
#         else:
#             result[key] = value
#     return result
#
# capitals = {"Україна": "Київ", "Польща": "Варшава", "Німеччина": "Берлін"}
# prices = {"яблуко": 15, "банан": 20, "груша": 18}
#
# sumDict = merge_and_sum(capitals, prices)
# print(sumDict)



# Завдання 5: Підрахунок кількості слів у тексті
# Напишіть програму, яка підраховує кількість кожного слова у введеному тексті та зберігає цю інформацію в словнику.

# text = input("Введіть текст: ")
# words = text.lower().split()
# word_count = {}
#
# for word in words:
#     if word in word_count:
#         word_count[word] += 1
#     else:
#         word_count[word] = 1
# for word, count in word_count.items():
#     print(f"{word}: {count}")