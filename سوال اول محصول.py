# سوال اول - کلاس Product

class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock
        self.history_sales = []

    def sell(self, count):
        if count <= self.stock:
            self.stock = self.stock - count
            self.history_sales.append(count)
        else:
            print("Not enough stock")

    def sold_total(self):
        total = 0
        for count in self.history_sales:
            total = total + count
        return total

    def __str__(self):
        return "Product: " + self.name + " - Price: " + str(self.price) + " - Stock: " + str(self.stock) + " - Total sold: " + str(self.sold_total())

    def __add__(self, other):
        return self.stock + other.stock


product1 = Product("Laptop", 50000000, 10)
product2 = Product("Mouse", 500000, 20)

product1.sell(3)
product1.sell(2)
product1.sell(10)

product2.sell(5)
product2.sell(4)

print(product1)
print(product2)
print("Total stock:", product1 + product2)
