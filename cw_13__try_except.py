# try except

try:
    print(2/0)
except:
    print("number cant be 0")


try:
    amount = int(input("Enter the amount of received item - "))
    item_type = input("Enter the item type - ")
    parts_number = int(input("Enter the number of parts - "))
    parts_amount = amount / parts_number
except TypeError:
    print("Amount shout be an interger!")
except ZeroDivisionError:
    print("Cannot divide by zero!")
except Exception as ex:
    print(ex)
