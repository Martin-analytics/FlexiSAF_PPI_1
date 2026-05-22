import json


class Profile:
    def __init__(self):
        self.name = ""
        self.age = ""
        self.email = ""
        self.phone = ""

    def collect_user_profile(self):
        self.name = self.get_name()
        self.age = self.get_age()
        self.email = self.get_email()
        self.phone = self.get_phone()

    # INFO GETTERS
    def get_name(self):
        while True:
            name = input("Enter your name: \n")
            name = self.valid_name(name)
            if name:
                return name

    def get_age(self):
        while True:
            age = input("Enter your age: \n")
            age = self.valid_age(age)
            if age:
                return age
            else:
                print("Enter a valid age!")

    def get_email(self):
        while True:
            email = input("Enter your email address: \n")
            email = self.valid_email(email)
            if email:
                return email

    def get_phone(self):
        while True:
            phone = input("Enter your phone number: \n")
            phone = self.valid_phone(phone)
            if phone:
                return phone

    # VALIDATORS
    def valid_name(self, data):
        if data.strip() == "" or data.isdigit():
            print("Invalid name!")
            return None
        return data.strip()

    def valid_age(self, data):
        if data.isdigit():
            num_data = int(data)
            if 10 <= num_data <= 120:
                return num_data
        print("Invalid age!")
        return None

    def valid_email(self, data):
        if "@" in data and "." in data:
            return data.strip()
        print("Invalid email!")
        return None

    def valid_phone(self, data):
        if data.isdigit():
            return data
        print("Invalid phone number!")
        return None

    # SAVE TO JSON
    def save_json(self):
        info = {
            "name": self.name,
            "age": self.age,
            "email": self.email,
            "phone": self.phone
        }

        with open("profile.json", "w") as f:
            json.dump(info, f, indent=4)

    # LOAD JSON
    def load_json(self):
        with open("profile.json", "r") as f:
            return json.load(f)

    # DISPLAY
    def display_profile(self):
        print("===== USER PROFILE =====")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Email: {self.email}")
        print(f"Phone: {self.phone}")


def main():
    profile = Profile()
    profile.collect_user_profile()
    profile.save_json()
    profile.display_profile()


main()
