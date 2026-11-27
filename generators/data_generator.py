import pandas as pd
from faker import Faker
import random
from datetime import date, timedelta
from pathlib import Path

fake = Faker()


def generate_customers(count):
    customers = []

    for i in range(1, count + 1):
        customer = {
            "customer_id": f"CUST-{i:05d}",
            "name": fake.name(),
            "email": f"customer{i}@example.com",
            "country": fake.country()
        }

        customers.append(customer)

    return pd.DataFrame(customers)

def generate_products(count):
    products = []

    categories = {
        "Electronics": ["Laptop", "Smartphone", "Headphones"],
        "Clothing": ["T-Shirt", "Jeans", "Jacket"],
        "Home & Kitchen": ["Blender", "Microwave", "Cookware"],
        "Sports": ["Football", "Dumbbell", "Tennis Racket"],
        "Books": ["Fiction", "Biography", "Programming"]
    }

    for i in range(1, count + 1):
        category = random.choice(list(categories.keys()))

        product = {
            "product_id": f"PROD-{i:05d}",
            "product_name": random.choice(categories[category]),
            "category": category,
            "price": round(random.uniform(10, 1000), 2)
        }

        products.append(product)

    return pd.DataFrame(products)

def generate_orders(count, customers, products):
    orders = []

    customer_ids = customers["customer_id"].tolist()
    product_records = products.to_dict("records")

    for i in range(1, count + 1):

        customer_id = random.choice(customer_ids)
        product = random.choice(product_records)

        quantity = random.randint(1, 5)

        order = {
            "order_id": f"ORD-{i:06d}",
            "customer_id": customer_id,
            "product_id": product["product_id"],
            "quantity": quantity,
            "order_date": date.today() - timedelta(
                days=random.randint(0, 365)
            ),
            "total_amount": round(product["price"] * quantity, 2)
        }

        orders.append(order)

    return pd.DataFrame(orders)

def validate_orders(customers, products, orders):

    merged_orders = orders.merge(
        products[["product_id", "price"]],
        on="product_id",
        how="left"
    )

    expected_amount = (
        merged_orders["price"] * merged_orders["quantity"]
    ).round(2)

    validation_results = {
        "total_orders": len(orders),

        "unique_order_ids": orders["order_id"].nunique(),

        "missing_values": orders.isnull().sum().sum(),

        "invalid_customer_references": (
            ~orders["customer_id"].isin(customers["customer_id"])
        ).sum(),

        "invalid_product_references": (
            ~orders["product_id"].isin(products["product_id"])
        ).sum(),

        "invalid_quantities": (
            ~orders["quantity"].between(1, 5)
        ).sum(),

        "invalid_transaction_amounts": (
            orders["total_amount"] <= 0
        ).sum(),

        "incorrect_transaction_calculations": (
            merged_orders["total_amount"].round(2) != expected_amount
        ).sum(),

        "invalid_order_dates": (
            ~orders["order_date"].between(
                date.today() - timedelta(days=365),
                date.today()
            )
        ).sum()
    }

    return validation_results

def save_datasets(customers, products, orders):

    output_dir = Path(__file__).resolve().parents[1] / "data" / "raw"

    output_dir.mkdir(parents=True, exist_ok=True)

    customers.to_csv(
        output_dir / "customers.csv",
        index=False
    )

    products.to_csv(
        output_dir / "products.csv",
        index=False
    )

    orders.to_csv(
        output_dir / "orders.csv",
        index=False
    )

    return output_dir