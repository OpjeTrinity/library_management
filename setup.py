import sqlite3

conn = sqlite3.connect("library.db")
cur = conn.cursor()

cur.executescript("""
-- Categories
CREATE TABLE IF NOT EXISTS categories (
    category_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    category_name TEXT NOT NULL,
    description   TEXT
);

-- Authors
CREATE TABLE IF NOT EXISTS authors (
    author_id  INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL,
    last_name  TEXT NOT NULL,
    nationality TEXT
);

-- Books
CREATE TABLE IF NOT EXISTS books (
    book_id          INTEGER PRIMARY KEY AUTOINCREMENT,
    title            TEXT NOT NULL,
    isbn             TEXT UNIQUE,
    author_id        INTEGER,
    category_id      INTEGER,
    publisher        TEXT,
    publish_year     INTEGER,
    total_copies     INTEGER DEFAULT 1,
    available_copies INTEGER DEFAULT 1,
    FOREIGN KEY (author_id)   REFERENCES authors(author_id),
    FOREIGN KEY (category_id) REFERENCES categories(category_id)
);

-- Members
CREATE TABLE IF NOT EXISTS members (
    member_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name  TEXT NOT NULL,
    last_name   TEXT NOT NULL,
    email       TEXT UNIQUE NOT NULL,
    phone       TEXT,
    member_type TEXT CHECK(member_type IN ('Student','Faculty')),
    department  TEXT,
    joined_date TEXT DEFAULT (DATE('now')),
    status      TEXT DEFAULT 'Active'
);

-- Staff
CREATE TABLE IF NOT EXISTS staff (
    staff_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL,
    last_name  TEXT NOT NULL,
    email      TEXT UNIQUE,
    phone      TEXT,
    role       TEXT DEFAULT 'Librarian'
);

-- Issue Records
CREATE TABLE IF NOT EXISTS issue_records (
    issue_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    book_id    INTEGER,
    member_id  INTEGER,
    staff_id   INTEGER,
    issue_date TEXT DEFAULT (DATE('now')),
    due_date   TEXT,
    status     TEXT DEFAULT 'Issued',
    FOREIGN KEY (book_id)   REFERENCES books(book_id),
    FOREIGN KEY (member_id) REFERENCES members(member_id),
    FOREIGN KEY (staff_id)  REFERENCES staff(staff_id)
);

-- Return Records
CREATE TABLE IF NOT EXISTS return_records (
    return_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    issue_id    INTEGER UNIQUE,
    return_date TEXT DEFAULT (DATE('now')),
    staff_id    INTEGER,
    FOREIGN KEY (issue_id) REFERENCES issue_records(issue_id)
);

-- Fines
CREATE TABLE IF NOT EXISTS fines (
    fine_id     INTEGER PRIMARY KEY AUTOINCREMENT,
    issue_id    INTEGER,
    member_id   INTEGER,
    fine_amount REAL,
    fine_date   TEXT DEFAULT (DATE('now')),
    paid_status TEXT DEFAULT 'Unpaid',
    FOREIGN KEY (issue_id)  REFERENCES issue_records(issue_id),
    FOREIGN KEY (member_id) REFERENCES members(member_id)
);

-- Sample Data
INSERT INTO categories (category_name) VALUES
('Computer Science'),('Mathematics'),('Physics'),('Literature'),('Engineering');

INSERT INTO authors (first_name, last_name) VALUES
('Abraham','Silberschatz'),('Thomas','Cormen'),('James','Stewart'),
('George','Orwell'),('Robert','Sedgewick'),('Raymond','Serway'),
('Dennis','Ritchie'),('Andrew','Tanenbaum');

INSERT INTO books (title, isbn, author_id, category_id, publisher, publish_year, total_copies, available_copies) VALUES
('Database System Concepts',            '978-0073523323', 1, 1, 'McGraw-Hill',    2019, 4, 3),
('Introduction to Algorithms',          '978-0262033848', 2, 1, 'MIT Press',      2022, 3, 2),
('Calculus: Early Transcendentals',     '978-1285741550', 3, 2, 'Cengage',        2015, 5, 5),
('Nineteen Eighty-Four',                '978-0451524935', 4, 4, 'Secker',         1949, 2, 2),
('Algorithms 4th Edition',              '978-0321573513', 5, 1, 'Addison-Wesley', 2011, 3, 3),
('Physics for Scientists and Engineers','978-1133947271', 6, 3, 'Cengage',        2013, 4, 4),
('The C Programming Language',          '978-0131103627', 7, 1, 'Prentice Hall',  1988, 3, 2),
('Computer Networks',                   '978-0132126953', 8, 1, 'Prentice Hall',  2010, 3, 3);

INSERT INTO members (first_name, last_name, email, phone, member_type, department) VALUES
('Arjun',   'Sharma',   'arjun@uni.edu',  '9876543210', 'Student', 'Computer Science'),
('Priya',   'Nair',     'priya@uni.edu',  '9876543211', 'Student', 'Mathematics'),
('Rahul',   'Verma',    'rahul@uni.edu',  '9876543212', 'Student', 'Physics'),
('Sneha',   'Pillai',   'sneha@uni.edu',  '9876543213', 'Student', 'Computer Science'),
('Dr. Ajay','Menon',    'ajay@uni.edu',   '9876543214', 'Faculty', 'Computer Science'),
('Dr. Lata','Krishnan', 'lata@uni.edu',   '9876543215', 'Faculty', 'Mathematics'),
('Kiran',   'Das',      'kiran@uni.edu',  '9876543216', 'Student', 'Engineering'),
('Meera',   'Thomas',   'meera@uni.edu',  '9876543217', 'Student', 'Literature');

INSERT INTO staff (first_name, last_name, email, role) VALUES
('Suresh','Kumar','suresh@library.edu','Head Librarian'),
('Anitha','Raj',  'anitha@library.edu','Assistant Librarian');

INSERT INTO issue_records (book_id, member_id, staff_id, issue_date, due_date, status) VALUES
(1, 1, 1, '2025-01-05', '2025-01-19', 'Returned'),
(2, 2, 2, '2025-01-10', '2025-01-24', 'Returned'),
(3, 4, 1, '2025-01-15', '2025-01-29', 'Issued'),
(5, 5, 1, '2025-01-20', '2025-02-03', 'Issued'),
(7, 3, 2, '2025-01-12', '2025-01-26', 'Returned'),
(8, 7, 1, '2025-02-01', '2025-02-15', 'Issued');

INSERT INTO return_records (issue_id, return_date, staff_id) VALUES
(1, '2025-01-18', 1),
(2, '2025-01-30', 2),
(5, '2025-01-25', 1);

INSERT INTO fines (issue_id, member_id, fine_amount, fine_date, paid_status) VALUES
(2, 2, 30.00, '2025-01-30', 'Paid');
""")

conn.commit()
conn.close()
print("✅ library.db created successfully with all tables and sample data!")
