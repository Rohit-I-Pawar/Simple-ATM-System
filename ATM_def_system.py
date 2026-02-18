ATM = {
    "Rohit":{"PIN":2614,"Balance":20000},
    "Zoro":{"PIN":9865,"Balance":20000},
    "Robin":{"PIN":7814,"Balance":20000}
}

Transactions = []
def show_history():
    f = open("Transactions-History" , "r")
    line = f.readlines()

    if len(line) == 0:
        print("No History Found")

    else:
        for line in reversed(line):
            print(line) 
    f.close()          


def ATM_pin():
 tries = 3 
 while tries > 0:
   Name = input("Enter your name:")
   if Name not in ATM:
    print("Entered Wrong Name >> TRY AGAIN <<")
    continue
   
   pin = int(input("Enter your PIN:"))
   if Name in ATM and pin == ATM[Name]["PIN"]:
     print(f"Login Successfully Welcome {Name} ")
     print(f"Your Balance {ATM[Name]["Balance"]} ")
     return Name

   else:
      tries -= 1
      print(f"You entered wrong PIN >> TRY AGAIN YOU HAVE {tries} tries left")

 if tries == 0:
       print("Your Account has LOCKED...contact here for more information +1994445566")
       return None
 

def change_pin(Name):
   old = int(input("Enter Old PIN :"))
   if old == ATM[Name]["PIN"]:
      new = int(input("Enter New PIN :"))
      ATM[Name]["PIN"] = new
      print("PIN changed Successfully")
      
   else:
      print("Wrong Old PIN")
      
    
def Withdraw_or_Deposit(Name):
    while True:
       user = input("what you would like to do >>> Deposit:1 / Withdraw:2 / Exit:3 / History:4 / Change PIN:5 <<<:"))

       if user == "1":
          account = int(input("Enter Amount:"))
          ATM[Name]["Balance"] += account
          Transactions.append(account)
          with open("Transactions-History","a") as f:
             f.write(f"Deposit {account}\n")
             f.close()

          print("Successfully Deposit")
          print(f"Your current Balance >> {ATM[Name]["Balance"]} <<")

       elif user == "2":
          account = int(input("Enter Amount:"))
          if account <= ATM[Name]["Balance"]:
            ATM[Name]["Balance"] -= account
            Transactions.append(account)
            with open("Transactions-History","a") as f:
               f.write(f"Withdraw {account}\n")
               f.close()

            print("Successfully Withdraw")
            print(f"Your current Balance >> {ATM[Name]["Balance"]} <<")
          else:
             print("Insufficient Balance") 
             

       elif user == "3":
          print("Thank for using our ATM ") 
          return
          
       elif user == "4":
          show_history()

       elif user == "5":
          change_pin(Name) 
          
     
       else:
         print("Invaild option")


Hii = ATM_pin()

if Hii is not None:
  Withdraw_or_Deposit(Hii)
 
  
  


 
            
  