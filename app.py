def login(username, password):
    if username == "admin" and password == "admin123":
        return "Login successful"
    return "Invalid credentials"

print("*"*30)
print("Welcome to the login system.")
print(login("admin", "admin123"))