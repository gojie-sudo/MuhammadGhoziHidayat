# Program Simulasi Login

USERNAME = "admin"
PASSWORD = "python"

#Gunakan rumus for, karna dalam soal max percobaan 3 kali maka range nya hanya sampai 3
for percobaan in range(3):
    user = input("insert username: ")
    pw = input("insert password: ")

    if user == USERNAME and pw == PASSWORD:
        print("Login was successful! Welcome!,", user)
        break
    else:
        print("your user or password is incorrect! Please try again.\n")

else:
    print("You have failed to log in 3 times. Akses denied.")