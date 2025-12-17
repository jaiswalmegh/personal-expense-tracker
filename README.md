# 💰 Personal Finance Tracker

A sleek, desktop-ready financial management application built with **Python**, **Flet**, and **Matplotlib**. This tool allows users to track income and expenses, visualize spending habits with dynamic charts, and manage a monthly budget through a modern dark-themed interface.

## 🚀 Features

* **Dashboard Summary**: Real-time tracking of Total Income, Total Expenses, and Current Balance.
* **Visual Analytics**: Interactive pie charts generated with Matplotlib to visualize expense distribution by category.
* **Budget Management**: Set a monthly budget and track your spending progress via a visual progress bar.
* **Transaction Logging**: Easily add transactions with categories and types (Income/Expense).
* **Persistent Storage**: All data is automatically saved to a local `transactions.json` file.
* **Adaptive UI**: Toggle between Light and Dark modes to suit your preference.

---

## 🛠️ Installation & Setup

### 1. Prerequisites
Ensure you have Python 3.7+ installed on your system.

### 2. Install Dependencies
Run the following command to install the required libraries:
```bash
pip install flet matplotlib

3. Run the Application
Navigate to the directory containing the script and run:
python main.py

📂 Project Structure
main.py: The core application logic including the Flet UI and event handlers.

transactions.json: Local database file (created automatically on first run) to store your financial history.

🖥️ How to Use
Set Budget: Use the sidebar to enter your monthly budget limit. This updates the "Budget Usage" progress bar on the dashboard.

Add Transactions:

Enter the Amount.

Specify a Category (e.g., Food, Salary, Rent).

Select the Type (Income or Expense).

Click Add Transaction.

Analyze: The pie chart will automatically update to show which categories are consuming most of your budget.

History: View your chronological transaction history in the scrollable table at the bottom.

🛠️ Technologies Used
Technology	                Purpose
Flet	                      Flutter-based UI framework for Python.
Matplotlib	                Data visualization and chart generation.
JSON	                      Lightweight data storage and persistence.
Tempfile	                  Temporary image handling for dynamic chart rendering

📝 License
This project is open-source and available under the MIT License. Feel free to fork and improve it!
