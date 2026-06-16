# MY IT PROJECT  phase1
inventory_db = {
                "I001": {"name": "wireless mouse", "price": 19.99, "stock": 50},
                "I002": {"name": "mechanical keyboard", "price": 89.99, "stock": 20},
                "I003": {"name": "USB-C cable", "price": 9.99, "stock": 100},     
                "I004": {"name": "Laptop stand", "price": 34.99, "stock": 15}, 
                }
              

active_coupons =  {
                    "SAVE10": {"discount": 0.10, "min_spend": 20.00},
                    "SAVE25": {"discount": 0.25, "min_spend": 100.00}, 
                    "WELCOME5": {"discount": 0.05, "min_spend": 0.00},
}

 
# phase2
import re 
def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.match(pattern, email):
        return True
    else: 
        return False 
    test_emails = {
    "vicky@gmail.com",
    "user.name@yahoo.com",
    "hello@company.org",
    "notanemail",
    "missing@dotcom",
    "@nogmail.com",
    "spaces in@email.com",
}


# # phase3
user_cart = {}
def add_item():
    item_id = input("enter item ID to add: ").strip().upper()
    if item_id not in inventory_db:
        print(f"error: item '{item_id}' does not exist in inventory.")
        return
    quantity = int(input(f"how many '{inventory_db[item_id]['name']}' do you want?"))
    if quantity > inventory_db[item_id]["stock"]:
        print(f"error: not enough stock. only {inventory_db[item_id]['stock']} available.")
        return
    if item_id in user_cart: 
        user_cart[item_id] += quantity
    else:
        user_cart[item_id]= quantity
    print(f"added {quantity}x {inventory_db[item_id]['name']} to your cart,")
    print(f"current cart: {user_cart}")
    add
#  phase4
def checkout():
    if not user_cart: 
        print("your cart is empty. Ad items first.")
        return
    while True:
        email = input("Enter your email: ").strip()
        if is_valid_email(email):
            print(f"emailaccepted: {email}")
            break
        else:
            print("invaliv email. please try again.")
            
            coupon_code = input("Enter coupon code (or press Enter to skip): ")
            discount_rate = 0.0
        if  coupon_code in active_coupons:
            discount_rate = active_coupons[coupon_code]["discount"]
            print(f"coupon applied! you get {int(discount_rate * 100)}% off.")
        elif coupon_code == "":
            print("No coupon applied.")
        else:
            print("invalid coupon code. No discount applied.")

            print("\n=== order summary ===")
            subtotal = 0.0 

        for item_id, quantity in user_cart.items():
            item = inventory_db[item_id]
            item_total = item["price"] * quantity
            subtotal += item_total
            print(f"{item['name']} x{quantity} = ${item_total:.2f}")

        discount_amount = subtotal * discount_rate
        final_total = subtotal - discount_amount
        print(f"\nsubtotal: ${subtotal:.2f}")
        print(f"Discount:  -${discount_amount:.2f}")
        print(f"Total:   ${final_total:.2f} ")

        for item_id, quantity in user_cart.items():
            inventory_db[item_id]["stock"] -= quantity
            print(f"stock updated for {inventory_db[item_id]['nme']}")

            user_cart.clear()
            print("\ncheckout")

# phase5 
import os 
import json
from datetime import datetime 

def save_receipt(email, coupon_code, discount_rate, cart_snapshot, subtotal, discount_amount, final_total):

    if not os.path.exists("receipts"):
        os.makedirs("receipts")

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    file_timestamp = datetime.now().strftime("%Y_%m_%d_%H%M%S")
    filename = f"receipts/invoice_{file_timestamp}.txt"

    with open(filename, "W") as f:
        f.write("=" * 52 + "\n")
        f.write("        E-COMMERCE TRANSACTION LEDGER\n")
        f.write("=" * 52 + "\n")
        f.write(f"Customer Reference: {email}\n")
        f.write(f"Timestamp Signature: {timestamp}\n")
        f.write("-" * 52 + "\n")
        f.write(f"{'product ID':<12} | {'Item Describe':<20} | {'Qty':<4} | ${item['price']:.2f}\n")
        f.write("-" * 52 + "\n")

    for item_id, quantity in cart_snapshot.items():
        item = inventory_db[item_id]
        f.write(f"{item_id:<12} | {item['name']:<20} | {quamtity:<4} | ${item['price']:.2f}\n")
    
    f.write("-" * 52 + "\n")
    f.write(f"SUBTOTAL:         ${subtotal:.2f}\n")
    if discount_rate > 0:
        f.write(f"APPLIED PROMO DISCOUNT ({coupon_code}): -${discount_amount:.2f}\n")
    f.write("-" * 52 + "\n")
    f.write(f"FINAL TOTAL BALANCE COST:    ${final_total:.2f}\n")
    f.write("=" * 52 + "\n")

    print(f"Receipt saved: {filename}") 

    # phase 6
    def show_inentory():
        print("\n=== ACTIVE COMMERCE COMMODITY INVENTORY ===")
        for item_id, details in inventory_db.items():
            print(f"[{item_id}] {details['name']} | price: ${details['price']} | stock: {details['stock']}")

    while True:
        show_inventory()
        command = input("\nSelect command [add / remove / checkout / exit]:").strip().lower()

        if command == "add":
            ad_item()
        elif command == "remove":
            remove_item()
        elif command == "exit":
            checkout()
        elif command == "exit":
            print("Goodbye! Thank you for shopping with us.")
            break
        else:
            print("ivalid command. please type add, remove, checkout, or exit.")


PROJECT 2  
import requests 
import re 
import os 
from datetime import datetime

monitored_items = [
    {"url": "http://shop.local", "target_price": 100.00},
    {"url": "http://anothershop.local/product", "target_price": 50.00},
]

headers =  {"User-Agent": "Mozilla/5.0"}
if not os.path.exist("logs"):
    os.makedirs("logs")
print("=== Monitored Items ===")
for item in monitored_items:
    print(f"URL: {item['ur']} | Target Price: ${item['target_price']}")
    print("\nLogs folder ready:", os.path.exists("logs"))

import requets 
import re 
import os 
from datetime import datetime

monitored_items = [
    {"url": "http://shop.local", "target_price": 100.00},
]
headers = {"User-Agent": "Mozilla/5.0"}
if not os.path.exists("logs"):
    os.makedirs("logs")

def fetch_page(url):
    response = requests.get(url,headers=headers, timeout=10.0)
    if response.status_code != 200:
        raise requests.exceptions.RequestException(f"Bad status code: {response.status_code}")
    return response.text

def extract_price(html_text):
    pattern = r'class="price"[^>]*>\s*\$([\d,]+\.\d{2})'
    match = re.search(pattern, html_text)
    if not match:
        return None
    price_str = match.group(1).replace(",", "")
    return float(price_str)

