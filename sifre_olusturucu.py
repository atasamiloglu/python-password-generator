import string
import random


def create_password(length):
    #characters pool: lowercase letters and digits
    pool = string.ascii_letters + string.digits + string.punctuation

    password = "".join(random.choices(pool, k = length))
    return password


print("*********************************************")
print("*        SECURE PASSWORD GENERATOR          *")
print(("*                WELCOME                *"))
print("*********************************************")

print("This program generates passwords that are impossible to crack, just for you.")

keep_going= True

while keep_going:
    try:
        char_count = int(input("How many characters should your password be? : "))

        new_password = create_password(char_count)

        print(f"Here is your new password: {new_password}")


        answer = input("\nDo you want to create another password? (Yes / No) : ").lower().strip()

        if answer != "yes" and answer != "y":
            print("Stay secure! Goodbye.")
            keep_going = False
    except ValueError:
        print("Please enter a valid number!")






