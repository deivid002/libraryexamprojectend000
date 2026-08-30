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
            messagebox.showerror("Error", "Books file was not found.")
        except json.JSONDecodeError:
            messagebox.showerror("Error", "Books file contains invalid JSON.")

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
            messagebox.showerror("Error", "Users file was not found.")
        except json.JSONDecodeError:
            messagebox.showerror("Error", "Users file contains invalid JSON.")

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
            json.dump(data, file, indent=4, ensure_ascii=False)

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
            json.dump(data, file, indent=4, ensure_ascii=False)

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

        if self.members[member_id].borrowed_books:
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
            if search_type == "ID" and value in book.id.lower():
                results.append(book)
            elif search_type == "Title" and value in book.title.lower():
                results.append(book)
            elif search_type == "Author" and value in book.author.lower():
                results.append(book)
            elif search_type == "Category" and value in book.category.lower():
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
window.geometry("1000x700")
window.minsize(900, 600)
window.configure(bg="light cyan")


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
    background=button_bg,
    foreground=text_color,
    padding=[18, 8],
    font=("Arial", 10, "bold")
)

style.map(
    "TNotebook.Tab",
    background=[("selected", "dark blue")],
    foreground=[("selected", "white")]
)

style.configure(
    "Treeview",
    background="white",
    foreground=text_color,
    fieldbackground="white",
    rowheight=28,
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    background=button_bg,
    foreground=text_color,
    font=("Arial", 10, "bold")
)

style.map(
    "Treeview",
    background=[("selected", button_bg)],
    foreground=[("selected", text_color)]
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
    font=("Arial", 20, "bold")
)

title_label.pack(pady=8)


notebook = ttk.Notebook(window)
notebook.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=5
)


books_tab = tk.Frame(notebook, bg=main_bg)
members_tab = tk.Frame(notebook, bg=main_bg)
borrow_tab = tk.Frame(notebook, bg=main_bg)
search_tab = tk.Frame(notebook, bg=main_bg)
statistics_tab = tk.Frame(notebook, bg=main_bg)


notebook.add(books_tab, text="Books")
notebook.add(members_tab, text="Members")
notebook.add(borrow_tab, text="Borrow / Return")
notebook.add(search_tab, text="Search / Sort")
notebook.add(statistics_tab, text="Statistics")


book_form = tk.Frame(books_tab, bg=main_bg)
book_form.pack(pady=5)


book_fields = [
    ("Book ID", 0),
    ("Title", 1),
    ("Author", 2),
    ("Year", 3),
    ("Category", 4)
]

book_entries = []

for text, row in book_fields:
    tk.Label(
        book_form,
        text=text,
        bg=main_bg,
        fg=text_color,
        font=("Arial", 10, "bold")
    ).grid(row=row, column=0, padx=5, pady=3)

    entry = tk.Entry(
        book_form,
        bg=entry_bg,
        fg=text_color,
        width=30
    )

    entry.grid(row=row, column=1, padx=5, pady=3)
    book_entries.append(entry)


book_id_entry = book_entries[0]
book_title_entry = book_entries[1]
book_author_entry = book_entries[2]
book_year_entry = book_entries[3]
book_category_entry = book_entries[4]


book_tree = ttk.Treeview(
    books_tab,
    columns=("ID", "Title", "Author", "Year", "Category", "Status"),
    show="headings",
    height=8
)

for column in ("ID", "Title", "Author", "Year", "Category", "Status"):
    book_tree.heading(column, text=column)

book_tree.pack(
    fill="x",
    padx=10,
    pady=5
)


def clear_book_entries():
    for entry in book_entries:
        entry.delete(0, tk.END)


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

    if not all([book_id, title, author, year, category]):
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

    if not library.add_book(
        Book(book_id, title, author, year, category)
    ):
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

    book_id = book_tree.item(
        selected[0],
        "values"
    )[0]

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

    for entry, value in zip(book_entries, values[:5]):
        entry.insert(0, value)


def edit_book():
    book_id = book_id_entry.get().strip()
    title = book_title_entry.get().strip()
    author = book_author_entry.get().strip()
    year = book_year_entry.get().strip()
    category = book_category_entry.get().strip()

    if not all([book_id, title, author, year, category]):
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


book_buttons = tk.Frame(
    books_tab,
    bg=main_bg
)

book_buttons.pack(pady=5)


for text, command in [
    ("Add Book", add_book),
    ("Edit Book", edit_book),
    ("Delete Book", delete_book),
    ("Clear", clear_book_entries)
]:
    tk.Button(
        book_buttons,
        text=text,
        width=14,
        command=command,
        bg=button_bg,
        fg=text_color,
        font=("Arial", 10, "bold")
    ).pack(side="left", padx=4)


member_form = tk.Frame(
    members_tab,
    bg=main_bg
)

member_form.pack(pady=5)


member_fields = [
    ("Member ID", 0),
    ("Name", 1),
    ("Phone", 2),
    ("Email", 3)
]

member_entries = []

for text, row in member_fields:
    tk.Label(
        member_form,
        text=text,
        bg=main_bg,
        fg=text_color,
        font=("Arial", 10, "bold")
    ).grid(row=row, column=0, padx=5, pady=3)

    entry = tk.Entry(
        member_form,
        bg=entry_bg,
        fg=text_color,
        width=30
    )

    entry.grid(row=row, column=1, padx=5, pady=3)
    member_entries.append(entry)


member_id_entry = member_entries[0]
member_name_entry = member_entries[1]
member_phone_entry = member_entries[2]
member_email_entry = member_entries[3]


member_tree = ttk.Treeview(
    members_tab,
    columns=("ID", "Name", "Phone", "Email", "Borrowed"),
    show="headings",
    height=8
)

for column in ("ID", "Name", "Phone", "Email", "Borrowed"):
    member_tree.heading(column, text=column)

member_tree.pack(
    fill="x",
    padx=10,
    pady=5
)


def clear_member_entries():
    for entry in member_entries:
        entry.delete(0, tk.END)


def refresh_members():
    for item in member_tree.get_children():
        member_tree.delete(item)

    for member in library.members.values():
        borrowed = ", ".join(member.borrowed_books)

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

    if not all([member_id, name, phone, email]):
        messagebox.showwarning(
            "Warning",
            "Please fill in all fields."
        )
        return

    if not library.add_member(
        Member(member_id, name, phone, email)
    ):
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

    member_id = member_tree.item(
        selected[0],
        "values"
    )[0]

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

    for entry, value in zip(member_entries, values[:4]):
        entry.insert(0, value)


def edit_member():
    member_id = member_id_entry.get().strip()
    name = member_name_entry.get().strip()
    phone = member_phone_entry.get().strip()
    email = member_email_entry.get().strip()

    if not all([member_id, name, phone, email]):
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


for text, command in [
    ("Add Member", add_member),
    ("Edit Member", edit_member),
    ("Delete Member", delete_member),
    ("Clear", clear_member_entries)
]:
    tk.Button(
        member_buttons,
        text=text,
        width=14,
        command=command,
        bg=button_bg,
        fg=text_color,
        font=("Arial", 10, "bold")
    ).pack(side="left", padx=4)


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
    fg=text_color,
    width=25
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
    fg=text_color,
    width=25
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
        messagebox.showinfo("Success", message)
    else:
        messagebox.showerror("Error", message)

    refresh_books()
    refresh_members()
    update_statistics()


def return_book():
    member_id = member_borrow_entry.get().strip()
    book_id = book_borrow_entry.get().strip()

    success, message = library.return_book(
        member_id,
        book_id
    )

    if success:
        messagebox.showinfo("Success", message)
    else:
        messagebox.showerror("Error", message)

    refresh_books()
    refresh_members()
    update_statistics()


tk.Button(
    borrow_frame,
    text="Borrow Book",
    width=18,
    command=borrow_book,
    bg=button_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=2, column=0, pady=20)


tk.Button(
    borrow_frame,
    text="Return Book",
    width=18,
    command=return_book,
    bg=button_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=2, column=1, pady=20)


search_frame = tk.Frame(
    search_tab,
    bg=main_bg
)

search_frame.pack(pady=10)


tk.Label(
    search_frame,
    text="Search:",
    bg=main_bg,
    fg=text_color,
    font=("Arial", 10, "bold")
).grid(row=0, column=0, padx=5)


search_entry = tk.Entry(
    search_frame,
    width=25,
    bg=entry_bg,
    fg=text_color
)

search_entry.grid(row=0, column=1, padx=5)


search_type = ttk.Combobox(
    search_frame,
    values=["ID", "Title", "Author", "Category"],
    state="readonly",
    width=12
)

search_type.set("Title")
search_type.grid(row=0, column=2, padx=5)


search_tree = ttk.Treeview(
    search_tab,
    columns=("ID", "Title", "Author", "Year", "Category", "Status"),
    show="headings",
    height=10
)

for column in ("ID", "Title", "Author", "Year", "Category", "Status"):
    search_tree.heading(column, text=column)

search_tree.pack(
    fill="x",
    padx=10,
    pady=5
)


def search_books():
    for item in search_tree.get_children():
        search_tree.delete(item)

    value = search_entry.get().strip()
    search_option = search_type.get()

    for book in library.search_book(
        value,
        search_option
    ):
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
).grid(row=0, column=3, padx=5)


sort_frame = tk.Frame(
    search_tab,
    bg=main_bg
)

sort_frame.pack(pady=5)


sort_type = ttk.Combobox(
    sort_frame,
    values=[
        "Title A-Z",
        "Author A-Z",
        "Year ascending",
        "Year descending",
        "Category A-Z"
    ],
    state="readonly",
    width=18
)

sort_type.set("Title A-Z")
sort_type.pack(side="left", padx=5)


def sort_books():
    for item in search_tree.get_children():
        search_tree.delete(item)

    books = list(library.books.values())
    selected_sort = sort_type.get()

    if selected_sort == "Title A-Z":
        books.sort(key=lambda book: book.title.lower())

    elif selected_sort == "Author A-Z":
        books.sort(key=lambda book: book.author.lower())

    elif selected_sort == "Year ascending":
        books.sort(key=lambda book: book.year)

    elif selected_sort == "Year descending":
        books.sort(
            key=lambda book: book.year,
            reverse=True
        )

    elif selected_sort == "Category A-Z":
        books.sort(key=lambda book: book.category.lower())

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
).pack(side="left", padx=5)


statistics_label = tk.Label(
    statistics_tab,
    bg=main_bg,
    fg=text_color,
    font=("Arial", 15, "bold"),
    justify="left"
)

statistics_label.pack(pady=40)


def update_statistics():
    total_books = len(library.books)

    available_books = sum(
        1 for book in library.books.values()
        if book.availability
    )

    borrowed_books = total_books - available_books
    total_members = len(library.members)

    categories = {}

    for book in library.books.values():
        categories[book.category] = (
            categories.get(book.category, 0) + 1
        )

    most_common_category = (
        max(categories, key=categories.get)
        if categories
        else "None"
    )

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
).pack(pady=5)


def exit_program():
    window.destroy()


exit_button = tk.Button(
    window,
    text="Exit",
    command=exit_program,
    width=15,
    bg="dark blue",
    fg="white",
    font=("Arial", 10, "bold")
)

exit_button.pack(pady=6)


refresh_books()
refresh_members()
update_statistics()

window.mainloop()
