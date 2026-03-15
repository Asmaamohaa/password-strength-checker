import re
import sys
obvious_password = (["12345678", "password", "administrator"])
password = input("Enter password: ")
if password.casefold() in obvious_password:
    sys.exit("obvious_password blocked")
if len(password) < 8:
    sys.exit("Too short")
score = 0
if re.search("[A-Z]", password):
    score += 1
if re.search("[a-z]", password):
    score += 1
if re.search("[0-9]", password):
    score += 1
if re.search("[@#$%^&*()?:><]", password):
    score += 1   

if score == 4:
    print("strong password!")
elif score >= 3:
    print("moderate password")
else:
    print("weak password")