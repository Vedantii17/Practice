import validators   # Importing your custom module


# Custom Exception
class InvalidInputError(Exception):
    pass


# Class for the Case Study (e.g., User / Student / Customer Registration)
class UserAccount:
    def __init__(self, name, email, phone, password):
        if not validators.validate_email(email):
            raise InvalidInputError("Invalid email format!")
        if not validators.validate_phone(phone):
            raise InvalidInputError("Phone number must be 10 digits starting with 6-9!")
        if not validators.validate_password(password):
            raise InvalidInputError("Password needs 8+ chars, 1 uppercase, 1 digit, 1 special char!")

        self.name = name
        self.email = email
        self.phone = phone
        self.__password = password   # private attribute

    def display(self):
        print("\n--- Account Created Successfully ---")
        print(f"Name  : {self.name}")
        print(f"Email : {self.email}")
        print(f"Phone : {self.phone}")


# Function to collect input and handle exceptions
def register_user():
    try:
        name = input("Enter Name: ")
        email = input("Enter Email: ")
        phone = input("Enter Phone (10 digits): ")
        password = input("Enter Password: ")

        user = UserAccount(name, email, phone, password)
        user.display()

    except InvalidInputError as e:
        print("Validation Error:", e)
    except Exception as e:
        print("Unexpected Error:", e)
    finally:
        print("Registration attempt finished.")


# Run the program
register_user()