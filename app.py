import logging as lg
lg.basicConfig(
    filename="app.log",
    level = lg.DEBUG,
    format = "[%(asctime)s - %(levelname)s]-%(message)s"
)
#total operations
operations = (
    "1. Balance\n",
    "2. Withdrawl\n"
    "3. Deposit\n"
    "4. Transfer\n"
    "5. History\n"
    "6. Exit\n"
)
#account table
account_table = {12345:6789,
                 6789:1234}
#user_table
user_table = {12345:["vishnu","kattavishnusowbhagyam@gmail.com",1000],
              6789:["sowbhagyam","vishnu@gmail.com",2000]}
#checking valid user
def valid_user(user_name:int,password:int):
    lg.debug("user in login page")
    if user_name in account_table:
        if account_table[user_name] == password:
            lg.info("user login successful")
            print("user login successful")
            return True
        else:
            lg.info("please check your credintials")
            print("please check your login credintials")
            return False
    else:
        lg.warning("please check your login credintials")
        print("please check your login credintials")
        return False

#balance checking
def balance(user_name:int):
    lg.info("user in balance page")
    if user_name in user_table:
        amount = user_table[user_name][2]
        lg.info(f"{user_name} user current balance is {amount}")
        print(f"{user_name} user current balance is {amount}")
    else:
        lg.warning("user not found")
        print("user not found")
#withdrawl amount
def withdraw(user_name):
    lg.debug("user in withdrawl page")
    amount = user_table[user_name][2]
    withdraw = int(input("please enter withdraw amount: "))
    if amount >= withdraw:
        user_table[user_name][2] -= withdraw
        lg.info(f"{withdraw} withdraw successful and current balance is {user_table[user_name][2]}")
        print(f"{withdraw} withdraw successful and current balance is {user_table[user_name][2]}")
    else:
        lg.warning("insufficient balance")
        print("insufficient balance")
#deposit
def deposit(user_name):
    lg.info("user in deposit page")
    deposit = int(input("enter an amount for deposit: "))
    if user_name in user_table:
        user_table[user_name][2] += deposit
        lg.info(f"{deposit} amount is deposit to user account and current balance is {user_table[user_name][2]}")
        print(f"{deposit} amount is deposit to user account and current balance is {user_table[user_name][2]}")
    else:
        lg.warning("user not found")
        print("user not found")
#transfer amount
def transfer(user_name):
    lg.info("user in transfer page")
    reciever_account = int(input("please enter recievr account number: "))
    amount = int(input("please enter amount to transfer: "))
    lg.info(f"reciever account is {reciever_account} and amount is {amount}")
    current_amount = user_table[user_name][2]
    if reciever_account in user_table:
        if current_amount >= amount:
            user_table[user_name][2] -= amount
            user_table[reciever_account][2] += amount
            lg.info(f"{amount} amount is transferred to {reciever_account} and current balance is {user_table[reciever_account][2]}")
            print(f"{amount} amount is transferred to {reciever_account} and current balance is {user_table[reciever_account][2]}")
        else:
            lg.warning("insufficient balance")
            print("insufficient balance")
    else:
        lg.warning("reciever account not found")
        print("reciever account not found")
            
#history
def history(user_name):
    lg.info("user in history page")
    print("history page under development process")
    pass
def exit_func():
    lg.info("user in exit page")
    print("successfully excited and thank you for choosing codegnan online banking service:")
    return True
    pass
#choosing operation
def choose_operation(acc_no,choice):
    lg.info(f"selected operation is {choice-1}")
    val = False
    if choice == 1:
        balance(user_name = acc_no)
    elif(choice == 2):
        withdraw(user_name = acc_no)
    elif(choice == 3):
        deposit(user_name = acc_no)
    elif(choice == 4):
        transfer(user_name = acc_no)
    elif(choice == 5):
        balance(user_name = acc_no)
    elif(choice == 6):
        val = exit_func()
    else:
        print("please enter a number in (1-6): ")
         

if __name__ == "__main__":
    print("Welcome to the online codegnan banking")
    lg.info("welcome to the online codegnan banking")
    acc_no = int(input("please enter your account number: "))
    pin = int(input("please enter pin number: "))
    lg.info(f"user credintials {acc_no} and password is {pin}")
    while(True):
        if valid_user(user_name = acc_no,password = pin):
            print(*operations)
            lg.info(operations)
            choice = int(input("please select operation (1-6): "))
            exit_func_val = choose_operation(acc_no = acc_no,choice = choice)
            if exit_func_val:
                break
            pass
        else:
            lg.warning("user not found")
            print("user not found")
            break

