
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
from datetime import datetime


# ---------------- CATEGORY CLASS ----------------

class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def add_expense(self, date, amount, description):
        self.ledger.append({
            'date': date,
            'amount': amount,
            'description': description
        })

    def get_total(self):
        return sum(item['amount'] for item in self.ledger)


# ---------------- MAIN APPLICATION ----------------

class ExpenseTracker:

    def __init__(self, root):

        self.root = root
        self.root.title("Expense Tracker")
        self.root.geometry("1100x720")
        self.root.configure(bg="#f4f4f4")

        self.categories = {
            "Food": Category("Food"),
            "Clothing": Category("Clothing"),
            "Auto": Category("Auto")
        }

        self.create_widgets()

    # ---------------- GUI DESIGN ----------------

    def create_widgets(self):

        title = tk.Label(
            self.root,
            text="Expense Tracker",
            font=("Arial", 26, "bold"),
            bg="#f4f4f4",
            fg="#222222"
        )
        title.pack(pady=20)

        # Input frame

        input_frame = tk.Frame(
            self.root,
            bg="#f4f4f4"
        )
        input_frame.pack(pady=15)

        # Date

        tk.Label(
            input_frame,
            text="Date (YYYY-MM-DD):",
            font=("Arial", 12),
            bg="#f4f4f4"
        ).grid(row=0, column=0, padx=10, pady=10)

        self.date_entry = tk.Entry(
            input_frame,
            width=20,
            font=("Arial", 12)
        )
        self.date_entry.grid(row=0, column=1, padx=10)

        self.date_entry.insert(
            0, datetime.today().strftime("%Y-%m-%d")
        )

        # Category

        tk.Label(
            input_frame,
            text="Category:",
            font=("Arial", 12),
            bg="#f4f4f4"
        ).grid(row=0, column=2, padx=10)

        self.category_box = ttk.Combobox(
            input_frame,
            values=list(self.categories.keys()),
            width=18,
            state="readonly",
            font=("Arial", 12)
        )
        self.category_box.grid(row=0, column=3, padx=10)
        self.category_box.set("Food")

        # Amount

        tk.Label(
            input_frame,
            text="Amount:",
            font=("Arial", 12),
            bg="#f4f4f4"
        ).grid(row=1, column=0, padx=10, pady=10)

        self.amount_entry = tk.Entry(
            input_frame,
            width=20,
            font=("Arial", 12)
        )
        self.amount_entry.grid(row=1, column=1, padx=10)

        # Description

        tk.Label(
            input_frame,
            text="Description:",
            font=("Arial", 12),
            bg="#f4f4f4"
        ).grid(row=1, column=2, padx=10)

        self.description_entry = tk.Entry(
            input_frame,
            width=20,
            font=("Arial", 12)
        )
        self.description_entry.grid(row=1, column=3, padx=10)

        # Add Expense Button

        add_button = tk.Button(
            self.root,
            text="Add Expense",
            command=self.add_expense,
            bg="#28a745",
            fg="white",
            font=("Arial", 12, "bold"),
            width=15
        )
        add_button.pack(pady=10)

        # ---------------- EXPENSE TABLE ----------------

        table_frame = tk.Frame(self.root)
        table_frame.pack(
            fill=tk.BOTH,
            expand=True,
            padx=20,
            pady=15
        )

        columns = (
            "Date",
            "Category",
            "Amount",
            "Description"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        self.table.heading("Date", text="Date")
        self.table.heading("Category", text="Category")
        self.table.heading("Amount", text="Amount")
        self.table.heading("Description", text="Description")

        self.table.column("Date", width=150, anchor="center")
        self.table.column("Category", width=180, anchor="center")
        self.table.column("Amount", width=150, anchor="center")
        self.table.column("Description", width=350, anchor="center")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(
            yscrollcommand=scrollbar.set
        )

        self.table.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True
        )

        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Total Expense

        self.total_label = tk.Label(
            self.root,
            text="Total Expenses: ₹0.00",
            font=("Arial", 15, "bold"),
            bg="#f4f4f4",
            fg="#222222"
        )
        self.total_label.pack(pady=5)

        # ---------------- BOTTOM BUTTONS ----------------

        button_frame = tk.Frame(
            self.root,
            bg="#f4f4f4"
        )
        button_frame.pack(
            fill=tk.X,
            padx=20,
            pady=15
        )

        tk.Button(
            button_frame,
            text="Save to CSV",
            command=self.save_csv,
            bg="#0875dc",
            fg="white",
            font=("Arial", 11, "bold")
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            button_frame,
            text="Load from CSV",
            command=self.load_csv,
            bg="#f05a28",
            fg="white",
            font=("Arial", 11, "bold")
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            button_frame,
            text="Exit",
            command=self.root.destroy,
            bg="#e53935",
            fg="white",
            font=("Arial", 11, "bold")
        ).pack(side=tk.RIGHT, padx=5)

    # ---------------- ADD EXPENSE ----------------

    def add_expense(self):

        date = self.date_entry.get().strip()
        category = self.category_box.get()
        amount = self.amount_entry.get().strip()
        description = self.description_entry.get().strip()

        # Validate date

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(
                "Invalid Date",
                "Enter date in YYYY-MM-DD format."
            )
            return

        # Validate amount

        try:
            amount = float(amount)

            if amount <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Amount",
                "Enter a valid positive amount."
            )
            return

        if not description:
            messagebox.showerror(
                "Missing Description",
                "Please enter a description."
            )
            return

        # Store expense

        self.categories[category].add_expense(
            date, amount, description
        )

        # Insert into table

        self.table.insert(
            "",
            tk.END,
            values=(
                date,
                category,
                f"₹{amount:.2f}",
                description
            )
        )

        self.update_total()

        # Clear input fields

        self.amount_entry.delete(0, tk.END)
        self.description_entry.delete(0, tk.END)

        messagebox.showinfo(
            "Success",
            "Expense added successfully!"
        )

    # ---------------- UPDATE TOTAL ----------------

    def update_total(self):

        total = sum(
            category.get_total()
            for category in self.categories.values()
        )

        self.total_label.config(
            text=f"Total Expenses: ₹{total:.2f}"
        )

    # ---------------- SAVE CSV ----------------

    def save_csv(self):

        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")]
        )

        if not filename:
            return

        try:
            with open(
                filename,
                "w",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.writer(file)

                writer.writerow([
                    "Date",
                    "Category",
                    "Amount",
                    "Description"
                ])

                for category in self.categories.values():

                    for item in category.ledger:

                        writer.writerow([
                            item["date"],
                            category.name,
                            item["amount"],
                            item["description"]
                        ])

            messagebox.showinfo(
                "Success",
                "Expenses saved successfully!"
            )

        except OSError as error:
            messagebox.showerror("Save Error", str(error))

    # ---------------- LOAD CSV ----------------

    def load_csv(self):

        filename = filedialog.askopenfilename(
            filetypes=[("CSV Files", "*.csv")]
        )

        if not filename:
            return

        try:
            new_categories = {
                name: Category(name)
                for name in self.categories
            }

            with open(
                filename,
                "r",
                newline="",
                encoding="utf-8"
            ) as file:

                reader = csv.DictReader(file)

                required = {
                    "Date", "Category", "Amount", "Description"
                }

                if not required.issubset(reader.fieldnames or []):
                    raise ValueError("Invalid CSV file format.")

                for row in reader:

                    date = row["Date"]
                    datetime.strptime(date, "%Y-%m-%d")

                    category = row["Category"]
                    amount = float(row["Amount"])

                    if category not in new_categories:
                        raise ValueError(
                            f"Unknown category: {category}"
                        )

                    if amount <= 0:
                        raise ValueError("Invalid expense amount.")

                    new_categories[category].add_expense(
                        date,
                        amount,
                        row["Description"]
                    )

            # Replace existing records after successful loading

            self.categories = new_categories

            for item in self.table.get_children():
                self.table.delete(item)

            for category in self.categories.values():

                for item in category.ledger:

                    self.table.insert(
                        "",
                        tk.END,
                        values=(
                            item["date"],
                            category.name,
                            f"₹{item['amount']:.2f}",
                            item["description"]
                        )
                    )

            self.update_total()

            messagebox.showinfo(
                "Success",
                "Expenses loaded successfully!"
            )

        except (OSError, ValueError, TypeError) as error:
            messagebox.showerror(
                "Load Error",
                str(error)
            )


# ---------------- RUN APPLICATION ----------------

root = tk.Tk()

app = ExpenseTracker(root)

root.mainloop()
