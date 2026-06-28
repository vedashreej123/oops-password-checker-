Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> print("Password Checker")
Password Checker
>>> password = input("Enter your password: ")
Enter your password: bitch123
>>> if len(password) >= 8:
...     print("Good length")
... else:
...     print("password is too short")
... 
...     
Good length
>>> if any(char .isdigit() for char in password):
...     print("Password contains a number")
... else:
...     print("Password needs at least one number")
... 
...     
Password contains a number
