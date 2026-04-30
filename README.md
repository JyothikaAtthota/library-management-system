# 📚 Library Management System

A **web-based Library Management System** built using Flask that helps manage books, categories, and library data efficiently through a modern dashboard interface.

---

# 🚀 Project Overview

This project is designed to automate library operations such as:

* Adding and managing books
* Organizing books into categories
* Viewing data through a dashboard with charts

It replaces manual record-keeping with a digital system, improving accuracy and efficiency.

---

# 🧩 Features

✔ Add new books
✔ Manage categories
✔ View all books in a structured table
✔ Dashboard with real-time statistics
✔ Graphical representation using charts
✔ Clean and professional UI design

---

# 🛠️ Technologies Used

### 🔹 Backend

* Python
* Flask (Web Framework)

### 🔹 Frontend

* HTML
* CSS
* Bootstrap 5
* Bootstrap Icons

### 🔹 Database

* SQLite

### 🔹 Visualization

* Chart.js

---

# 📁 Project Structure

```
library_project/
│
├── app.py                # Main Flask application
├── library.db            # SQLite database (auto-created)
│
├── templates/            # HTML Templates
│   ├── layout.html       # Base layout (sidebar + navbar)
│   ├── dashboard.html    # Dashboard with cards & chart
│   ├── books.html        # View all books
│   ├── add_book.html     # Add new book
│   └── categories.html   # Manage categories
│
└── static/ (optional)    # CSS / JS files (if added later)
```

---

# ⚙️ Installation & Setup

## 1️⃣ Clone Repository

```
git clone https://github.com/your-username/library-management-system.git
cd library-management-system
```

## 2️⃣ Install Dependencies

```
pip install flask
```

## 3️⃣ Run Application

```
python app.py
```

## 4️⃣ Open in Browser

```
http://127.0.0.1:5000/
```

---

# 🗄️ Database Details

### 📌 Tables Used:

### 1. Categories Table

| Column | Type    | Description   |
| ------ | ------- | ------------- |
| id     | INTEGER | Primary Key   |
| name   | TEXT    | Category name |

### 2. Books Table

| Column      | Type    | Description |
| ----------- | ------- | ----------- |
| id          | INTEGER | Primary Key |
| title       | TEXT    | Book title  |
| author      | TEXT    | Author name |
| category_id | INTEGER | Foreign key |
| created_at  | TEXT    | Date added  |

---

# 📊 Dashboard Functionality

* Displays total number of books
* Shows graphical representation (monthly data)
* Uses SQL aggregation (`GROUP BY`)
* Chart rendered using Chart.js

---

# 🧠 Key Concepts Used

* CRUD Operations (Create, Read, Update, Delete)
* Flask Routing
* Template Rendering (Jinja2)
* Database Integration with SQLite
* Frontend-Backend Integration
* Data Visualization

---

# ⚠️ Important Notes

* The database (`library.db`) is auto-created when the app runs
* If schema changes, delete old database and restart
* Categories must be added before adding books

---

# 🔮 Future Enhancements

* 🔐 User Login System
* 👨‍🎓 Student Management
* 📕 Issue/Return Book System
* 📧 Email Notifications
* 📊 Advanced Analytics Dashboard

---

# 👨‍💻 Author

Developed by: Atthota Jyothika

---

# ⭐ Conclusion

This project demonstrates how web technologies can be used to build a real-world application that improves efficiency, organization, and accessibility in library systems.
