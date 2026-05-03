first_name = input("Enter first name:")
last_name = input("Enter last name:")
full_name = first_name + " " + last_name

password = input("Enter password:")
if (len(password)>6) :
    print("correct password")
else:
    print("incorrect password (◠‿◠)")
    exit()
email = input("Enter your Email Adress:")
validation = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

if "@" not in email and "." not in email:
    print("Incorrect Email Adress (◠‿◠)")
    exit()
parts = email.split("@")
user_name = parts[0]
domain_name = parts[1]
print("==========================================")
print(f"User:{user_name}")
print("==========================================")
print(f"Domain:{domain_name}")
print("==========================================")
print(f"Full name:{full_name}")
print("==========================================")
print("LOGIN SUCCESSFULLY INTO THE SYSTEM (◕‿◕) ")