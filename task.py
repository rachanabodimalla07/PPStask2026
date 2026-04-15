def atm_simulation():
    correct_pin = "1234"
    balance = 0

    pin = input("Enter your 4-digit PIN: ")
    if pin != correct_pin:
        print("Invalid PIN")
        return

    print("PIN accepted. You may proceed with operations.")
    print("Commands: deposit <amount> | withdraw <amount> | balance | exit")

    while True:
        command = input("Enter operation: ").strip().split()

        if not command:
            continue

        action = command[0].lower()

        if action == "deposit":
            if len(command) == 2 and command[1].isdigit():
                amount = int(command[1])
                balance += amount
                print(f"Deposited {amount}. Current balance: {balance}")
            else:
                print("Invalid deposit command. Usage: deposit <amount>")

        elif action == "withdraw":
            if len(command) == 2 and command[1].isdigit():
                amount = int(command[1])
