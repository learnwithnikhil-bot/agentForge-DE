from generators.data_generator import (
    generate_customers,
    generate_products,
    generate_orders,
    validate_orders
)


def test_customer_count():
    customers = generate_customers(100)
    assert len(customers) == 100


def test_unique_customer_ids():
    customers = generate_customers(100)
    assert customers["customer_id"].is_unique


def test_product_count():
    products = generate_products(50)
    assert len(products) == 50


def test_product_prices():
    products = generate_products(50)
    assert products["price"].between(10, 1000).all()


def test_order_count():
    customers = generate_customers(100)
    products = generate_products(50)
    orders = generate_orders(1000, customers, products)

    assert len(orders) == 1000


def test_customer_references():
    customers = generate_customers(100)
    products = generate_products(50)
    orders = generate_orders(1000, customers, products)

    assert orders["customer_id"].isin(
        customers["customer_id"]
    ).all()


def test_product_references():
    customers = generate_customers(100)
    products = generate_products(50)
    orders = generate_orders(1000, customers, products)

    assert orders["product_id"].isin(
        products["product_id"]
    ).all()


def test_transaction_calculation():
    customers = generate_customers(100)
    products = generate_products(50)
    orders = generate_orders(1000, customers, products)

    results = validate_orders(customers, products, orders)

    assert results["incorrect_transaction_calculations"] == 0

def test_invalid_customer_reference():
    customers = generate_customers(100)
    products = generate_products(50)
    orders = generate_orders(1000, customers, products)

    orders.loc[0, "customer_id"] = "CUST-INVALID"

    results = validate_orders(customers, products, orders)

    assert results["invalid_customer_references"] == 1


def test_invalid_product_reference():
    customers = generate_customers(100)
    products = generate_products(50)
    orders = generate_orders(1000, customers, products)

    orders.loc[0, "product_id"] = "PROD-INVALID"

    results = validate_orders(customers, products, orders)

    assert results["invalid_product_references"] == 1


def test_incorrect_transaction_amount():
    customers = generate_customers(100)
    products = generate_products(50)
    orders = generate_orders(1000, customers, products)

    orders.loc[0, "total_amount"] += 500

    results = validate_orders(customers, products, orders)

    assert results["incorrect_transaction_calculations"] == 1

def test_maximum_volume():
    customers = generate_customers(10000)
    products = generate_products(2000)
    orders = generate_orders(100000, customers, products)

    assert len(customers) == 10000
    assert len(products) == 2000
    assert len(orders) == 100000

    results = validate_orders(customers, products, orders)

    assert results["unique_order_ids"] == 100000

    assert all(
        value == 0
        for key, value in results.items()
        if key not in ["total_orders", "unique_order_ids"]
    )


def test_csv_persistence(tmp_path):
    import pandas as pd

    customers = generate_customers(100)
    products = generate_products(50)
    orders = generate_orders(1000, customers, products)

    for name, dataset in [
        ("customers", customers),
        ("products", products),
        ("orders", orders)
    ]:
        file_path = tmp_path / f"{name}.csv"

        dataset.to_csv(file_path, index=False)

        loaded_data = pd.read_csv(file_path)

        assert file_path.exists()
        assert len(loaded_data) == len(dataset)
        assert list(loaded_data.columns) == list(dataset.columns)