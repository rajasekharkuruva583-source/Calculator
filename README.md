# 🧮 Django Calculator | Python Web Application

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-Web_Framework-green?logo=django&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-Frontend-orange?logo=html5&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-purple?logo=bootstrap&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite&logoColor=white)

## 📌 Project Overview

The Django Calculator is a web-based application developed using Python and the Django framework. It allows users to perform basic mathematical calculations through a simple and user-friendly interface.

The application supports five mathematical operations: Addition, Subtraction, Multiplication, Division, and Floor Division.

Users can enter two numbers, select the required operation, and calculate the result. The backend processes the submitted values and displays the output dynamically on the web page.

This project demonstrates practical knowledge of Python programming, Django views, HTTP request handling, form processing, input validation, and exception handling.

## ✨ Key Features

- ➕ **Addition:** Calculates the sum of two numbers.
- ➖ **Subtraction:** Calculates the difference between two numbers.
- ✖️ **Multiplication:** Multiplies two numbers.
- ➗ **Division:** Performs division with zero-division protection.
- 🔢 **Floor Division:** Returns the integer floor of the division result.
- ✅ **Input Validation:** Handles empty and invalid inputs.
- ⚠️ **Error Handling:** Displays an appropriate message when division by zero is attempted.
- 🎨 **User-Friendly Interface:** Clean and responsive calculator design.
- 📊 **Dynamic Results:** Displays calculation results directly on the application page.

## 🖥️ Application Screenshots

### 1. Calculator Home Page

The home page allows users to enter two numbers and select a mathematical operation.

![Calculator Home](Calculator/screenshots/Home.png)

### 2. Calculation Result

Displays the calculated result after the user submits the form.

![Calculator Result](Calculator/screenshots/Result.png)

### 3. Error Handling

Displays an error message when an invalid calculation, such as division by zero, is attempted.

![Calculator Error](Calculator/screenshots/Error.png)

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| HTML5 | Web page structure |
| CSS3 | Interface styling |
| Bootstrap 5 | Responsive UI components |
| SQLite | Database |
| Git & GitHub | Version control |
| Visual Studio Code | Development environment |

## 📂 Project Structure

```text
Calculator/
│
├── app/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
│
├── Calculator/
│   ├── screenshots/
│   │   ├── Home.png
│   │   ├── Result.png
│   │   └── Error.png
│   │
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── templates/
│   └── calculator.html
│
├── .gitignore
├── manage.py
└── README.md
```

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/rajasekharkuruva583-source/Calculator.git
```

### 2. Navigate to the Project Directory

```bash
cd Calculator
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Django

```bash
pip install django
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Start the Development Server

```bash
python manage.py runserver
```

### 8. Open the Application

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## 🧮 Available Mathematical Operations

| Operation | Example | Output |
|---|---|---:|
| Addition | 50 + 50 | 100 |
| Subtraction | 100 - 50 | 50 |
| Multiplication | 10 × 5 | 50 |
| Division | 100 / 5 | 20 |
| Floor Division | 10 // 3 | 3 |

## 🧠 Django Concepts Implemented

**1. Django Views**

Implemented views to process HTTP GET and POST requests and execute the calculator's backend logic.

**2. Form Handling**

Used Django's request handling functionality to retrieve values submitted through HTML forms.

**3. Conditional Statements**

Used `if`, `elif`, and `else` statements to execute the selected mathematical operation.

**4. Exception Handling**

Used `try-except` blocks to handle invalid numeric inputs.

**5. Input Validation**

Implemented validation for missing values and unsupported operations.

**6. Dynamic Template Rendering**

Used Django's `render()` function to display calculation results and error messages in the HTML template.

## 🎯 Learning Outcomes

- Practical understanding of Python and Django.
- Implementing mathematical operations using Python.
- Handling HTTP GET and POST requests.
- Processing HTML form submissions.
- Implementing input validation and exception handling.
- Understanding Django views and template rendering.
- Building a functional web application using Django.

## 🔮 Future Enhancements

- Add decimal number support.
- Introduce calculation history.
- Add a clear/reset button.
- Implement a scientific calculator mode.
- Improve accessibility and keyboard interaction.

## 👨‍💻 Developer

**Kuruva Rajasekhar**

Aspiring Python Developer | Django Developer

GitHub: [Kuruva Rajasekhar](https://github.com/rajasekharkuruva583-source)

---

⭐ If you find this project useful, feel free to explore the source code and share your feedback.

**Thank you for visiting my project!**
