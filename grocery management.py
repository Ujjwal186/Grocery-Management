from collections import deque
import time

products = {}
product_codes = set()
orders = deque()
history = []
categories = {"Grocery": {}}

class Node:
    def __init__(self, code):
        self.code = code
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def add(self, code):
        new_node = Node(code)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head

            while temp.next is not None:
                temp = temp.next

            temp.next = new_node

    def display(self):
        temp = self.head

        print("HEAD", end="")

        while temp is not None:
            print(" ->", products[temp.code]["name"], end="")
            temp = temp.next

        print(" -> None")




def add_product():

    code = input("Enter product code: ")
    name = input("Enter product name: ")
    category = input("Enter category: ")

    if code == "" or name == "" or category == "":
        print("Please enter all details!")
        return

    if code in product_codes:
        print("Product already exists!")
        return

    try:
        quantity = int(input("Enter quantity: "))

        if quantity < 0:
            print("Quantity cannot be negative!")
            return

    except ValueError:
        print("Enter a valid quantity!")
        return

    products[code] = {
        "name": name,
        "quantity": quantity,
        "category": category
    }

    product_codes.add(code)

    if category not in categories["Grocery"]:
        categories["Grocery"][category] = []

    categories["Grocery"][category].append(code)

    print("Product added successfully!")




def display_products():

    if len(products) == 0:
        print("No products available!")
        return

    for code in products:
        print(
            code,
            products[code]["name"],
            products[code]["quantity"],
            products[code]["category"]
        )

def search_product():

    code = input("Enter product code: ")

    if code in products:

        print("Product:", products[code]["name"])
        print("Quantity:", products[code]["quantity"])
        print("Category:", products[code]["category"])

        history.append(code)

    else:
        print("Product not found!")




def add_order():

    code = input("Enter product code: ")

    if code not in products:
        print("Product not found!")
        return

    try:
        quantity = int(input("Enter order quantity: "))

        if quantity <= 0:
            print("Quantity must be positive!")
            return

    except ValueError:
        print("Invalid quantity!")
        return

    if quantity > products[code]["quantity"]:
        print("Not enough stock!")
        return

    orders.append([code, quantity])

    print("Order added successfully!")




def process_order():

    if len(orders) == 0:
        print("No orders available!")
        return

    order = orders.popleft()

    code = order[0]
    quantity = order[1]

    if quantity <= products[code]["quantity"]:

        products[code]["quantity"] -= quantity

        print("Order processed successfully!")
        print("Product:", products[code]["name"])
        print("Remaining stock:", products[code]["quantity"])

    else:
        print("Not enough stock to process order!")

    print("Pending orders:", len(orders))




def view_orders():

    if len(orders) == 0:
        print("No pending orders!")
        return

    for order in orders:
        code = order[0]
        quantity = order[1]

        print(products[code]["name"], "-", quantity, "units")




def view_history():

    if len(history) == 0:
        print("No search history!")
        return

    for code in reversed(history):
        print(code, "-", products[code]["name"])



def previous_product():

    if len(history) < 2:
        print("No previous product available!")
        return

    history.pop()

    code = history[-1]

    print("Previous product:", products[code]["name"])



def display_linked_list():

    linked = LinkedList()

    for code in products:
        linked.add(code)

    if linked.head is None:
        print("No products available!")
    else:
        linked.display()




def display_categories():

    if len(categories["Grocery"]) == 0:
        print("No categories available!")
        return

    print("Grocery")

    for category in categories["Grocery"]:

        print("  ", category)

        for code in categories["Grocery"][category]:
            print("     ", products[code]["name"])




def performance_test():

    for size in [100, 1000, 10000]:

        test_products = {}

        for i in range(size):
            code = "P" + str(i)
            test_products[code] = i

        target = "P" + str(size - 1)

     
        start = time.perf_counter()

        for i in range(100):
            test_products.get(target)

        end = time.perf_counter()

        dictionary_time = (end - start) / 100

       
        start = time.perf_counter()

        for i in range(100):
            for code in test_products:
                if code == target:
                    break

        end = time.perf_counter()

        linear_time = (end - start) / 100

        print("\nRecords:", size)
        print("Dictionary time:", dictionary_time)
        print("Linear search time:", linear_time)




while True:

    print("\n========== GROCERY SHOP ==========")

    print("1. Add Product")
    print("2. Display Products")
    print("3. Search Product")
    print("4. Add Order")
    print("5. Process Order")
    print("6. Pending Orders")
    print("7. View Search History")
    print("8. Previous Product")
    print("9. Display Linked List")
    print("10. Display Categories")
    print("11. Performance Test")
    print("12. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        display_products()

    elif choice == "3":
        search_product()

    elif choice == "4":
        add_order()

    elif choice == "5":
        process_order()

    elif choice == "6":
        view_orders()

    elif choice == "7":
        view_history()

    elif choice == "8":
        previous_product()

    elif choice == "9":
        display_linked_list()

    elif choice == "10":
        display_categories()

    elif choice == "11":
        performance_test()

    elif choice == "12":
        print("Thank you for using Grocery Shop!")
        break
    else:
        print("Invalid choice! Try again.")

