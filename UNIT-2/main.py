# Piyush_Kumar_10965_Unit:2_2.1

# main.py
import billing_utils as b
import math
from datetime import datetime
print("===== MODULAR RETAIL BILLING SYSTEM =====")
while True:
    print("\nAvailable Products:")
    for code,item in b.inventory.items():
        print(code,item["name"],"Rs.",item["price"],
              "Stock:",item["stock"])
    print("\n1. Add Item")
    print("2. Generate Bill")
    print("3. Exit")
    choice=input("Enter choice: ")
    if choice=="1":
        code=input("Enter product code: ")
        quantity=int(input("Enter quantity: "))
        b.add_to_cart(code,quantity)
    elif choice=="2":
        if len(b.cart)==0:
            print("Cart is empty!")
        else:
            subtotal,promo,discount,gst,total,categories=b.calculate_bill()

            # Use math.fsum for accurate summation
            total=math.fsum([subtotal-promo-discount,gst])
            print("\n========== FINAL INVOICE ==========")
            print("Date:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
            print("\nPurchased Items:")
            for item in b.cart:
                amount=item["price"]*item["quantity"]
                print(item["name"],
                      "x",item["quantity"],
                      "= Rs.",amount)
            print("\nSubtotal: Rs.",subtotal)
            print("Promotional Discount: Rs.",promo)
            print("Tiered Discount: Rs.",discount)
            print("GST (18%): Rs.",round(gst, 2))
            print("-----------------------------------")
            print("Final Amount: Rs.", round(total, 2))
            print("-----------------------------------")
            print("Purchased Categories:",categories)
            print("Thank you for shopping!")
            break
    elif choice=="3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
