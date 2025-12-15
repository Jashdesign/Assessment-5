import tkinter as tk
from tkinter import messagebox
from logic import add_book, add_member, borrow_book, return_book

window = tk.Tk()
window.title("LibraDesk - Library System")
window.geometry("450x450")

# ---------- TITLE ----------
tk.Label(window, text="LibraDesk", font=("Arial", 16)).grid(row=0, column=0, columnspan=2, pady=10)

# ---------- ADD BOOK ----------
tk.Label(window, text="Add Book").grid(row=1, column=0, columnspan=2, pady=5)

tk.Label(window, text="Title").grid(row=2, column=0, sticky="e", padx=5)
title_entry = tk.Entry(window)
title_entry.grid(row=2, column=1)

tk.Label(window, text="Author").grid(row=3, column=0, sticky="e", padx=5)
author_entry = tk.Entry(window)
author_entry.grid(row=3, column=1)

tk.Label(window, text="Copies").grid(row=4, column=0, sticky="e", padx=5)
copies_entry = tk.Entry(window)
copies_entry.grid(row=4, column=1)

def add_book_gui():
    add_book(title_entry.get(), author_entry.get(), int(copies_entry.get()))
    messagebox.showinfo("Success", "Book added")

tk.Button(window, text="Add Book", command=add_book_gui).grid(row=5, column=0, columnspan=2, pady=5)

# ---------- ADD MEMBER ----------
tk.Label(window, text="Add Member").grid(row=6, column=0, columnspan=2, pady=5)

tk.Label(window, text="Name").grid(row=7, column=0, sticky="e", padx=5)
member_name = tk.Entry(window)
member_name.grid(row=7, column=1)

tk.Label(window, text="Phone").grid(row=8, column=0, sticky="e", padx=5)
member_phone = tk.Entry(window)
member_phone.grid(row=8, column=1)

def add_member_gui():
    add_member(member_name.get(), member_phone.get())
    messagebox.showinfo("Success", "Member added")

tk.Button(window, text="Add Member", command=add_member_gui).grid(row=9, column=0, columnspan=2, pady=5)

# ---------- BORROW BOOK ----------
tk.Label(window, text="Borrow Book").grid(row=10, column=0, columnspan=2, pady=5)

tk.Label(window, text="Book ID").grid(row=11, column=0, sticky="e", padx=5)
borrow_book_id = tk.Entry(window)
borrow_book_id.grid(row=11, column=1)

tk.Label(window, text="Member ID").grid(row=12, column=0, sticky="e", padx=5)
borrow_member_id = tk.Entry(window)
borrow_member_id.grid(row=12, column=1)

def borrow_book_gui():
    borrow_book(int(borrow_book_id.get()), int(borrow_member_id.get()))

tk.Button(window, text="Borrow", command=borrow_book_gui).grid(row=13, column=0, columnspan=2, pady=5)

# ---------- RETURN BOOK ----------
tk.Label(window, text="Return Book").grid(row=14, column=0, columnspan=2, pady=5)

tk.Label(window, text="Loan ID").grid(row=15, column=0, sticky="e", padx=5)
return_loan_id = tk.Entry(window)
return_loan_id.grid(row=15, column=1)

def return_book_gui():
    return_book(int(return_loan_id.get()))

tk.Button(window, text="Return", command=return_book_gui).grid(row=16, column=0, columnspan=2, pady=10)

window.mainloop()