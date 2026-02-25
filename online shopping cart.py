from dataclasses import dataclass
from typing import Dict


# Product Class
@dataclass
class Product:
    id: int
    name: str
    price: float


# Shopping Cart Class
class ShoppingCart:
    def __init__(self):
        self.cart: Dict[int, int] = {}   # product_id : quantity

    def add_item(self, product_id: int, quantity: int = 1):
        if product_id in self.cart:
            self.cart[product_id] += quantity
        else:
            self.cart[product_id] = quantity
        print("✅ Item added to cart!")

    def remove_item(self, product_id: int):
        if product_id in self.cart:
            del self.cart[product_id]
            print("❌ Item removed from cart!")
        else:
            print("⚠ Item not found in cart!")

    def view_cart(self, products: Dict[int, Product]):
        if not self.cart:
            print("\n🛒 Your cart is empty!")
            return

        print("\n🛒 Your Shopping Cart")
        print("-" * 40)
        total = 0

        for pid, qty in self.cart.items():
            product = products[pid]
            subtotal = product.price * qty
            total += subtotal
            print(f"{product.name} (x{qty}) - ₹{subtotal:.2f}")

        print("-" * 40)
        print(f"Total Amount: ₹{total:.2f}")

    def checkout(self, products: Dict[int, Product]):
        if not self.cart:
            print("🛒 Cart is empty!")
            return

        self.view_cart(products)
        print("\n🎉 Order Placed Successfully!")
        self.cart.clear()


# Store Class
class Store:
    def __init__(self):
        self.products: Dict[int, Product] = {
            1: Product(1, "Laptop", 55000),
            2: Product(2, "Smartphone", 20000),
            3: Product(3, "Headphones", 2000),
            4: Product(4, "Keyboard", 1500),
            5: Product(5, "charger", 500),
            
            
        }

    def display_products(self):
        print("\n🛍 Available Products")
        print("-" * 40)
        for product in self.products.values():
            print(f"{product.id}. {product.name} - ₹{product.price}")


# Main Program
def main():
    store = Store()
    cart = ShoppingCart()

    while True:
        print("\n====== ONLINE SHOPPING SYSTEM ======")
        print("1. View Products")
        print("2. Add to Cart")
        print("3. Remove from Cart")
        print("4. View Cart")
        print("5. Checkout")
        print("6. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                store.display_products()

            elif choice == "2":
                pid = int(input("Enter Product ID: "))
                qty = int(input("Enter Quantity: "))
                if pid in store.products:
                    cart.add_item(pid, qty)
                else:
                    print("⚠ Invalid Product ID!")

            elif choice == "3":
                pid = int(input("Enter Product ID to remove: "))
                cart.remove_item(pid)

            elif choice == "4":
                cart.view_cart(store.products)

            elif choice == "5":
                cart.checkout(store.products)

            elif choice == "6":
                print("👋 Thank you for shopping!")
                break

            else:
                print("⚠ Invalid choice!")

        except ValueError:
            print("⚠ Please enter valid numbers!")


if __name__ == "__main__":
    main()