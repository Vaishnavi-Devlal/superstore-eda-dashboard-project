# EDA Project

import pandas as pd
import numpy as np
import random
from faker import Faker

fake = Faker()

# Step 2: base lists
categories = {
    "furniture": ["Office Chair", "Study Table", "Sofa","Book Shelf","Dinning Table"],
    "Office Supplies": ["Pen","Notebook","Stapler","File Folder","Calculator"],
    "Electronics": ["Laptop","Keyboard","Mouse","Headphones","Monitor"],
    "Grocery": ["Rice Bag","Cooking Oil","Sugar","Snacks","Juice Pack"],
}

regions = ["North","South","East","West"]
payment_modes = ["Cash","Credit Card","UPI","Net Banking"]
delivery_status = ["Delivered","Returned","Pending","Cancelled"]
customer_segments = ["Consumer","Corporate","Home Office"]

# Step 3: Generate dataset
records = []

for i in range(1000):

    order_id = f"ORD{1000 + i}"
    order_date = fake.date_between(start_date='-2y', end_date='today')
    ship_date = order_date + pd.Timedelta(days=random.randint(1,7))

    customer_name = fake.name()
    customer_id = f"CUST{random.randint(100, 999)}"
    customer_segment = random.choice(customer_segments)

    category = random.choice(list(categories.keys()))
    product_name = random.choice(categories[category])
    product_id = f"Prod{random.randint(1000, 9999)}"

    region = random.choice(regions)
    state = fake.state()
    city = fake.city()

    quantity = random.randint(1,10)
    unit_price = random.randint(100,5000)
    discount = random.choice([0,5,10,15,20])

    sales_amount = quantity * unit_price * (1 - discount / 100)
    cost_price = sales_amount * random.uniform(0.6,0.9)
    profit = sales_amount - cost_price

    stock_left = random.randint(0, 50)

    if stock_left < 10:
        auto_reorder = "yes"
        reorder_quantity = random.randint(20, 50)
    else:
        auto_reorder = "no"
        reorder_quantity = 0

    supplier_name = fake.company()
    supplier_email = fake.company_email()
    payment_mode = random.choice(payment_modes)
    delivery = random.choice(delivery_status)

    records.append({
        "order id": order_id,
        "order date": order_date,
        "ship date": ship_date,
        "customer id": customer_id,
        "customer name": customer_name,
        "customer segment": customer_segment,
        "product id": product_id,
        "product name": product_name,
        "category": category,
        "region": region,
        "state": state,
        "city": city,
        "quantity": quantity,
        "unit price": unit_price,
        "discount (%)": discount,
        "sales amount": round(sales_amount, 2),
        "cost price": round(cost_price, 2),
        "profit": round(profit, 2),
        "payment mode": payment_mode,
        "delivery status": delivery,
        "supplier name": supplier_name,
        "supplier_email": supplier_email,
        "stock_left": stock_left,
        "auto_reorder": auto_reorder,
        "reorder quantity": reorder_quantity
    })

# Step 4: Save AFTER loop
df = pd.DataFrame(records)

try:
    df.to_csv("superstore_management_system_NEW.csv", index=False)
    print("Dataset generated successfully ")
except PermissionError:
    print("Please close the CSV file if it's open")

print(len(records))