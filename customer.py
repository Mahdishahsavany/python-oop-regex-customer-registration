import re

class Customer:
    name = ""
    phone = ""
    email = ""
    password = ""

    def get_name(self):
        name = input("Please enter your name: ")
        if re.match(r"^[a-zA-Z ]+$", name):
            self.name = name
        else:
            print("Please enter a valid name.")
            self.get_name()

    def get_phone(self):
        phone = input("Please enter your phone number: ")
        if re.match(r"^(09|\+989)\d{9}$", phone):
            self.phone = phone
        else:
            print("Please enter a valid phone number.")
            self.get_phone()

    def get_email(self):
        email = input("Please enter your email: ")
        if re.match(r"^[a-z]+[a-z0-9_.]*@(gmail|yahoo|icloud)\.com$", email, re.I):
            self.email = email
        else:
            print("Please enter a valid email.")
            self.get_email()

    def get_password(self):
        password = input("Please enter your password (At least 8 characters, including 1 uppercase letter and 1 number): ")
        if re.match(r"^(?=.*[A-Z])(?=.*[0-9]).{8,}$", password):
            self.password = password
        else:
            print("Please enter a valid password.")
            self.get_password()

    def register(self):
        self.get_name()
        self.get_phone()
        self.get_email()
        self.get_password()
        print("Successfully registered. ")

    def display_info(self):
        print("==================================== Customer Information ====================================")
        print(f"Name: {self.name}")
        print(f"Phone: {self.phone}")
        print(f"Email: {self.email}")
        print("Password: ***********")
        print("-----------------------------------------------------------------------------------------------")