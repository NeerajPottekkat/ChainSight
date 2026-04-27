from analyzer import DataLoader, InventoryAnalyzer, OrderAnalyzer, SupplierAnalyzer
from reporter import Reporter
from alerts import AlertSystem

def show_inventory_analysis(loader):
    # Check if data is loaded
    if not loader.inventory:
        print("No data loaded. Please load data first (Option 1).")
        return

    analyzer = InventoryAnalyzer(loader.inventory)

    total_value = analyzer.total_value()
    low_stock_items = analyzer.low_stock()
    out_of_stock_items = analyzer.out_of_stock()
    category_breakdown = analyzer.category_breakdown()

    print("\n" + "═" * 35)
    print("     INVENTORY ANALYSIS")
    print("═" * 35)

    print(f"\n📦 Total Inventory Value: ${total_value}")

    print(f"\n📉 Low Stock Items ({len(low_stock_items)}):")
    if low_stock_items:
        for item in low_stock_items:
            print(f"  - {item['name']} ({item['stock']} units)")
    else:
        print("  None")

    print(f"\n🚫 Out of Stock Items ({len(out_of_stock_items)}):")
    if out_of_stock_items:
        for item in out_of_stock_items:
            print(f"  - {item['name']}")
    else:
        print("  None")

    print("\n📊 Category Breakdown:")
    if category_breakdown:
        for category, units in category_breakdown.items():
            print(f"  - {category}: {units} units")
    else:
        print("  No categories found.")

def show_order_analysis(loader):
    if not loader.orders:
        print("No data loaded. Please load data first (Option 1).")
        return

    analyzer = OrderAnalyzer(loader.orders)

    total_orders = len(loader.orders)
    on_time_rate = analyzer.on_time_rate()
    avg_delivery = analyzer.average_delivery_days()
    status_breakdown = analyzer.status_breakdown()
    delayed_orders = analyzer.delayed_orders()

    print("\n" + "═" * 35)
    print("        ORDER ANALYSIS")
    print("═" * 35)

    print(f"\n📦 Total Orders: {total_orders}")
    print(f"\n✅ On Time Rate: {on_time_rate}%")
    print(f"\n🚚 Average Delivery Time: {avg_delivery} days")

    print("\n📊 Status Breakdown:")
    for status, count in status_breakdown.items():
        print(f"  - {status.capitalize()}: {count}")

    print(f"\n⚠️  Delayed Orders ({len(delayed_orders)}):")
    if delayed_orders:
        for order in delayed_orders:
            print(f"  - {order['order_id']} | Product: {order['product_id']} | Days taken: {order['actual_days']}")
    else:
        print("  None")

def show_supplier_analysis(loader):
    # Check if data is loaded
    if not loader.suppliers or not loader.orders:
        print("No data loaded. Please load data first (Option 1).")
        return

    analyzer = SupplierAnalyzer(loader.suppliers, loader.orders)

    best = analyzer.best_supplier()
    worst = analyzer.worst_supplier()
    unreliable = analyzer.unreliable_suppliers()
    orders_per = analyzer.orders_per_supplier()

    print("\n" + "═" * 35)
    print("      SUPPLIER ANALYSIS")
    print("═" * 35)

    print(f"\n🏆 Best Supplier: {best['name']} ({best['reliability_score']}%)")
    print(f"👎 Worst Supplier: {worst['name']} ({worst['reliability_score']}%)")

    print("\n⚠️  Unreliable Suppliers (< 80%):")
    if unreliable:
        for s in unreliable:
            print(f"  - {s['name']} ({s['country']}) — Score: {s['reliability_score']}")
    else:
        print("  None")

    print("\n📦 Orders Per Supplier:")
    for name, count in orders_per.items():
        print(f"  - {name}: {count} orders")

    print("\n🌍 All Suppliers:")
    for s in loader.suppliers:
        print(f"  - {s['name']} | {s['country']} | Score: {s['reliability_score']}")


def show_menu():
    print("""
╔══════════════════════════════════╗
║         ChainSight v1.0          ║
║    Supply Chain Data Analyzer    ║
╚══════════════════════════════════╝

1. Load Data
2. Inventory Analysis
3. Order Analysis
4. Supplier Analysis
5. Generate HTML Report
6. Send Email Alerts
0. Exit
""")


def main():
    loader = DataLoader()

    while True:
        show_menu()

        try:
            choice = input("Enter your choice: ")

            if choice == "1":
                loader.load_all()

            elif choice == "2":
                show_inventory_analysis(loader)

            elif choice == "3":
                show_order_analysis(loader)

            elif choice == "4":
                show_supplier_analysis(loader)

            elif choice == "5":
                if not loader.inventory:
                    print("No data loaded. Please load data first (Option 1).")
                else:
                    reporter = Reporter(loader)
                    path = reporter.generate()
                    print(f"Open this file in your browser: {path}")

            elif choice == "6":
                if not loader.inventory:
                    print("No data loaded. Please load data first (Option 1).")
                else:
                    alert = AlertSystem(loader)
                    alert.send_alerts()

            elif choice == "0":
                print("Goodbye!")
                break

            else:
                print("Invalid choice.")

        except ValueError:
            print("Invalid input. Please enter a number.")


if __name__ == "__main__":
    main()