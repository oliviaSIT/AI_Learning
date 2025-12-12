def login():
    correct_user = "admin"
    correct_password = "123456"

    for i in range(3):
        user = input("username: ")
        password = input("password: ")

        if user == correct_user and password == correct_password:
            print("Login success.")
            return
        
        # 如果不正确
        remaining = 2 - i
        if remaining > 0:
            print(f"Incorrect. You have {remaining} more attempts.")
        else:
            print("Login failed. Account locked.")

login()
