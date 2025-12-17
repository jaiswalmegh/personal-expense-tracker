import flet as ft
import json
import os
import datetime
import matplotlib.pyplot as plt
import tempfile

DATA_FILE = "transactions.json"


# ------------------ Data Management ------------------ #
class Transaction:
    def __init__(self, amount, category, t_type, date=None):
        self.amount = amount
        self.category = category
        self.t_type = t_type  # income or expense
        self.date = date if date else datetime.date.today().isoformat()

    def to_dict(self):
        return {
            "amount": self.amount,
            "category": self.category,
            "t_type": self.t_type,
            "date": self.date,
        }


class Storage:
    def __init__(self, file_path):
        self.file_path = file_path
        if not os.path.exists(file_path):
            with open(file_path, "w") as f:
                json.dump({"transactions": [], "budget": 0}, f)

    def load(self):
        with open(self.file_path, "r") as f:
            return json.load(f)

    def save(self, data):
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=4)


# ------------------ Flet App ------------------ #
def main(page: ft.Page):
    page.title = "💰 Personal Finance Tracker"
    page.window_width = 1000
    page.window_height = 700
    page.theme_mode = ft.ThemeMode.DARK  # Default dark mode
    page.horizontal_alignment = "center"
    page.scroll = "auto"
    page.bgcolor = "#121212"

    storage = Storage(DATA_FILE)
    data = storage.load()
    transactions = data["transactions"]
    budget = data.get("budget", 0)

    # ------------------ Dashboard Data ------------------ #
    def calculate_totals():
        income = sum(t["amount"] for t in transactions if t["t_type"] == "Income")
        expense = sum(t["amount"] for t in transactions if t["t_type"] == "Expense")
        balance = income - expense
        return income, expense, balance

    income, expense, balance = calculate_totals()

    # ------------------ UI Elements ------------------ #
    budget_input = ft.TextField(label="Set Monthly Budget", value=str(budget) if budget > 0 else "", width=200)

    budget_progress = ft.ProgressBar(width=250, color="orange")

    # Summary Cards
    income_card = ft.Container(
        content=ft.Column([
            ft.Text("Income", size=20, weight="bold"),
            ft.Text(f"₹{income}", size=28, weight="bold", color="green"),
        ], horizontal_alignment="center"),
        padding=20,
        border_radius=15,
        bgcolor="#1e3d34",
        width=250,
        height=100,
    )

    expense_card = ft.Container(
        content=ft.Column([
            ft.Text("Expense", size=20, weight="bold"),
            ft.Text(f"₹{expense}", size=28, weight="bold", color="red"),
        ], horizontal_alignment="center"),
        padding=20,
        border_radius=15,
        bgcolor="#3d1e1e",
        width=250,
        height=100,
    )

    balance_card = ft.Container(
        content=ft.Column([
            ft.Text("Balance", size=20, weight="bold"),
            ft.Text(f"₹{balance}", size=28, weight="bold", color="yellow"),
        ], horizontal_alignment="center"),
        padding=20,
        border_radius=15,
        bgcolor="#33301e",
        width=250,
        height=100,
    )

    # Transaction Table
    table = ft.DataTable(
        bgcolor="#1c1c1c",
        border=ft.border.all(1, "white24"),
        columns=[
            ft.DataColumn(ft.Text("Date")),
            ft.DataColumn(ft.Text("Type")),
            ft.DataColumn(ft.Text("Category")),
            ft.DataColumn(ft.Text("Amount")),
        ],
        rows=[]
    )

    def load_table():
        table.rows.clear()
        for t in transactions:
            table.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(t["date"])),
                        ft.DataCell(ft.Text(t["t_type"])),
                        ft.DataCell(ft.Text(t["category"])),
                        ft.DataCell(ft.Text(f"₹{t['amount']}")),
                    ]
                )
            )
        page.update()

    load_table()

    # ------------------ Add Transaction ------------------ #
    amount_input = ft.TextField(label="Amount (₹)", width=150)
    category_input = ft.TextField(label="Category", width=150)
    type_dropdown = ft.Dropdown(
        label="Type",
        options=[ft.dropdown.Option("Income"), ft.dropdown.Option("Expense")],
        width=150
    )

    def add_transaction(e):
        try:
            amount = float(amount_input.value)
            category = category_input.value
            t_type = type_dropdown.value

            if not category or not t_type:
                page.snack_bar = ft.SnackBar(ft.Text("Please enter all fields"), bgcolor="red")
                page.snack_bar.open = True
                page.update()
                return

            t = Transaction(amount, category, t_type)
            transactions.append(t.to_dict())
            storage.save({"transactions": transactions, "budget": budget})
            refresh_dashboard()
            amount_input.value = ""
            category_input.value = ""
            type_dropdown.value = None
            load_table()
        except ValueError:
            page.snack_bar = ft.SnackBar(ft.Text("Invalid amount"), bgcolor="red")
            page.snack_bar.open = True
            page.update()

    # ------------------ Budget Update ------------------ #
    def update_budget(e):
        nonlocal budget
        try:
            budget = float(budget_input.value)
            storage.save({"transactions": transactions, "budget": budget})
            refresh_dashboard()
        except ValueError:
            page.snack_bar = ft.SnackBar(ft.Text("Invalid budget"), bgcolor="red")
            page.snack_bar.open = True
            page.update()

    # ------------------ Charts ------------------ #
    chart_image = ft.Image(width=450, height=350)

    def update_charts():
        expense_data = {}
        for t in transactions:
            if t["t_type"] == "Expense":
                expense_data[t["category"]] = expense_data.get(t["category"], 0) + t["amount"]

        if not expense_data:
            chart_image.src = None
            page.update()
            return

        temp_file = tempfile.mktemp(suffix=".png")
        plt.figure(figsize=(5, 4), facecolor="#222222")
        plt.pie(expense_data.values(), labels=expense_data.keys(), autopct='%1.1f%%')
        plt.title("Expense Distribution", color="white")
        plt.savefig(temp_file, transparent=True)
        plt.close()

        chart_image.src = temp_file
        page.update()

    # ------------------ Refresh Dashboard ------------------ #
    def refresh_dashboard():
        nonlocal income, expense, balance
        income, expense, balance = calculate_totals()
        income_card.content.controls[1].value = f"₹{income}"
        expense_card.content.controls[1].value = f"₹{expense}"
        balance_card.content.controls[1].value = f"₹{balance}"
        budget_progress.value = (expense / budget) if budget > 0 else 0
        update_charts()
        page.update()

    # ------------------ Theme Toggle ------------------ #
    def toggle_theme(e):
        page.theme_mode = (
            ft.ThemeMode.DARK if page.theme_mode == ft.ThemeMode.LIGHT else ft.ThemeMode.LIGHT
        )
        page.update()

    # ------------------ Layout ------------------ #
    sidebar = ft.Container(
        bgcolor="#202020",
        width=220,
        content=ft.Column([
            ft.Text("Finance Tracker", size=22, weight="bold"),
            ft.ElevatedButton("Toggle Theme", on_click=toggle_theme),
            ft.Text("Budget Settings", size=16, weight="bold"),
            budget_input,
            ft.ElevatedButton("Update Budget", on_click=update_budget),
            ft.Divider(),
            ft.Text("Add Transaction", size=16, weight="bold"),
            amount_input,
            category_input,
            type_dropdown,
            ft.ElevatedButton("Add Transaction", on_click=add_transaction)
        ], horizontal_alignment="center", spacing=10, alignment="start"),
        padding=20,
        border_radius=10,
    )

    dashboard = ft.Column([
        ft.Row([income_card, expense_card, balance_card], alignment="center", spacing=20),
        ft.Text("Budget Usage", size=18, weight="bold"),
        budget_progress,
        ft.Divider(),
        ft.Text("📊 Expense Chart", size=20, weight="bold"),
        chart_image,
        ft.Divider(),
        ft.Text("📜 Transaction History", size=20, weight="bold"),
        table
    ], horizontal_alignment="center", spacing=20)

    page.add(ft.Row([sidebar, dashboard], spacing=30, alignment="start"))
    refresh_dashboard()


ft.app(target=main)
