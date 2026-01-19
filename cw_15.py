import pickle
import os
import string
import json


# numbers = [1, 2, 3, 4, 5]
#
# serial_data = pickle.dumps(numbers)
# print(f"Serial data: {serial_data}")
# deserialized_data = pickle.loads(serial_data)
# print(f"Deserialized data: {deserialized_data}")
# print(numbers)
#
#
# def create_path(file_name):
#     script_dir = os.path.dirname(os.path.realpath(__file__))
#     print(script_dir)
#     return os.path.join(script_dir, file_name)
#
# print(create_path('cw_15.py'))
#
# def serialize(file_name, data):
#     with open(create_path(file_name), 'wb') as file:
#         pickle.dump(data, file)
#
# def deserialize(file_name):
#     with open(create_path(file_name), 'rb') as file:
#         data = pickle.load(file)
#     return data
#
# try:
#     letters = [s for s in string.ascii_lowercase]
#     file_name = 'letters.dat'
#     print(f"original letters: {letters}")
#
#     serialize(file_name, letters)
#     letters_restored = deserialize(file_name)
#     print(f"Deserialized letters: {letters_restored}")
#
# except Exception as e:
#     print(e)




# capitals = {
#     'Italy': 'Rome',
#     'Spain': 'Madrid',
#     'Germany': 'Berlin',
# }
#
# print(capitals)
#
# serialized_capitals = json.dumps(capitals)
# print(f"JSON capitals {serialized_capitals}")
#
# deserialized_capitals = json.loads(serialized_capitals)
# print(f"deserialized cap: {deserialized_capitals}")
#
# def create_path(file_name):
#     script_dir = os.path.dirname(os.path.realpath(__file__))
#     print(script_dir)
#     return os.path.join(script_dir, file_name)
#
# def json_serialized(file_name, data):
#     path = create_path(file_name)
#     with open(path, 'w') as f:
#         json.dump(data, f, indent=4)
#
#
# def json_deserialized(file_name):
#     path = create_path(file_name)
#     with open(path, 'r') as f:
#         data = json.load(f)
#     return data
#
# try:
#     file_name = "employee.json"
#
#     employee_dict = {
#         "company": "Microsoft",
#         "employees": [
#             {
#                 'name': "Bill",
#                 'age': 20,
#                 "department": "Sales"
#             },
#             {
#                 'name': "Djon",
#                 'age': 20,
#                 "department": "Sales"
#             }
#         ]
#     }
#
#     json_serialized(file_name, employee_dict)
#     print(json_serialized(file_name))
#
# except Exception as e:
#     print(e)

# Завдання 1
# Користувач заповнює з клавіатури список цілих. Стисніть отримані дані та збе­ре­жіть їх у файл. Після цього завантажте дані з файлу в новий список.

# Завдання 2
# При старті програми з'являється меню з наступними пунктами:
# Завантаження даних;
# Збереження даних;
# Додавання даних;
# Видалення даних.
# Використайте список цілих як сховища даних. Також застосуйте стиснення/роз­па­кування даних.