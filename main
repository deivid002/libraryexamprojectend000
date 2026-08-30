import tkinter as tk
from tkinter import ttk, messagebox
import json


BOOKS_FILE = r"C:\Users\david\source\repos\TextFile2.txt"
USERS_FILE = r"C:\Users\david\source\repos\TextFile3.txt"


class Book:
    def __init__(self, book_id, title, author, year, category, availability=True):
        self.id = book_id
        self.title = title
        self.author = author
        self.year = year
        self.category = category
        self.availability = availability


class Member:
    def __init__(self, member_id, name, phone, email, borrowed_books=None):
        self.id = member_id
        self.name = name
        self.phone = phone
        self.email = email
        self.borrowed_books = borrowed_books if borrowed_books else []


class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    def load_books(self):
        try:
            with open(BOOKS_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)

            for book_id, book_data in data.items():
                self.books[book_id] = Book(
                    book_data["id"],
                    book_data["title"],
                    book_data["author"],
                    book_data["year"],
                    book_data["category"],
                    book_data.get("availability", True)
                )

        except FileNotFoundError:
            messagebox.showerror(
                "Error",
                "Books file was not found."
            )

        except json.JSONDecodeError:
            messagebox.showerror(
                "Error",
                "Books file contains invalid JSON."
            )

    def load_members(self):
        try:
            with open(USERS_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)

            for member_id, member_data in data.items():
                self.members[member_id] = Member(
                    member_data["id"],
                    member_data["name"],
                    member_data["phone"],
                    member_data["email"],
                    member_data.get("borrowed_books", [])
                )

        except FileNotFoundError:
            messagebox.showerror(
                "Error",
                "Users file was not found."
            )

        except json.JSONDecodeError:
            messagebox.showerror(
                "Error",
                "Users file contains invalid JSON."
            )

    def save_books(self):
        data = {}

        for book_id, book in self.books.items():
            data[book_id] = {
                "id": book.id,
                "title": book.title,
                "author": book.author,
                "year": book.year,
                "category": book.category,
                "availability": book.availability
            }

        with open(BOOKS_FILE, "w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

    def save_members(self):
        data = {}

        for member_id, member in self.members.items():
            data[member_id] = {
                "id": member.id,
                "name": member.name,
                "phone": member.phone,
                "email": member.email,
                "borrowed_books": member.borrowed_books
            }

        with open(USERS_FILE, "w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

    def add_book(self, book):
        if book.id in self.books:
            return False

        self.books[book.id] = book
        self.save_books()
        return True

    def delete_book(self, book_id):
        if book_id not in self.books:
            return False

        if not self.books[book_id].availability:
            return False

        del self.books[book_id]
        self.save_books()
        return True

    def edit_book(self, book_id, title, author, year, category):
        if book_id not in self.books:
            return False

        book = self.books[book_id]
        book.title = title
        book.author = author
        book.year = year
        book.category = category

        self.save_books()
        return True

    def add_member(self, member):
        if member.id in self.members:
            return False

        self.members[member.id] = member
        self.save_members()
        return True

    def delete_member(self, member_id):
        if member_id not in self.members:
            return False

        if len(self.members[member_id].borrowed_books) > 0:
            return False

        del self.members[member_id]
        self.save_members()
        return True

    def edit_member(self, member_id, name, phone, email):
        if member_id not in self.members:
            return False

        member = self.members[member_id]
        member.name = name
        member.phone = phone
        member.email = email

        self.save_members()
        return True

    def search_book(self, value, search_type):
        results = []

        value = value.lower()

        for book in self.books.values():

            if search_type == "ID":
                if value in book.id.lower():
                    results.append(book)

            elif search_type == "Title":
                if value in book.title.lower():
                    results.append(book)

            elif search_type == "Author":
                if value in book.author.lower():
                    results.append(book)

            elif search_type == "Category":
                if value in book.category.lower():
                    results.append(book)

        return results

    def borrow_book(self, member_id, book_id):

        if member_id not in self.members:
            return False, "Member not found."

        if book_id not in self.books:
            return False, "Book not found."

        book = self.books[book_id]
        member = self.members[member_id]

        if not book.availability:
            return False, "This book is already borrowed."

        book.availability = False
        member.borrowed_books.append(book_id)

        self.save_books()
        self.save_members()

        return True, "Book borrowed successfully."

    def return_book(self, member_id, book_id):

        if member_id not in self.members:
            return False, "Member not found."

        if book_id not in self.books:
            return False, "Book not found."

        member = self.members[member_id]
        book = self.books[book_id]

        if book_id not in member.borrowed_books:
            return False, "This book was not borrowed by this member."

        member.borrowed_books.remove(book_id)
        book.availability = True

        self.save_books()
        self.save_members()

        return True, "Book returned successfully."


library = Library()

library.load_books()
library.load_members()


window = tk.Tk()

window.title("Library Management System")
window.geometry("1000x650")

window.configure(
    bg="light cyan"
)


main_bg = "light cyan"
text_color = "dark blue"
button_bg = "light blue"
entry_bg = "white"


style = ttk.Style()

style.theme_use("clam")

style.configure(
    "TNotebook",
    background=main_bg,
    borderwidth=0
)

style.configure(
    "TNotebook.Tab",
    background="light blue",
    foreground=text_color,
    padding=[20, 10],
    font=("Arial", 10, "bold")
)

style.map(
    "TNotebook.Tab",
    background=[
        ("selected", "dark blue")
    ],
    foreground=[
        ("selected", "white")
    ]
)

style.configure(
    "Treeview",
    background="white",
    foreground=text_color,
    fieldbackground="white",
    rowheight=30,
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    background="light blue",
    foreground=text_color,
    font=("Arial", 10, "bold")
)

style.map(
    "Treeview",
    background=[
        ("selected", "light blue")
    ],
    foreground=[
        ("selected", "dark blue")
    ]
)

style.configure(
    "TCombobox",
    fieldbackground="white",
    background="white",
    foreground=text_color
)


title_label = tk.Label(
    window,
    text="Library Management System",
    bg=main_bg,
    fg=text_color,
    font=("Arial", 22, "bold")
)

title_label.pack(pady=15)


notebook = ttk.Notebook(window)

notebook.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)


books_tab = tk.Frame(
    notebook,
    bg=main_bg
)

members_tab = tk.Frame(
    notebook,
    bg=main_bg
)

borrow_tab = tk.Frame(
    notebook,
    bg=main_bg
)

search_tab = tk.Frame(
    notebook,
    bg=main_bg
)

statistics_tab = tk.Frame(
    notebook,
    bg=main_bg
)


notebook.add(
    books_tab,
    text="Books"
)

notebook.add(
    members_tab,
    text="Members"
)

notebook.add(
    borrow_tab,
    text="Borrow / Return"
)

notebook.add(
    search_tab,
    text="Search / Sort"
)

notebook.add(
    statistics_tab,
    text="Statistics"
)


book_form = tk.Frame(
    books_tab,
    bg=main_bg
)

book_form.pack(pady=10)


tk.Label(
    book_form,
    text="Book ID",
    bg=main_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=0, column=0, padx=5, pady=5)

book_id_entry = tk.Entry(
    book_form,
    bg=entry_bg,
    fg=text_color
)

book_id_entry.grid(row=0, column=1, padx=5)


tk.Label(
    book_form,
    text="Title",
    bg=main_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=1, column=0, padx=5, pady=5)

book_title_entry = tk.Entry(
    book_form,
    bg=entry_bg,
    fg=text_color
)

book_title_entry.grid(row=1, column=1, padx=5)


tk.Label(
    book_form,
    text="Author",
    bg=main_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=2, column=0, padx=5, pady=5)

book_author_entry = tk.Entry(
    book_form,
    bg=entry_bg,
    fg=text_color
)

book_author_entry.grid(row=2, column=1, padx=5)


tk.Label(
    book_form,
    text="Year",
    bg=main_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=3, column=0, padx=5, pady=5)

book_year_entry = tk.Entry(
    book_form,
    bg=entry_bg,
    fg=text_color
)

book_year_entry.grid(row=3, column=1, padx=5)


tk.Label(
    book_form,
    text="Category",
    bg=main_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=4, column=0, padx=5, pady=5)

book_category_entry = tk.Entry(
    book_form,
    bg=entry_bg,
    fg=text_color
)

book_category_entry.grid(row=4, column=1, padx=5)


book_tree = ttk.Treeview(
    books_tab,
    columns=(
        "ID",
        "Title",
        "Author",
        "Year",
        "Category",
        "Status"
    ),
    show="headings"
)

book_tree.heading("ID", text="Book ID")
book_tree.heading("Title", text="Title")
book_tree.heading("Author", text="Author")
book_tree.heading("Year", text="Year")
book_tree.heading("Category", text="Category")
book_tree.heading("Status", text="Status")

book_tree.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)


def clear_book_entries():
    book_id_entry.delete(0, tk.END)
    book_title_entry.delete(0, tk.END)
    book_author_entry.delete(0, tk.END)
    book_year_entry.delete(0, tk.END)
    book_category_entry.delete(0, tk.END)


def refresh_books():

    for item in book_tree.get_children():
        book_tree.delete(item)

    for book in library.books.values():

        status = "Available" if book.availability else "Borrowed"

        book_tree.insert(
            "",
            tk.END,
            values=(
                book.id,
                book.title,
                book.author,
                book.year,
                book.category,
                status
            )
        )


def add_book():

    book_id = book_id_entry.get().strip()
    title = book_title_entry.get().strip()
    author = book_author_entry.get().strip()
    year = book_year_entry.get().strip()
    category = book_category_entry.get().strip()

    if not book_id or not title or not author or not year or not category:

        messagebox.showwarning(
            "Warning",
            "Please fill in all fields."
        )

        return

    try:
        year = int(year)

    except ValueError:

        messagebox.showerror(
            "Error",
            "Year must be a number."
        )

        return

    book = Book(
        book_id,
        title,
        author,
        year,
        category
    )

    if not library.add_book(book):

        messagebox.showerror(
            "Error",
            "This Book ID already exists."
        )

        return

    messagebox.showinfo(
        "Success",
        "Book added successfully."
    )

    clear_book_entries()
    refresh_books()


def delete_book():

    selected = book_tree.selection()

    if not selected:

        messagebox.showwarning(
            "Warning",
            "Please select a book to delete."
        )

        return

    values = book_tree.item(
        selected[0],
        "values"
    )

    book_id = values[0]

    if not library.delete_book(book_id):

        messagebox.showerror(
            "Error",
            "Book could not be deleted. It may be borrowed."
        )

        return

    messagebox.showinfo(
        "Success",
        "Book deleted successfully."
    )

    refresh_books()


def select_book(event):

    selected = book_tree.selection()

    if not selected:
        return

    values = book_tree.item(
        selected[0],
        "values"
    )

    clear_book_entries()

    book_id_entry.insert(0, values[0])
    book_title_entry.insert(0, values[1])
    book_author_entry.insert(0, values[2])
    book_year_entry.insert(0, values[3])
    book_category_entry.insert(0, values[4])


def edit_book():

    book_id = book_id_entry.get().strip()
    title = book_title_entry.get().strip()
    author = book_author_entry.get().strip()
    year = book_year_entry.get().strip()
    category = book_category_entry.get().strip()

    if not book_id or not title or not author or not year or not category:

        messagebox.showwarning(
            "Warning",
            "Please fill in all fields."
        )

        return

    try:
        year = int(year)

    except ValueError:

        messagebox.showerror(
            "Error",
            "Year must be a number."
        )

        return

    if not library.edit_book(
        book_id,
        title,
        author,
        year,
        category
    ):

        messagebox.showerror(
            "Error",
            "Book not found."
        )

        return

    messagebox.showinfo(
        "Success",
        "Book information updated successfully."
    )

    refresh_books()


book_tree.bind(
    "<<TreeviewSelect>>",
    select_book
)


button_frame = tk.Frame(
    books_tab,
    bg=main_bg
)

button_frame.pack(pady=5)


tk.Button(
    button_frame,
    text="Add Book",
    width=15,
    command=add_book,
    bg=button_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=0, column=0, padx=5)


tk.Button(
    button_frame,
    text="Edit Book",
    width=15,
    command=edit_book,
    bg=button_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=0, column=1, padx=5)


tk.Button(
    button_frame,
    text="Delete Book",
    width=15,
    command=delete_book,
    bg=button_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=0, column=2, padx=5)


tk.Button(
    button_frame,
    text="Clear",
    width=15,
    command=clear_book_entries,
    bg=button_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=0, column=3, padx=5)


member_form = tk.Frame(
    members_tab,
    bg=main_bg
)

member_form.pack(pady=10)


tk.Label(
    member_form,
    text="Member ID",
    bg=main_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=0, column=0, padx=5, pady=5)

member_id_entry = tk.Entry(
    member_form,
    bg=entry_bg,
    fg=text_color
)

member_id_entry.grid(row=0, column=1)


tk.Label(
    member_form,
    text="Name",
    bg=main_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=1, column=0, padx=5, pady=5)

member_name_entry = tk.Entry(
    member_form,
    bg=entry_bg,
    fg=text_color
)

member_name_entry.grid(row=1, column=1)


tk.Label(
    member_form,
    text="Phone",
    bg=main_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=2, column=0, padx=5, pady=5)

member_phone_entry = tk.Entry(
    member_form,
    bg=entry_bg,
    fg=text_color
)

member_phone_entry.grid(row=2, column=1)


tk.Label(
    member_form,
    text="Email",
    bg=main_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=3, column=0, padx=5, pady=5)

member_email_entry = tk.Entry(
    member_form,
    bg=entry_bg,
    fg=text_color
)

member_email_entry.grid(row=3, column=1)


member_tree = ttk.Treeview(
    members_tab,
    columns=(
        "ID",
        "Name",
        "Phone",
        "Email",
        "Borrowed"
    ),
    show="headings"
)

member_tree.heading("ID", text="Member ID")
member_tree.heading("Name", text="Name")
member_tree.heading("Phone", text="Phone")
member_tree.heading("Email", text="Email")
member_tree.heading("Borrowed", text="Borrowed Books")

member_tree.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)


def clear_member_entries():

    member_id_entry.delete(0, tk.END)
    member_name_entry.delete(0, tk.END)
    member_phone_entry.delete(0, tk.END)
    member_email_entry.delete(0, tk.END)


def refresh_members():

    for item in member_tree.get_children():
        member_tree.delete(item)

    for member in library.members.values():

        borrowed = ", ".join(
            member.borrowed_books
        )

        member_tree.insert(
            "",
            tk.END,
            values=(
                member.id,
                member.name,
                member.phone,
                member.email,
                borrowed
            )
        )


def add_member():

    member_id = member_id_entry.get().strip()
    name = member_name_entry.get().strip()
    phone = member_phone_entry.get().strip()
    email = member_email_entry.get().strip()

    if not member_id or not name or not phone or not email:

        messagebox.showwarning(
            "Warning",
            "Please fill in all fields."
        )

        return

    member = Member(
        member_id,
        name,
        phone,
        email
    )

    if not library.add_member(member):

        messagebox.showerror(
            "Error",
            "This Member ID already exists."
        )

        return

    messagebox.showinfo(
        "Success",
        "Member added successfully."
    )

    clear_member_entries()
    refresh_members()


def delete_member():

    selected = member_tree.selection()

    if not selected:

        messagebox.showwarning(
            "Warning",
            "Please select a member to delete."
        )

        return

    values = member_tree.item(
        selected[0],
        "values"
    )

    member_id = values[0]

    if not library.delete_member(member_id):

        messagebox.showerror(
            "Error",
            "Member could not be deleted. The member may have borrowed a book."
        )

        return

    messagebox.showinfo(
        "Success",
        "Member deleted successfully."
    )

    refresh_members()


def select_member(event):

    selected = member_tree.selection()

    if not selected:
        return

    values = member_tree.item(
        selected[0],
        "values"
    )

    clear_member_entries()

    member_id_entry.insert(0, values[0])
    member_name_entry.insert(0, values[1])
    member_phone_entry.insert(0, values[2])
    member_email_entry.insert(0, values[3])


def edit_member():

    member_id = member_id_entry.get().strip()
    name = member_name_entry.get().strip()
    phone = member_phone_entry.get().strip()
    email = member_email_entry.get().strip()

    if not member_id or not name or not phone or not email:

        messagebox.showwarning(
            "Warning",
            "Please fill in all fields."
        )

        return

    if not library.edit_member(
        member_id,
        name,
        phone,
        email
    ):

        messagebox.showerror(
            "Error",
            "Member not found."
        )

        return

    messagebox.showinfo(
        "Success",
        "Member information updated successfully."
    )

    refresh_members()


member_tree.bind(
    "<<TreeviewSelect>>",
    select_member
)


member_buttons = tk.Frame(
    members_tab,
    bg=main_bg
)

member_buttons.pack(pady=5)


tk.Button(
    member_buttons,
    text="Add Member",
    width=15,
    command=add_member,
    bg=button_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=0, column=0, padx=5)


tk.Button(
    member_buttons,
    text="Edit Member",
    width=15,
    command=edit_member,
    bg=button_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=0, column=1, padx=5)


tk.Button(
    member_buttons,
    text="Delete Member",
    width=15,
    command=delete_member,
    bg=button_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=0, column=2, padx=5)


tk.Button(
    member_buttons,
    text="Clear",
    width=15,
    command=clear_member_entries,
    bg=button_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=0, column=3, padx=5)


borrow_frame = tk.Frame(
    borrow_tab,
    bg=main_bg
)

borrow_frame.pack(pady=40)


tk.Label(
    borrow_frame,
    text="Member ID:",
    bg=main_bg,
    fg=text_color,
    font=("Arial", 11, "bold")
).grid(row=0, column=0, padx=10, pady=10)


member_borrow_entry = tk.Entry(
    borrow_frame,
    bg=entry_bg,
    fg=text_color
)

member_borrow_entry.grid(row=0, column=1)


tk.Label(
    borrow_frame,
    text="Book ID:",
    bg=main_bg,
    fg=text_color,
    font=("Arial", 11, "bold")
).grid(row=1, column=0, padx=10, pady=10)


book_borrow_entry = tk.Entry(
    borrow_frame,
    bg=entry_bg,
    fg=text_color
)

book_borrow_entry.grid(row=1, column=1)


def borrow_book():

    member_id = member_borrow_entry.get().strip()
    book_id = book_borrow_entry.get().strip()

    success, message = library.borrow_book(
        member_id,
        book_id
    )

    if success:

        messagebox.showinfo(
            "Success",
            message
        )

    else:

        messagebox.showerror(
            "Error",
            message
        )

    refresh_books()
    refresh_members()


def return_book():

    member_id = member_borrow_entry.get().strip()
    book_id = book_borrow_entry.get().strip()

    success, message = library.return_book(
        member_id,
        book_id
    )

    if success:

        messagebox.showinfo(
            "Success",
            message
        )

    else:

        messagebox.showerror(
            "Error",
            message
        )

    refresh_books()
    refresh_members()


tk.Button(
    borrow_frame,
    text="Borrow Book",
    width=20,
    command=borrow_book,
    bg=button_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=2, column=0, pady=20)


tk.Button(
    borrow_frame,
    text="Return Book",
    width=20,
    command=return_book,
    bg=button_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=2, column=1, pady=20)


search_frame = tk.Frame(
    search_tab,
    bg=main_bg
)

search_frame.pack(pady=15)


tk.Label(
    search_frame,
    text="Search:",
    bg=main_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=0, column=0, padx=5)


search_entry = tk.Entry(
    search_frame,
    width=30,
    bg=entry_bg,
    fg=text_color
)

search_entry.grid(row=0, column=1, padx=5)


search_type = ttk.Combobox(
    search_frame,
    values=[
        "ID",
        "Title",
        "Author",
        "Category"
    ],
    state="readonly"
)

search_type.set("Title")

search_type.grid(
    row=0,
    column=2,
    padx=5
)


search_tree = ttk.Treeview(
    search_tab,
    columns=(
        "ID",
        "Title",
        "Author",
        "Year",
        "Category",
        "Status"
    ),
    show="headings"
)

for column in (
    "ID",
    "Title",
    "Author",
    "Year",
    "Category",
    "Status"
):

    search_tree.heading(
        column,
        text=column
    )

search_tree.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)


def search_books():

    for item in search_tree.get_children():
        search_tree.delete(item)

    value = search_entry.get().strip()
    search_option = search_type.get()

    results = library.search_book(
        value,
        search_option
    )

    for book in results:

        status = "Available" if book.availability else "Borrowed"

        search_tree.insert(
            "",
            tk.END,
            values=(
                book.id,
                book.title,
                book.author,
                book.year,
                book.category,
                status
            )
        )


tk.Button(
    search_frame,
    text="Search",
    command=search_books,
    bg=button_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(
    row=0,
    column=3,
    padx=5
)


sort_frame = tk.Frame(
    search_tab,
    bg=main_bg
)

sort_frame.pack(pady=10)


sort_type = ttk.Combobox(
    sort_frame,
    values=[
        "Title A-Z",
        "Author A-Z",
        "Year ascending",
        "Year descending",
        "Category A-Z"
    ],
    state="readonly"
)

sort_type.set("Title A-Z")

sort_type.pack(
    side="left",
    padx=5
)


def sort_books():

    for item in search_tree.get_children():
        search_tree.delete(item)

    books = list(
        library.books.values()
    )

    selected_sort = sort_type.get()

    if selected_sort == "Title A-Z":

        books.sort(
            key=lambda book: book.title.lower()
        )

    elif selected_sort == "Author A-Z":

        books.sort(
            key=lambda book: book.author.lower()
        )

    elif selected_sort == "Year ascending":

        books.sort(
            key=lambda book: book.year
        )

    elif selected_sort == "Year descending":

        books.sort(
            key=lambda book: book.year,
            reverse=True
        )

    elif selected_sort == "Category A-Z":

        books.sort(
            key=lambda book: book.category.lower()
        )

    for book in books:

        status = "Available" if book.availability else "Borrowed"

        search_tree.insert(
            "",
            tk.END,
            values=(
                book.id,
                book.title,
                book.author,
                book.year,
                book.category,
                status
            )
        )


tk.Button(
    sort_frame,
    text="Sort",
    command=sort_books,
    bg=button_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).pack(
    side="left",
    padx=5
)


statistics_label = tk.Label(
    statistics_tab,
    bg=main_bg,
    fg=text_color,
    font=("Arial", 16, "bold"),
    justify="left"
)

statistics_label.pack(
    pady=50
)


def update_statistics():

    total_books = len(
        library.books
    )

    available_books = 0

    for book in library.books.values():

        if book.availability:
            available_books += 1

    borrowed_books = (
        total_books - available_books
    )

    total_members = len(
        library.members
    )

    categories = {}

    for book in library.books.values():

        category = book.category

        if category not in categories:
            categories[category] = 0

        categories[category] += 1

    if categories:

        most_common_category = max(
            categories,
            key=categories.get
        )

    else:

        most_common_category = "None"

    statistics_label.config(
        text=
        f"Total Books: {total_books}\n\n"
        f"Available Books: {available_books}\n\n"
        f"Borrowed Books: {borrowed_books}\n\n"
        f"Total Members: {total_members}\n\n"
        f"Most Popular Category: {most_common_category}"
    )


tk.Button(
    statistics_tab,
    text="Refresh Statistics",
    command=update_statistics,
    width=20,
    bg=button_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).pack(
    pady=10
)


refresh_books()
refresh_members()
update_statistics()

window.mainloop()
