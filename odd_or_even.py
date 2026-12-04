def main():
    while True:
        user = input("Enter a Number (q to quit): ")

        if user.isdigit():
            user = int(user)
            print(f"{user} is Odd" if user % 2 == 1 else f"{user} is Even")
        elif user.lower() == "q":
            break
        else:
            continue

if __name__ == "__main__":
    main()