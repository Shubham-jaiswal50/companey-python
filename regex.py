import re

email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
email = "example@test.com"

if re.match(email_pattern, email):
    print("Valid email")
else:
    print("Invalid email")