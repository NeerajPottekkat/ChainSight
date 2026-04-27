from datetime import datetime
from analyzer import DataLoader, InventoryAnalyzer, OrderAnalyzer, SupplierAnalyzer
import os

class Reporter:
    def __init__(self, loader: DataLoader):
        self.loader = loader
        self.output_folder = "reports"

    def _ensure_folder(self) -> None:
        """Creates reports folder if it doesn't exist."""
        if not os.path.exists(self.output_folder):
            os.makedirs(self.output_folder)

    def generate(self) -> str:
        """Generates full HTML report and saves it. Returns file path."""
        self._ensure_folder()
        html = self._build_html()
        path = os.path.join(self.output_folder, "report.html")
        full_path = os.path.abspath(path)

        with open(full_path, "w") as f:
            f.write(html)

        print(f"✓ Report saved to {full_path}")
        return full_path

    def _build_html(self) -> str:
        """Builds and returns the full HTML string."""
        inv = InventoryAnalyzer(self.loader.inventory)
        ord = OrderAnalyzer(self.loader.orders)
        sup = SupplierAnalyzer(self.loader.suppliers, self.loader.orders)

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

        return f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>ChainSight Report</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }}
                h1   {{ color: #1a1a2e; }}
                h2   {{ color: #4f8ef7; border-bottom: 2px solid #4f8ef7; padding-bottom: 6px; }}
                .card {{ background: white; padding: 20px; margin: 20px 0;
                        border-radius: 8px; box-shadow: 0 2px 6px rgba(0,0,0,0.1); }}
                .grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }}
                .stat {{ background: #1a1a2e; color: white; padding: 20px;
                        border-radius: 8px; text-align: center; }}
                .stat h3 {{ margin: 0; font-size: 28px; color: #4f8ef7; }}
                .stat p  {{ margin: 4px 0 0; font-size: 13px; color: #aac4ff; }}
                table {{ width: 100%; border-collapse: collapse; }}
                th    {{ background: #1a1a2e; color: white; padding: 10px; text-align: left; }}
                td    {{ padding: 8px 10px; border-bottom: 1px solid #eee; }}
                tr:hover {{ background: #f0f4ff; }}
                .badge-low    {{ background: #fff3cd; color: #856404;
                                padding: 2px 8px; border-radius: 12px; font-size: 12px; }}
                .badge-out    {{ background: #f8d7da; color: #842029;
                                padding: 2px 8px; border-radius: 12px; font-size: 12px; }}
                .badge-ok     {{ background: #d1e7dd; color: #0f5132;
                                padding: 2px 8px; border-radius: 12px; font-size: 12px; }}
                .badge-delayed{{ background: #f8d7da; color: #842029;
                                padding: 2px 8px; border-radius: 12px; font-size: 12px; }}
            </style>
        </head>
        <body>
            <h1>⛓️ ChainSight — Supply Chain Report</h1>
            <p style="color:#888">Generated on {timestamp}</p>

            <div class="card">
                <h2>📊 Summary Dashboard</h2>
                <div class="grid">
                    <div class="stat">
                        <h3>${inv.total_value():,.2f}</h3>
                        <p>Total Inventory Value</p>
                    </div>
                    <div class="stat">
                        <h3>{len(inv.low_stock())}</h3>
                        <p>Low Stock Items</p>
                    </div>
                    <div class="stat">
                        <h3>{ord.on_time_rate()}%</h3>
                        <p>On Time Delivery Rate</p>
                    </div>
                </div>
            </div>

            <div class="card">
                <h2>📦 Inventory</h2>
                {self._inventory_table(inv)}
            </div>

            <div class="card">
                <h2>🚚 Orders</h2>
                {self._orders_table(ord)}
            </div>

            <div class="card">
                <h2>🏭 Suppliers</h2>
                {self._suppliers_table(sup)}
            </div>

        </body>
        </html>
        """
    def _inventory_table(self, inv: InventoryAnalyzer) -> str:
        """Returns HTML table of all inventory items with stock status badge."""
        rows = ""

        for item in self.loader.inventory:
            stock = int(item["stock"])
            reorder = int(item["reorder_level"])

            if stock == 0:
                badge = '<span class="badge-out">Out of Stock</span>'
            elif stock < reorder:
                badge = '<span class="badge-low">Low Stock</span>'
            else:
                badge = '<span class="badge-ok">OK</span>'

            rows += f"""
            <tr>
                <td>{item['product_id']}</td>
                <td>{item['name']}</td>
                <td>{item['category']}</td>
                <td>{stock}</td>
                <td>{badge}</td>
            </tr>
            """

        return f"""
        <table>
            <tr>
                <th>ID</th><th>Name</th><th>Category</th><th>Stock</th><th>Status</th>
            </tr>
            {rows}
        </table>
        """

    def _orders_table(self, ord: OrderAnalyzer) -> str:
        """Returns HTML table of all orders with delivery status badge."""
        rows = ""

        for order in self.loader.orders:
            status = order["status"].lower()

            if status == "delayed":
                badge = '<span class="badge-delayed">Delayed</span>'
            else:
                badge = '<span class="badge-ok">Delivered</span>'

            rows += f"""
            <tr>
                <td>{order['order_id']}</td>
                <td>{order['product_id']}</td>
                <td>{order['supplier_id']}</td>
                <td>{order['expected_days']}</td>
                <td>{order['actual_days']}</td>
                <td>{badge}</td>
            </tr>
            """

        return f"""
        <table>
            <tr>
                <th>Order ID</th><th>Product ID</th><th>Supplier ID</th>
                <th>Expected Days</th><th>Actual Days</th><th>Status</th>
            </tr>
            {rows}
        </table>
        """

    def _suppliers_table(self, sup: SupplierAnalyzer) -> str:
        """Returns HTML table of all suppliers with reliability badge."""
        rows = ""

        for s in self.loader.suppliers:
            score = int(s["reliability_score"])

            if score < 80:
                badge = '<span class="badge-out">Unreliable</span>'
            else:
                badge = '<span class="badge-ok">Reliable</span>'

            rows += f"""
            <tr>
                <td>{s['supplier_id']}</td>
                <td>{s['name']}</td>
                <td>{s['country']}</td>
                <td>{score}%</td>
                <td>{badge}</td>
            </tr>
            """

        return f"""
        <table>
            <tr>
                <th>Supplier ID</th><th>Name</th><th>Country</th>
                <th>Reliability</th><th>Status</th>
            </tr>
            {rows}
        </table>
        """