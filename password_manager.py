print("Password Manager")

master_password = "1234"

password = input("Enter Master Password: ")

if password == master_password:
    print("Login Successful ✅")

    website = input("Enter Website Name: ")
    username = input("Enter Username: ")
    saved_password = input("Enter Password: ")

    print("\nPassword Saved Successfully ✅")

    print("\nYour Details:")
    print("Website:", website)
    print("Username:", username)
    print("Password:", saved_password)

else:
    print("Wrong Master Password ❌")
