import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
import json
import os

CONTACTS_FILE = "contacts.json"


def load_contacts():
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, "r") as f:
            return json.load(f)
    return {}


def save_contacts(contacts):
    with open(CONTACTS_FILE, "w") as f:
        json.dump(contacts, f, indent=4)


def refresh_listbox(filter_text=""):
    listbox.delete(*listbox.get_children())
    for name, info in contacts.items():
        if (filter_text.lower() in name.lower() or
            filter_text.lower() in info["phone"].lower() or
            filter_text.lower() in info["email"].lower()):
            listbox.insert("", "end", values=(name, info["phone"], info["email"]))


def add_contact():
    name = simpledialog.askstring("Input", "Enter Name:")
    if not name:
        return
    phone = simpledialog.askstring("Input", "Enter Phone:")
    email = simpledialog.askstring("Input", "Enter Email:")

    contacts[name] = {"phone": phone, "email": email}
    save_contacts(contacts)
    refresh_listbox(search_var.get())
    messagebox.showinfo("Success", "Contact added successfully!")


def view_contact():
    selected = listbox.selection()
    if not selected:
        messagebox.showwarning("Warning", "Select a contact first")
        return
    item = listbox.item(selected)
    name, phone, email = item["values"]
    messagebox.showinfo("Contact Info", f"Name: {name}\nPhone: {phone}\nEmail: {email}")


def edit_contact():
    selected = listbox.selection()
    if not selected:
        messagebox.showwarning("Warning", "Select a contact first")
        return
    item = listbox.item(selected)
    name, phone, email = item["values"]

    new_phone = simpledialog.askstring("Input", "Enter new Phone:", initialvalue=phone)
    new_email = simpledialog.askstring("Input", "Enter new Email:", initialvalue=email)

    contacts[name] = {"phone": new_phone, "email": new_email}
    save_contacts(contacts)
    refresh_listbox(search_var.get())
    messagebox.showinfo("Success", "Contact updated successfully!")


def delete_contact():
    selected = listbox.selection()
    if not selected:
        messagebox.showwarning("Warning", "Select a contact first")
        return
    item = listbox.item(selected)
    name = item["values"][0]

    confirm = messagebox.askyesno("Confirm", f"Delete contact {name}?")
    if confirm:
        del contacts[name]
        save_contacts(contacts)
        refresh_listbox(search_var.get())
        messagebox.showinfo("Deleted", "Contact deleted successfully!")


root = tk.Tk()
root.title("📒 Contact Management System")
root.geometry("650x450")
root.config(bg="#f4f6f7")


title_label = tk.Label(root, text="📒 Contact Management System", font=("Helvetica", 16, "bold"), bg="#2c3e50", fg="white", pady=10)
title_label.pack(fill="x")


search_frame = tk.Frame(root, bg="#f4f6f7")
search_frame.pack(pady=5)

tk.Label(search_frame, text="🔍 Search: ", font=("Helvetica", 12), bg="#f4f6f7").pack(side="left")

search_var = tk.StringVar()
search_entry = tk.Entry(search_frame, textvariable=search_var, font=("Helvetica", 12), width=40)
search_entry.pack(side="left", padx=5)

def on_search(*args):
    refresh_listbox(search_var.get())

search_var.trace("w", on_search)


columns = ("Name", "Phone", "Email")
listbox = ttk.Treeview(root, columns=columns, show="headings", height=12)
listbox.heading("Name", text="Name")
listbox.heading("Phone", text="Phone")
listbox.heading("Email", text="Email")
listbox.column("Name", width=150)
listbox.column("Phone", width=150)
listbox.column("Email", width=200)
listbox.pack(pady=10, padx=20, fill="both", expand=True)


btn_frame = tk.Frame(root, bg="#f4f6f7")
btn_frame.pack(pady=10)

style = ttk.Style()
style.configure("TButton", font=("Helvetica", 11, "bold"), padding=6)

ttk.Button(btn_frame, text="➕ Add", command=add_contact).grid(row=0, column=0, padx=8)
ttk.Button(btn_frame, text="👁 View", command=view_contact).grid(row=0, column=1, padx=8)
ttk.Button(btn_frame, text="✏️ Edit", command=edit_contact).grid(row=0, column=2, padx=8)
ttk.Button(btn_frame, text="🗑 Delete", command=delete_contact).grid(row=0, column=3, padx=8)


contacts = load_contacts()
refresh_listbox()

root.mainloop()
