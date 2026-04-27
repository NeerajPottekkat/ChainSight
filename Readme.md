# ChainSight — Supply Chain Data Analyzer

## Description

ChainSight is a supply chain data analyzer built using Python that helps businesses track and evaluate inventory, orders, and supplier performance in one place. As a Supply Chain Operations diploma student, I created this project to combine real-world supply chain knowledge with programming skills to generate meaningful insights like stock risks, delivery performance, supplier reliability, and automated alerts. The tool supports CSV/Excel files and can generate professional HTML dashboards and email notifications for critical supply chain issues.

## Features
- Inventory analysis — low stock detection, out of stock alerts, total value calculation
- Order analysis — on time rate, average delivery time, delayed order tracking
- Supplier analysis — reliability scoring, best/worst supplier ranking
- HTML report generation — professional dashboard opens in any browser
- Email alerts — automatic Gmail notifications for critical supply chain issues
- Supports both CSV and Excel (.xlsx) file formats

## How to Run

### 1. Clone the repository
git clone https://github.com/yourusername/chainsight.git
cd chainsight

### 2. Install dependencies
pip3 install -r requirements.txt

### 3. Set up environment variables
Create a .env file in the root folder:
EMAIL=youremail@gmail.com
APP_PASSWORD=your_gmail_app_password
ALERT_RECIPIENT=youremail@gmail.com

⚠️ Never share this file. It is already in .gitignore.

### 4. Run the app
python3 project.py

## Data Format
The app reads three CSV files from the data/ folder:

- inventory.csv — product_id, name, category, stock, reorder_level, unit_price
- orders.csv — order_id, product_id, supplier_id, order_date, delivery_date, expected_days, actual_days, quantity, status
- suppliers.csv — supplier_id, name, country, reliability_score, total_orders, contact_email

## Libraries Used
- csv — reading CSV files (built-in)
- smtplib — sending emails (built-in)
- datetime — date calculations (built-in)
- os — file handling (built-in)
- openpyxl — reading Excel files
- python-dotenv — loading environment variables

## Project Structure
chainsight/
├── project.py         # Main CLI interface
├── analyzer.py        # Data loading and analysis logic
├── reporter.py        # HTML report generation
├── alerts.py          # Email alert system
├── test_project.py    # Unit tests
├── requirements.txt   # Dependencies
├── .env               # Secret credentials (not on GitHub)
├── .gitignore         # Git ignore rules
└── data/
    ├── inventory.csv
    ├── orders.csv
    └── suppliers.csv

## Author
Neeraj Pottekkat
Built as the final project for Harvard's CS50P — Introduction to Programming with Python