
class Product:
    def __init__(self, name, price, stock, category):

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Product name cannot be empty")

        if price <= 0:
            raise ValueError("Price must be positive")

        if stock < 0:
            raise ValueError("Stock cannot be negative")

        if not isinstance(category, str) or not category.strip():
            raise ValueError("Category cannot be empty")

        self.name = name.strip()
        self.price = price
        self.stock = stock
        self.category = category.strip()

    def display_info(self):
        print(
            f"Product: {self.name} | "
            f"Price: ${self.price:.2f} | "
            f"Stock: {self.stock} | "
            f"Category: {self.category}"
        )

    def sell(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if quantity > self.stock:
            raise ValueError("Not enough stock")

        self.stock -= quantity
        print(f"{quantity} {self.name}(s) sold successfully!")

    def restock(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        self.stock += quantity
        print("Stock updated successfully!")

    def apply_discount(self, percent):
        if not 0 <= percent <= 50:
            raise ValueError("Discount must be between 0 and 50")

        return self.price * (1 - percent / 100)
