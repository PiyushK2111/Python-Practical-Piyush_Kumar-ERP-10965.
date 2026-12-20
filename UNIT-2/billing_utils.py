# Piyush_Kumar_10965_Unit:2_2.1

# Store inventory using nested dictionary
inventory={
    "P101":{"name":"Rice","price":100,"stock":20,"category":"Grocery"},
    "P102":{"name":"Sugar","price":50,"stock":30,"category":"Grocery"},
    "P103":{"name":"Soap","price": 40,"stock":25,"category":"Personal Care"},
    "P104":{"name":"Shampoo","price":120,"stock":15,"category":"Personal Care"},
    "P105":{"name":"Milk","price":60,"stock":20,"category":"Dairy"}
}

# Promotional categories
promo_categories={"Grocery","Dairy"}

# Cart stored in a list
cart=[]

# Add item to cart
def add_to_cart(code,quantity):
    if code in inventory:
        if quantity<=inventory[code]["stock"] and quantity>0:
            item={
                "code":code,
                "name":inventory[code]["name"],
                "price":inventory[code]["price"],
                "quantity":quantity,
                "category":inventory[code]["category"]
            }
            cart.append(item)
            inventory[code]["stock"]-=quantity
            print("Item added successfully!")
        else:
            print("Insufficient stock!")
    else:
        print("Invalid product code!")

# Calculate bill
def calculate_bill():
    subtotal=0
    promo_discount=0
    purchased_categories=set()
    for item in cart:
        amount=item["price"]*item["quantity"]
        subtotal+=amount
        purchased_categories.add(item["category"])

        # 10% discount on promotional categories
        if item["category"] in promo_categories:
            promo_discount+=amount*0.10

    # Compare purchased and promotional categories
    matching_categories=purchased_categories.intersection(promo_categories)
    amount_after_promo=subtotal-promo_discount

    # Tiered discount
    if amount_after_promo>=5000:
        discount=amount_after_promo*0.10
    elif amount_after_promo>=2000:
        discount=amount_after_promo*0.05
    else:
        discount=0

    # GST calculation (18%)
    taxable_amount=amount_after_promo-discount
    gst=taxable_amount*0.18
    total=taxable_amount+gst
    return subtotal,promo_discount,discount,gst,total,matching_categories
