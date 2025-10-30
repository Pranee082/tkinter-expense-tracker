import tkinter as tk
from tkinter import messagebox
import csv
import os
import matplotlib.pyplot as plt

FILE_NAME = "expenses.csv"

def save_expense():
    global entry_date, entry_category, entry_amount
    date = entry_date.get().strip()
    category = entry_category.get().strip()
    amount = entry_amount.get().strip()

    if not date or not category or not amount:
        messagebox.showwarning("Input Error","All Fields are Required!")
        return
    if not amount.replace('.','',1).isdigit():
        messagebox.showwarning("Input Error","Amount must be a number!")
        return
    
    with open(FILE_NAME,'a',newline='') as f:
        writer=csv.writer(f)
        writer.writerow([date, category, amount])

    messagebox.showinfo("Success","Expense added successfully!")
    clear_fields()

def clear_fields():
    global entry_date, entry_category, entry_amount
    entry_date.delete(0,tk.END)
    entry_category.delete(0,tk.END)
    entry_amount.delete(0,tk.END)

def show_expenses():
    global listbox_expenses
    if not os.path.exists(FILE_NAME):
        messagebox.showinfo("NO Data", "No expenses recorded yet.")
        return
    
    listbox_expenses.delete(0,tk.END)
    with open(FILE_NAME,'r') as f:
        reader = csv.reader(f)
        for row in reader:
            listbox_expenses.insert(tk.END, f"Date: {row[0]} | Category: {row[1]} | Amount: {row[2]}")
    
def show_pie_chart():
    if not os.path.exists(FILE_NAME):
        messagebox.showinfo("No Data", "No expenses to display.")
        return
    
    categories={}
    with open(FILE_NAME,'r') as f:
        reader = csv.reader(f)
        for row in reader:
            category = row[1]
            amount = float(row[2])
            categories[category] = categories.get(category,0)+amount

    if not categories:
        messagebox.showinfo("No data", "No expenses found.")
        return
    
    plt.figure(figsize = (5,5))
    plt.pie(categories.values(), labels = categories.keys(),autopct = '%1.1f%%')
    plt.title("Expenses by Category")
    plt.show()

#----GUI----
root=tk.Tk()
root.title("TKINTER EXPENSE TRACKER")
root.geometry("500x500")
root.config(bg = "white")

tk.Label(root, text = "DATE(DD-MM-YYYY):",bg = "white").pack(pady = 5)
entry_date = tk.Entry(root, width = 40)
entry_date.pack()

tk.Label(root, text = "CATEGORY:",bg = "white").pack(pady = 5)
entry_category = tk.Entry(root, width = 40)
entry_category.pack()

tk.Label(root, text = "AMOUNT:",bg = "white").pack(pady = 5)
entry_amount = tk.Entry(root, width = 40)
entry_amount.pack()

tk.Button(root, text = "Add Expense",command = save_expense,bg = "green",fg="white").pack(pady = 10)
tk.Button(root, text = "Show All Expenses",command = show_expenses,bg = "blue",fg = "white").pack(pady = 5)
tk.Button(root, text = "Display Pie Chart",command = show_pie_chart,bg = "pink",fg = "white").pack(pady = 5)

listbox_expenses = tk.Listbox(root, width = 70, height = 10)
listbox_expenses.pack(pady = 10)

root.mainloop()
 
