'''
42. E-Commerce Order Processing

Implement:

products
orders
payment methods
delivery system

'''
from abc import ABC, abstractmethod
class Ecommerce(ABC):

    @abstractmethod
    def payment(self):
        pass
    @abstractmethod
    def delivery(self):
        pass

class Product:

    def __init__(self, name, price):
        self.__name = name
        self.__price = price

    def get_price(self):
        return self.__price

    def show_product(self):
        print("Product:", self.__name)
        print("Price: Rs.", self.__price)

class UpiPayment(Ecommerce):

    def payment(self):
        print("Payment completed through UPI.")

    def delivery(self):
        print("Delivery through standard shipping.")

class CardPayment(Ecommerce):

    def payment(self):
        print("Payment completed through Credit/Debit Card.")

    def delivery(self):
        print("Delivery through express shipping.")

class Order:

    def __init__(self, product, payment_method):
        self.__product = product
        self.__payment_method = payment_method

    def place_order(self):
        print("\n-- Order Details -----")

        self.__product.show_product()

        print("Total Amount: Rs.", self.__product.get_price())

        print("\n--- Payment --")
        self.__payment_method.payment()

        print("\n-- Delivery ---")
        self.__payment_method.delivery()

        print("\nOrder placed successfully!")


product = Product("Laptop", 50000)
payment = UpiPayment()
order = Order(product, payment)
order.place_order()

