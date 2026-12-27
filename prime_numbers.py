def main():
    while True:
        user = input("Enter a Number (q to quit): ")

        if user.isdigit():
            user = int(user)

            if user <= 0:
                print("Number must be more than zero.")
            elif user == 1:
                print(f"{user} is not Prime.")
            else:
                for i in range(2, user):
                    if user % i == 0:
                        print(f"{user} is not Prime.")
                        break
                else:
                    print(f"{user} is Prime.")
        elif user.lower() == "q":
            break
        else:
            continue

if __name__ == "__main__":
    main()