import csv
import os
import openpyxl
from datetime import datetime

class DataLoader:
    def __init__(self, data_folder: str = "data"):
        self.data_folder = data_folder
        self.inventory = []
        self.orders  =[]
        self.suppliers = []

    def _get_path(self, filename):
        return os.path.join(self.data_folder, filename)

    def _load_csv(self, filename: str) -> list:
        # used to load cvs files just one.

        path = self._get_path(filename)

        if not os.path.exists(path):
            raise FileNotFoundError(f"File not found :{path}")
        with open(path, "r") as f:
            reader = csv.DictReader(f)
            return [row for row in reader]
        
    def _load_excel(self, filename: str) -> list:
        # will use to load excel files.

        path = self._get_path(filename)

        if not os.path.exists(path):
            raise FileNotFoundError(f"File not found : {path}")
        
        wb = openpyxl.load_workbook(path)
        ws = wb.active

        rows = list(ws.iter_rows(values_only = True))
        headers = rows[0]

        return [dict(zip(headers, row)) for row in rows[1:]]
    
    def load(self, filename: str) -> list:
        # will use excel or csv meathods curresponding to the file extention

        if filename.endswith(".csv"):
            return self._load_csv(filename)
        elif filename.endswith(".xlsx"):
            return self._load_excel(filename)
        else:
            raise ValueError("Unsupported file type. Use .csv or .xlsx") 
        
    def load_all(self) -> None:
        # tries loading all three data files at once
        try:
            self.inventory = self.load("inventory.csv")
            self.orders = self.load("orders.csv")
            self.suppliers = self.load("suppliers.csv")
            print("all data loaded successfully")
        
        except FileNotFoundError as e:
            print(f"File not found {e}")

class InventoryAnalyzer:
    def __init__(self, inventory: list):
        self.inventory = inventory

    def low_stock(self) ->list:

        low_stock_items = []

        for i in self.inventory:
            if int(i["stock"]) < int(i["reorder_level"]):
                low_stock_items.append(i) 

        return low_stock_items
    
    def out_of_stock(self) -> list:

        out_of_stock_items = []

        for i in self.inventory:
            if int(i["stock"]) == 0:
                out_of_stock_items.append(i)
        
        return out_of_stock_items

    def total_value(self) -> float:
        total = sum(int(i["stock"]) * float(i["unit_price"]) for i in self.inventory)
        return round(total, 2)
    
    def category_breakdown(self) -> dict:
        c_totals = {}

        for i in self.inventory:
            category = i["category"]
            stock = int(i["stock"])

            if category in c_totals:
                c_totals[category] += stock
            else:
                c_totals[category] = stock

        return c_totals
    
class OrderAnalyzer:
    def __init__(self, orders: list):
        self.orders = orders

    def delayed_orders(self) -> list:
        delayed_orders_list = []

        for o in self.orders:
            if o["status"] == "delayed":
                delayed_orders_list.append(o)
        return delayed_orders_list
    
    def on_time_rate(self) -> float:

        total_delivered_items = 0
        total_delivered_items_on_time = 0

        for o in self.orders:
            if o["status"] == "delivered":
                total_delivered_items += 1
                if int(o["actual_days"]) <= int(o["expected_days"]):
                    total_delivered_items_on_time += 1
        
        percent = float(total_delivered_items_on_time / total_delivered_items * 100)
        
        return round(percent, 1)
    
    def average_delivery_days(self) -> float:

        actual_delivery_dates = []

        for o in self.orders:
            actual_delivery_dates.append(int(o["actual_days"]))
        
        average = sum(actual_delivery_dates) / len(actual_delivery_dates)

        return round(average, 1)
    
    def status_breakdown(self) -> dict:
        status_dict = {}

        for o in self.orders:
            status = o["status"]

            if status in status_dict:
                status_dict[status] += 1
            else:
                status_dict[status] = 1

        return status_dict

class SupplierAnalyzer:
    def __init__(self, suppliers: list, orders: list):
        self.suppliers = suppliers
        self.orders = orders

    def unreliable_suppliers(self) -> list:
        unreliable_list = []

        for s in self.suppliers:
            if int(s["reliability_score"]) < 80:
                unreliable_list.append(s)
            
        return unreliable_list

    def best_supplier(self) -> dict:
        return max(self.suppliers, key=lambda s: int(s["reliability_score"]))

    def worst_supplier(self) -> dict:
        return min(self.suppliers, key=lambda s: int(s["reliability_score"]))
    
    def orders_per_supplier(self) -> dict:
        supplier_orders = {}

        for o in self.orders:
            supplier_id = o["supplier_id"]

            if supplier_id in supplier_orders:
                supplier_orders[supplier_id] += 1
            else:
                supplier_orders[supplier_id] = 1

        result = {}

        for s in self.suppliers:
            s_id = s["supplier_id"]
            s_name = s["name"]

            if s_id in supplier_orders:
                result[s_name] = supplier_orders[s_id]
            else:
                result[s_name] = 0

        return result
    
        
