class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        return self.price * self.quantity


class Bill:
    def __init__(self, tax_percent=5):
        self.products = []
        self.tax_percent = tax_percent

    def add_product(self, product):
        self.products.append(product)

    def calculate_subtotal(self):
        subtotal = 0
        for product in self.products:
            subtotal += product.total_price()
        return subtotal

    def calculate_tax(self):
        return self.calculate_subtotal() * self.tax_percent / 100

    def calculate_total(self):
        return self.calculate_subtotal() + self.calculate_tax()

    def display_bill(self):
        print("\n" + "=" * 60)
        print(" " * 22 + "FINAL BILL")
        print("=" * 60)
        print(f"{'Product':<20}{'Price':<10}{'Qty':<10}{'Total':<10}")
        print("-" * 60)

        for product in self.products:
            print(f"{product.name:<20}{product.price:<10}{product.quantity:<10}{product.total_price():<10}")

        print("-" * 60)
        print(f"{'Subtotal':<40}{self.calculate_subtotal():.2f}")
        print(f"{'Tax (' + str(self.tax_percent) + '%)':<40}{self.calculate_tax():.2f}")
        print(f"{'Grand Total':<40}{self.calculate_total():.2f}")
        print("=" * 60)


# Main Program
bill = Bill(tax_percent=5)

n = int(input("Enter number of products -> "))

for i in range(n):
    print(f"\nEnter details of product {i+1}")
    name = input("Product name: ")
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))

    product = Product(name, price, quantity)
    bill.add_product(product)

bill.display_bill()