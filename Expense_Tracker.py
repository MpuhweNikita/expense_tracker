import tkinter as tk
from tkinter import messagebox

class ExpenseTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Expense Tracker")

        self.name = ""
        self.expenses = []
        self.budget = 0

        tk.Label(root, text="Enter your name:").pack()
        self.name_entry = tk.Entry(root)
        self.name_entry.pack()

        tk.Button(root, text="Start", command=self.start_tracker).pack(pady=5)

        tk.Label(root, text="Enter budget:").pack()
        self.budget_entry = tk.Entry(root)
        self.budget_entry.pack()

        tk.Button(root, text="Set Budget", command=self.set_budget).pack(pady=5)

        tk.Label(root, text="Item name:").pack()
        self.item_entry = tk.Entry(root)
        self.item_entry.pack()

        tk.Label(root, text="Item amount:").pack()
        self.amount_entry = tk.Entry(root)
        self.amount_entry.pack()

        tk.Button(root, text="Add Expense", command=self.add_expense).pack(pady=5)

        tk.Button(root, text="View Expenses", command=self.show_expenses).pack(pady=5)
        tk.Button(root, text="Show Total & Remaining", command=self.show_total_and_remaining_budget).pack(pady=5)

        self.expenses_list = tk.Listbox(root, width=40)
        self.expenses_list.pack(pady=5)

    def start_tracker(self):
        self.name = self.name_entry.get()
        if self.name.strip() == "":
            messagebox.showerror("Error", "Please enter your name")
        else:
            messagebox.showinfo("Welcome", f"Hello {self.name}, welcome to the Expense Tracker")

    def set_budget(self):
        try:
            self.budget = int(self.budget_entry.get())
            messagebox.showinfo("Budget Set", f"Your total budget is ${self.budget}")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number for budget")

    def add_expense(self):
        item = self.item_entry.get()
        try:
            amount = int(self.amount_entry.get())
            if amount > self.budget:
                messagebox.showwarning("Budget Alert", "Your expense exceeds your budget!")
            else:
                self.expenses.append({"item": item, "amount": amount})
                self.budget -= amount
                self.expenses_list.insert(tk.END, f"{item}: ${amount}")
                self.item_entry.delete(0, tk.END)
                self.amount_entry.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number for amount")

    def show_expenses(self):
        if not self.expenses:
            messagebox.showinfo("Expenses", "No expenses recorded yet.")
        else:
            expenses_str = "\n".join([f"{e['item']}: ${e['amount']}" for e in self.expenses])
            messagebox.showinfo("All Expenses", expenses_str)

    def show_total_and_remaining_budget(self):
        total = sum(expense['amount'] for expense in self.expenses)
        messagebox.showinfo("Budget Summary", f"Total Expenses: ${total}\nRemaining Budget: ${self.budget}")

root = tk.Tk()
app = ExpenseTracker(root)
root.mainloop()
