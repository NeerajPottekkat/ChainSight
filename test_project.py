from analyzer import InventoryAnalyzer, OrderAnalyzer

def test_total_value():
    inventory = [
        {"product_id": "P001", "name": "Laptop", "category": "Electronics",
         "stock": "5", "reorder_level": "10", "unit_price": "100.00"},
        {"product_id": "P002", "name": "Mouse", "category": "Electronics",
         "stock": "20", "reorder_level": "10", "unit_price": "50.00"}
    ]
    assert InventoryAnalyzer(inventory).total_value() == 1500.0

def test_low_stock():
    inventory = [
        {"product_id": "P001", "name": "Laptop", "category": "Electronics",
         "stock": "5", "reorder_level": "10", "unit_price": "100.00"},
        {"product_id": "P002", "name": "Mouse", "category": "Electronics",
         "stock": "20", "reorder_level": "10", "unit_price": "50.00"}
    ]
    low = InventoryAnalyzer(inventory).low_stock()
    assert len(low) == 1
    assert low[0]["name"] == "Laptop"

def test_on_time_rate():
    orders = [
        {"order_id": "O001", "product_id": "P001", "supplier_id": "S001",
         "status": "delivered", "expected_days": "10", "actual_days": "8"},
        {"order_id": "O002", "product_id": "P002", "supplier_id": "S002",
         "status": "delivered", "expected_days": "10", "actual_days": "15"}
    ]
    assert OrderAnalyzer(orders).on_time_rate() == 50.0