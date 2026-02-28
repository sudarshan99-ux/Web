# 📚 BookNest — Online Bookstore

> BIT233 Web Technology Assignment | Texas College of Management & IT

A full-stack Flask web application for online book purchasing with admin panel, user authentication, shopping cart, and order management.

---

## 🔗 Links
- **Live Demo:** https://yourusername.pythonanywhere.com  
- **GitHub:** https://github.com/yourusername/booknest

---

## 🖥️ Features

- User Registration, Login, Logout, Profile
- Book catalog with search & category filter  
- Shopping cart with quantity management
- Checkout and order history
- Admin dashboard (books, orders, users, categories CRUD)
- Responsive design — Bootstrap 5
- JavaScript form validation

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | HTML5, CSS3, Bootstrap 5, JavaScript |
| Backend | Python 3.10+, Flask 2.3+ |
| Database | SQLite + Flask-SQLAlchemy |
| Auth | Flask-Login + Werkzeug |

---

## 🚀 Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/booknest.git
cd booknest

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python app.py

# 5. Open browser
# http://localhost:5000
```

---

## 🔐 Default Admin Login

| Field | Value |
|-------|-------|
| Email | admin@booknest.com |
| Password | Admin@12345 |

---

## 📁 Project Structure

```
booknest/
├── app.py              # App factory + seed data
├── config.py           # Configuration
├── requirements.txt    # Dependencies
├── models/             # Database models
│   ├── user.py
│   ├── book.py
│   └── order.py
├── routes/             # Flask blueprints
│   ├── main.py
│   ├── auth.py
│   ├── books.py
│   ├── cart.py
│   └── admin.py
├── templates/          # Jinja2 HTML templates
│   ├── base.html
│   ├── home.html
│   ├── auth/
│   ├── books/
│   ├── cart/
│   ├── user/
│   └── admin/
└── static/
    ├── css/style.css
    └── js/main.js
```

---

## 📸 Screenshots

> Add your screenshots here after running the project

---

## 👨‍💻 Author

- **Name:** [Your Name]
- **LCID:** [Your LCID]
- **Course:** BIT233 Web Technology
- **College:** Texas College of Management & IT, Kathmandu
