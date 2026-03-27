# 💰 Expense Tracker (Python + MySQL)

A simple and efficient **console-based Expense Tracker** built using Python and MySQL.
This application allows users to track daily expenses, categorize spending, and view summarized reports.

---

## 🚀 Features

* 🔐 User Registration & Login
* ➕ Add Daily Expenses
* 📂 Category-wise Expense Tracking
* 📊 Monthly Expense Summary
* 📅 User-friendly Date Input (DD-MM-YY format)
* 🗄️ MySQL Database Integration

---

## 🛠️ Tech Stack

* **Language:** Python
* **Database:** MySQL
* **Libraries:** mysql-connector-python

---

## 📁 Project Structure

```
Expense_Tracker_Project/
│
├── main.py
├── README.md
├── requirements.txt
│
├── db/
│   ├── db_config.py
│   ├── schema.sql
│   └── __init__.py
│
└── services/
    ├── user_service.py
    ├── expense_service.py
    └── __init__.py
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```
git clone https://github.com/your-username/expense-tracker.git
cd expense-tracker
```

---

### 2️⃣ Install dependencies

```
pip install -r requirements.txt
```

---

### 3️⃣ Setup MySQL Database

* Open MySQL Workbench or terminal
* Run the SQL file:

```
SOURCE db/schema.sql;
```

---

### 4️⃣ Configure Database Connection

Open:

```
db/db_config.py
```

Update:

```python
password="your_mysql_password"
```

---

### ▶️ Run the application

```
python main.py
```

---

## 📌 Example Usage

```
==== EXPENSE TRACKER ====

1. Register
2. Login
3. Exit
```

---

## 🧠 Concepts Used

* Python Modular Programming
* MySQL Database Design
* CRUD Operations
* SQL Aggregations (SUM, GROUP BY)
* Date Handling & Formatting

---

## 🚀 Future Improvements

* 📊 Graph visualization (matplotlib)
* 📁 Export to CSV
* 🌐 Web version using Flask
* 🔐 Password hashing

---

## 👨‍💻 Author

**Yeswanth Sarma**

* 📧 [yeswanth012003@gmail.com](mailto:yeswanth012003@gmail.com)
* 📍 Andhra Pradesh, India

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
