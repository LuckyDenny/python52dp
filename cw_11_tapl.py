# # list / tuple / set
# # create tuple
#
# my_tuple1 = ()
# print(type(my_tuple1))
# my_tuple2 = tuple([1, 2, 3])
# print(type(my_tuple2))
#
# my_tuple3 = ('one', 'two', '123', 4, True, [1, 2, 3], 4)
# print(my_tuple3)
#
# users = [
#     ('Anna', '8967798'),
#     ('Max', '325235')
# ]
#
# for name, phone in users:
#     print(f'Name: {name}, Phone: {phone}')
#
# t = (1,)
# print(type(t))
#
#
# def process_order(price, is_premium):
#     bonus = 0
#     status = 'processed'
#     if is_premium:
#         bonus = price  * 0.1
#         final_price = price * 0.9
#
#     else:
#         final_price = price
#
#     return final_price, bonus, status
#
# result = process_order(price=100, is_premium=True)
# print(result)
#
# final_price, bonus, status = process_order(price=100, is_premium= True)
#
# print(f"price: {final_price},\nbonus: {bonus},\nstatus: {status}")
#
# # set()
#
# set1 = {1, 2, 3}
# set2 = {'Bob', 'Bill', 'Max'}
# set3 = {23, 'Nick', 3.14, True, (1, 2, 3)}
# print(type(set3))
# set4 = set((10, 20, 30))
# print(type(set4))
#
# uniqueUser = {'Bill', 'Bob', 'Joe', 'Bill'}
# print(uniqueUser)
#
# setA = {1, 3, 2}
# setB = {3, 2, 1}
# print(setA == setB)
#
# setA.add(4)
# setA.update([5, 6, 7])
#
# setA.remove(5)
# setA.discard(1)
# print(setA)
# setA.pop()
# print(setA)
#
#
# products1 = {'iphone 11', 'iphone 12', 'iphone 13'}
# products2 = {'iphone 13', 'iphone 14', 'iphone 15'}
#
# print(f"products1: {products1}")
# print(f"products2: {products2}")
#
# print("------------Intersection-------------")
# print(products1.intersection(products2))
# print(products1 & products2)
#
# print("------------Union-------------")
# print(products1.union(products2))
# print(products1 | products2)
#
# print("------------Difference-------------")
# print(products1.difference(products2))
# print(products1 - products2)
#
# fset = frozenset(setA)
# print(fset)
#
#
# allPizzaTypes = ['Margarita', '4Cheese', 'Margarita', 'Franchesko', 'Meat', 'Carbonara']
# uniquePizzaTypes = list(set(allPizzaTypes))
# print(uniquePizzaTypes)
#
# userApp1 = ['user123', 'qwerty6', 'admin4', 'student3']
# userApp2 = ['user123', 'qwerty5', 'admin4', 'student6']
#
# print(set(userApp1) | set(userApp2))
# print(set(userApp1) - set(userApp2))
# print(set(userApp1) & set(userApp2))

# user = [
#     ('Denys', (29), 'Dnipro'),
# ]
# print(user)
#
#
# point = (5, 10)
# x, y = point
# print(f"x: [{x}], y: [{y}]")
#
#
# students = [
#     ("Anna", 90),
#     ("Mark", 75),
#     ("Olena", 88)
# ]
# for name, mark in students:
#     if mark >= 80:
#         print(name, mark)
#
# skills = set()
# skills.update(['Python', 'Git', 'SQL'])
# skills.remove('Git')
# print(skills)
#
# def get_min_max(numbers):








