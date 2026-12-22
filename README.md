<div align="center">

# 🧾 OOP Regex — Customer Registration

A command-line customer registration system built with **Python**, **OOP** and **Regular Expressions**.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Type](https://img.shields.io/badge/Type-CLI-lightgrey)
![Concepts](https://img.shields.io/badge/Concepts-OOP%20%7C%20Regex-success)

[GitHub](https://github.com/Mahdishahsavany) · [LinkedIn](https://www.linkedin.com/in/mahdishahsavany)

</div>

---

## 📖 About

This project registers customers through the terminal. Every input (name, phone, email, password) is validated with a regex, and the program keeps asking until the value is valid.

**Features**

- 🧱 Reusable `Customer` class (OOP)
- 🔍 Regex validation for all four fields
- 🔁 Automatic re-prompt on invalid input
- 🙈 Password is masked in the output
- 📦 Standard library only, no dependencies

---

## 📁 Project Structure

```text
python-oop-regex-customer-registration/
├── customer.py     # Customer class: input, validation, display
├── customers.py    # Entry point: registers two customers
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

**Requirements:** Python 3.x

```bash
git clone https://github.com/Mahdishahsavany/python-oop-regex-customer-registration.git           
cd python-oop-regex-customer-registration
python customers.py
```

> Use `python3 customers.py` if `python` doesn't work on your system.

---

## 🖥️ Example Run

```text
Please enter your name: Ali123
Please enter a valid name.
Please enter your name: Ali Rezaei
Please enter your phone number: 09123456789
Please enter your email: ali.rezaei@gmail.com
Please enter your password (At least 8 characters, including 1 uppercase letter and 1 number): Passw0rd123
Successfully registered.
==================================== Customer Information ====================================
Name: Ali Rezaei
Phone: 09123456789
Email: ali.rezaei@gmail.com
Password: ***********
-----------------------------------------------------------------------------------------------
```

The same flow then repeats for the second customer.

---

## ✅ Validation Rules

| Field | Rule | Regex |
| --- | --- | --- |
| **Name** | English letters and spaces only | `^[a-zA-Z ]+$` |
| **Phone** | Starts with `09` or `+989`, followed by 9 digits | `^(09\|\+989)\d{9}$` |
| **Email** | Starts with a letter; domain must be `gmail.com`, `yahoo.com` or `icloud.com` | `^[a-z]+[a-z0-9_.]*@(gmail\|yahoo\|icloud)\.com$` |
| **Password** | Min. 8 characters, at least 1 uppercase letter and 1 digit | `^(?=.*[A-Z])(?=.*[0-9]).{8,}$` |

| Field | ✅ Valid | ❌ Invalid |
| --- | --- | --- |
| Name | `Ali Rezaei` | `Ali123`, `علی` |
| Phone | `09123456789`, `+989123456789` | `9123456789`, `0912345678` |
| Email | `ali.reza_1@gmail.com`, `Ali@YAHOO.com` | `1ali@gmail.com`, `ali@outlook.com` |
| Password | `Passw0rd` | `password1`, `PASSWORD`, `Pass1` |

---

## ⚙️ How It Works

Each `get_*` method asks for input, checks it with `re.match()`, stores it on success, and otherwise calls itself again until the input is valid.

```python
def get_phone(self):
    phone = input("Please enter your phone number: ")
    if re.match(r"^(09|\+989)\d{9}$", phone):
        self.phone = phone
    else:
        print("Please enter a valid phone number.")
        self.get_phone()
```

`register()` runs all four steps in order, and `display_info()` prints the result.

**Concepts practiced:** classes and objects, methods, modules and imports, regex (anchors, character classes, quantifiers, groups, lookaheads, flags), recursion, f-strings.

---

## 🔧 Ideas for Improvement

- [ ] Replace recursion with a `while` loop
- [ ] Use `re.fullmatch()` and precompile patterns with `re.compile()`
- [ ] Support Persian letters in names
- [ ] Add password confirmation and hash passwords instead of storing plain text
- [ ] Separate validation from I/O and add unit tests
- [ ] Save customers to a JSON file or SQLite database

---

## 👤 Author

**Mahdi Shahsavany**

- GitHub: [@Mahdishahsavany](https://github.com/Mahdishahsavany)
- LinkedIn: [Mahdishahsavany](https://www.linkedin.com/in/mahdishahsavany)
