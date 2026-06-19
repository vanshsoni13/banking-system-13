import time
from colorama import init, Fore, Style, Back
import os

init()

os.system('cls')
print("")

def typing(text):
    
    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.1)

def delete_typing(text):
    
    for _ in range (len(text)):
        print('\b \b', end="", flush=True)
        time.sleep(0.05)
        
def checking_text(text):
    
    for k in text:
        print(k, end="", flush=True)
        time.sleep(0.05)
    
message = "Welcome to Banking System..."
typing(Fore.YELLOW + message)
time.sleep(1)
delete_typing(message)
time.sleep(0.5)
typing(Fore.LIGHTBLUE_EX + "Loading...")
print(Style.RESET_ALL)
time.sleep(1)
os.system('cls')

invalid = 3
while invalid > 0:
    username = input("Enter your username: ")
    pas = input("Enter your password: ")

    if username.lower() == "vanshsoni" and pas.lower() == "soni":
                bal = 0
                check = Fore.LIGHTYELLOW_EX + "Checking... Please wait"
                checking_text(check)
                time.sleep(1.5)
                print(Style.RESET_ALL)
                
                
                animation = Style.BRIGHT + "Welcome to our banking services " + username
                typing(animation)
                time.sleep(1.5)
                os.system('cls')
                while True:
                        
                    
                        print("Choose services: ")
                        print("1. Check Balance")
                        print("2. Deposit")
                        print("3. Withdraw cash")
                        print("4. Log out")
                   
                    
                        try:
                            user = int(input(Style.BRIGHT +"Choice your selection 1/2/3/4: "))
                        
                            if user == 1:
                                baln = Fore.GREEN + "Total balance: ", bal
                                typing(baln)
                                print(Style.RESET_ALL)
                                print("")
                                
                                
                            elif user ==2:
                                depo = int(input("Enter amount to be deposit: "))
                                bal = bal+depo
                                print(Fore.GREEN + "Your total balance is: ", bal)
                                print(Style.RESET_ALL)
                                print("")
                            
                            elif user ==3:
                                withdraw = int(input("Enter amount withdrawal: "))
                                
                                if withdraw >bal:
                                    print(Fore.RED + "Insufficient balance")
                                    print(Fore.YELLOW + "Your total balance is: ", bal)
                                    print(Style.RESET_ALL)
                                    print("")
                                else:
                                    bal = bal-withdraw
                                    print(Fore.GREEN + "Your total balance is: ", bal)
                                    print(Style.RESET_ALL)  
                                    print("")   
                            elif user == 4:
                                print(Fore.CYAN + "Good bye")
                                break
                                
                            
                                    
                        except ValueError:
                               print(Fore.RED + "Error: Please type a valid number, not text!")
                               print(Style.RESET_ALL)

    elif invalid <= 3 :
        print("Wrong username or password")
        print("")
        invalid = invalid - 1
        print("Only " +  str(invalid) + " Chance left")
        print("")

if invalid == 0:
        print(Fore.RED + "Account temporary blocked. Try again later")
        
    

    
  