# 📚 University Library Management System

A Database Management System (DBMS) project built for a university environment. It includes a complete **SQLite database** with tables, sample data, and queries — plus a **browser-based frontend UI** to manage books, members, transactions, and fines.

---

## 📁 Project Files

| File | Description |
|---|---|
| `setup.py` | Python script that creates the SQLite database with all tables and sample data |
| `library.db` | The SQLite database file (auto-generated when you run `setup.py`) |
| `library_frontend.html` | The visual frontend UI — open in any browser |
| `university_library_management.sql` | Original MySQL version of the SQL script (for reference) |

---

## ⚙️ Requirements

Before you begin, make sure you have the following installed:

- [Python 3](https://www.python.org/downloads/) — to create the database
- [VS Code](https://code.visualstudio.com/) — recommended code editor
- A modern web browser (Chrome, Firefox, Edge)

> 💡 **Don't have Python?** Download it from python.org. During installation on Windows, make sure to tick **"Add Python to PATH"** before clicking Install.

---

## 🚀 Getting Started — Step by Step

### Step 1 — Download or Clone the Project

**Option A — Download ZIP:**
1. Click the green **"Code"** button on this GitHub page
2. Click **"Download ZIP"**
3. Extract the ZIP to your Desktop or any folder you prefer

**Option B — Clone with Git** (if you have Git installed):
```bash
git clone https://github.com/OpjeTrinity/library_management.git
```
Replace `YOUR-USERNAME` and `YOUR-REPO-NAME` with the actual values.

---

### Step 2 — Open the Project in VS Code

1. Open **VS Code**
2. Click **File → Open Folder**
3. Select the project folder you just downloaded/cloned
4. You should see all the project files listed in the left sidebar

---

### Step 3 — Open the Terminal in VS Code

Press **Ctrl + `** (the backtick key — top-left of your keyboard, above Tab)

A terminal panel will open at the bottom of VS Code. All commands in the next steps are typed here.

---

### Step 4 — Create the Database

In the terminal, type the following command and press **Enter**:

```bash
python setup.py
```

You should see this message:

```
✅ library.db created successfully with all tables and sample data!
```

A file called **`library.db`** will now appear in your project folder. This is your database — it contains all 8 tables and pre-loaded sample data.

> ❗ **If you see an error like "python is not recognized"**, try:
> ```bash
> python3 setup.py
> ```
> If that also doesn't work, Python is not installed — download it from [python.org](https://www.python.org/downloads/) and make sure to tick **"Add to PATH"** during installation.

---

### Step 5 — View the Database (Optional but Recommended)

Install the **SQLite Viewer** extension in VS Code to visually browse the database:

1. Click the **Extensions icon** in the left sidebar (looks like 4 squares)
2. Search for: `SQLite Viewer`
3. Install the one by **Florian Klampfer**
4. Click on `library.db` in the file explorer — it will open with a visual table viewer
5. You can browse all 8 tables and their data directly inside VS Code

---

### Step 6 — Open the Frontend UI

**Method A — Using Live Server (Recommended):**
1. In the Extensions panel, search for `Live Server`
2. Install **Live Server** by **Ritwick Dey**
3. Click on `library_frontend.html` in the file explorer
4. Click the **"Go Live"** button at the bottom-right corner of VS Code
5. Your browser will open automatically with the full UI

**Method B — Using Python (if Live Server doesn't work):**

In the terminal, run:
```bash
python -m http.server 5500
```
Then open your browser and go to:
```
http://localhost:5500/library_frontend.html
```

**Method C — Direct open:**

Simply double-click `library_frontend.html` in your file explorer — it will open directly in your browser. Note: some features may not work with this method due to browser security restrictions.

---

## 🖥️ Frontend Features

The frontend is a fully working browser UI with 5 pages:

| Page | What You Can Do |
|---|---|
| **Dashboard** | View live stats — total books, members, issued books, overdue count |
| **Books** | Search, filter by category, add new books, delete books |
| **Members** | Search, filter by type (Student/Faculty), add new members |
| **Transactions** | Issue books to members, return books, view full history |
| **Fines** | Auto-calculated at ₹5/day for late returns, mark fines as paid |

> 💡 The frontend currently runs with its own built-in demo data in the browser. It does not connect live to `library.db` — they are separate components used for demonstration purposes.

---

## 🗄️ Database Structure

The SQLite database contains **8 tables**:

```
categories      — Book categories (Computer Science, Math, etc.)
authors         — Author details
books           — Book inventory with availability tracking
members         — Students and faculty registered in the library
staff           — Library staff records
issue_records   — Records of books issued to members
return_records  — Records of returned books
fines           — Fine records for overdue returns
```

### Sample Data Included

- 5 categories
- 8 authors
- 8 books
- 8 members (6 students + 2 faculty)
- 2 staff members
- 6 issue records
- 3 return records
- 1 fine record

---

## 🔍 Running SQL Queries

After setting up the database, you can run queries directly in VS Code:

1. Press **Ctrl + Shift + P**
2. Type `SQLite: Open Database` and select it
3. Choose `library.db`
4. A **SQLite Explorer** panel appears in the bottom-left
5. Right-click any table → **"Show Table"** to view data

**Example queries you can try:**

```sql
-- View all books
SELECT * FROM books;

-- View all currently issued books
SELECT b.title, m.first_name, m.last_name, ir.due_date
FROM issue_records ir
JOIN books b ON ir.book_id = b.book_id
JOIN members m ON ir.member_id = m.member_id
WHERE ir.status = 'Issued';

-- View all unpaid fines
SELECT m.first_name, m.last_name, f.fine_amount
FROM fines f
JOIN members m ON f.member_id = m.member_id
WHERE f.paid_status = 'Unpaid';

-- Count books per category
SELECT c.category_name, COUNT(b.book_id) as total_books
FROM categories c
LEFT JOIN books b ON c.category_id = b.category_id
GROUP BY c.category_name;
```

---

## ❓ Troubleshooting

**`python` not recognized in terminal:**
> Install Python from [python.org](https://www.python.org/downloads/). During installation tick **"Add Python to PATH"**. Then restart VS Code.

**`library.db` not appearing after running setup.py:**
> Make sure your terminal is pointed at the right folder. You should see the project folder name in the terminal prompt. If not, run:
> ```bash
> cd path/to/your/LibraryProject
> ```

**"Go Live" button not showing in VS Code:**
> Make sure the Live Server extension is installed. If it still doesn't appear, use the Python method (Step 6 Method B).

**Browser shows blank page:**
> Make sure you're opening the file through Live Server or the Python server — not by double-clicking the file directly.

---

## 👨‍💻 Tech Stack

| Layer | Technology |
|---|---|
| Database | SQLite 3 |
| DB Setup Script | Python 3 |
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| Editor | VS Code |

---

## 📌 Notes

- This project is built for a **college DBMS assignment**
- The frontend and database are independent — the UI uses built-in demo data for display
- The SQL script (`university_library_management.sql`) is the original MySQL version included for reference

---

## 🤝 Contributing

Feel free to fork this repo, make improvements, and open a pull request. Suggestions are welcome!

---

*Made with ❤️ for a University DBMS Project*
