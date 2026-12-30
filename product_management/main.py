from product_management.product import Product


def main():

    products = [
        Product("Shirt", 200, 30, "Clothes"),
        Product("Laptop", 2000, 5, "Technology"),
        Product("Apple Smartphone", 1500, 8, "Phone"),
    ]

    # Main menu
    while True:

        print("\n========== PRODUCT MANAGEMENT ==========")
        print("1. Show all products")
        print("2. Sell product")
        print("3. Restock product")
        print("4. Apply discount")
        print("5. Calculate inventory value")
        print("6. Show low stock products")
        print("7. Exit")
        print("8. Search product")

        choice = input("Choose an option: ")

        # Show all products
        if choice == "1":

            for index, product in enumerate(products, start=1):
                print(f"\nProduct ID: {index}")
                product.display_info()

        # Sell product
        elif choice == "2":

            for index, product in enumerate(products, start=1):
                print(f"{index}. {product.name}")

            try:
                product_id = int(input("Enter product ID: "))
                quantity = int(input("Enter quantity: "))

                if 1 <= product_id <= len(products):
                    products[product_id - 1].sell(quantity)
                else:
                    print("Invalid product ID")

            except ValueError as error:
                print(f"Error: {error}")

        # Restock product
        elif choice == "3":

            for index, product in enumerate(products, start=1):
                print(f"{index}. {product.name}")

            try:
                product_id = int(input("Enter product ID: "))
                quantity = int(input("Enter quantity: "))

                if 1 <= product_id <= len(products):
                    products[product_id - 1].restock(quantity)
                else:
                    print("Invalid product ID")

            except ValueError as error:
                print(f"Error: {error}")

        # Apply discount
        elif choice == "4":

            for index, product in enumerate(products, start=1):
                print(f"{index}. {product.name}")

            try:
                product_id = int(input("Enter product ID: "))

                if 1 <= product_id <= len(products):

                    percent = float(input("Enter discount percentage: "))

                    new_price = products[product_id - 1].apply_discount(percent)

                    print(f"Original price: ${products[product_id - 1].price:.2f}")
                    print(f"New price: ${new_price:.2f}")

                else:
                    print("Invalid product ID")

            except ValueError as error:
                print(f"Error: {error}")

        # Calculate inventory value
        elif choice == "5":

            total_value = sum(product.price * product.stock for product in products)

            print(f"Total inventory value: ${total_value:.2f}")

        # Show low stock products
        elif choice == "6":

            found = False

            for product in products:

                if product.stock < 10:
                    product.display_info()
                    found = True

            if not found:
                print("No products with low stock")

        # Exit
        elif choice == "7":

            print("Goodbye!")
            break

        # Search product
        elif choice == "8":

            search_name = input("Enter product name: ").strip().lower()

            found = False

            for product in products:

                if search_name in product.name.lower():
                    product.display_info()
                    found = True

            if not found:
                print("Product not found")

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
