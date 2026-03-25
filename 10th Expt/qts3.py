class Product:
    def __init__(self, p_id, p_name, price, quantity):
        self.p_id = p_id
        self.p_name = p_name
        self.price = price
        self.quantity = quantity

    def calc_total(self):
        self.total_amount = self.price * self.quantity  

    def product_details(self):
        print(f"Product Id: {self.p_id}")
        print(f"Product Name: {self.p_name}")
        print(f"Price: {self.price}")
        print(f"Quantity: {self.quantity}")
        print(f"Total Amount: {self.total_amount}")

p_id = int(input("Enter the Id of the product: "))
p_name = input("Enter the name of the Product: ")
price = float(input("Enter the price: "))
quantity = int(input("Enter the quantity: "))

productObj = Product(p_id, p_name, price, quantity)
productObj.calc_total()
productObj.product_details()