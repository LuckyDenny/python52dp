# Завдання 1. Привітання
# Попроси користувача ввести своє ім’я та виведи привітання.
# Приклад:
# Enter your name: Iryna
# Hello, Iryna! Welcome to Python world!
name = input("Enter your name: ")
print("Hello, ",name, "! Welcome to Python world!", sep='')


# Завдання 2. Моя улюблена книга
# Створи змінну book і попроси користувача ввести назву улюбленої книги.
# Потім виведи фразу:
# My favorite book is [назва книги]
book = input("Enter favorite your book: ")
print("My favorite book is:", book)


# Завдання 3. Про тебе
# Запитай у користувача:
# його ім’я,
# місто,
# улюблений колір.
# Виведи коротке речення:
# My name is Anna, I live in Lviv and my favorite color is blue.
name = input("Enter your name: ")
city = input("Enter your city: ")
color = input("Enter your favorite color: ")
print("My name is ", name,", I live in ", city, " and my favorite color is ", color, ".", sep='')


# Завдання 4. Мрія
# Створи змінну dream — нехай користувач напише, про що мріє.
# Виведи:
# I dream about [мрія користувача]
dream = input("Enter your favorite dream: ")
print("I dream about", dream)




# Завдання 5. Діалог
# Попроси користувача ввести два рядки — запитання та відповідь.
# Потім виведи їх як діалог:
# Question: What’s your favorite food?
# Answer: Pizza!
question = input("Enter your question: ")
answer = input("Enter your answer: ")
print(question)
print(answer)


# Завдання 6. Підпис
# Створи три змінні: name, surname, country.
# Виведи їх у одному рядку так:
# My name is Iryna Moria from Ukraine.
name = "Iryna"
surname = "Moria"
country = "Ukraine"
print("My name is ", name," ", surname, " from ", country,".", sep='')