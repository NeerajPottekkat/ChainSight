# alerts.py

import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
from analyzer import DataLoader, InventoryAnalyzer, OrderAnalyzer, SupplierAnalyzer

load_dotenv()  # reads your .env file


class AlertSystem:
    def __init__(self, loader: DataLoader):
        self.loader = loader
        self.email = os.getenv("EMAIL")
        self.password = os.getenv("APP_PASSWORD")
        self.recipient = os.getenv("ALERT_RECIPIENT")

    def _send_email(self, subject: str, body: str) -> None:
        """Sends an email using Gmail SMTP."""
        msg = MIMEMultipart()
        msg["From"] = self.email
        msg["To"] = self.recipient
        msg["Subject"] = subject

        msg.attach(MIMEText(body, "plain"))

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(self.email, self.password)
            server.send_message(msg)

    def send_alerts(self) -> None:
        """Checks supply chain issues and sends summary alert email if needed."""
        if not self.loader.inventory or not self.loader.orders or not self.loader.suppliers:
            print("No data loaded. Please load data first (Option 1).")
            return

        inv = InventoryAnalyzer(self.loader.inventory)
        ord = OrderAnalyzer(self.loader.orders)
        sup = SupplierAnalyzer(self.loader.suppliers, self.loader.orders)

        alerts = []

        # LOW STOCK
        low_stock = inv.low_stock()
        if low_stock:
            alerts.append(f"LOW STOCK ITEMS ({len(low_stock)}):")
            for item in low_stock:
                alerts.append(f"  - {item['name']}: {item['stock']} units")
            alerts.append("")

        # OUT OF STOCK
        out_stock = inv.out_of_stock()
        if out_stock:
            alerts.append(f"OUT OF STOCK ITEMS ({len(out_stock)}):")
            for item in out_stock:
                alerts.append(f"  - {item['name']}")
            alerts.append("")

        # DELAYED ORDERS
        delayed = ord.delayed_orders()
        if delayed:
            alerts.append(f"DELAYED ORDERS ({len(delayed)}):")
            for order in delayed:
                alerts.append(
                    f"  - {order['order_id']} | Product: {order['product_id']} | Days Taken: {order['actual_days']}"
                )
            alerts.append("")

        # UNRELIABLE SUPPLIERS
        unreliable = sup.unreliable_suppliers()
        if unreliable:
            alerts.append(f"UNRELIABLE SUPPLIERS ({len(unreliable)}):")
            for s in unreliable:
                alerts.append(
                    f"  - {s['name']} ({s['country']}) | Score: {s['reliability_score']}"
                )
            alerts.append("")

        # If nothing found
        if not alerts:
            print("✓ No critical alerts found.")
            return

        body = "\n".join(alerts)
        subject = "⚠️ ChainSight Alert Summary"

        try:
            self._send_email(subject, body)
            print("✓ Alert email sent!")
        except Exception as e:
            print(f"Error sending email: {e}")