ATM = {

    "Rohit":{"PIN":2614,"Balance":5000},
    "Dragon":{"PIN":6495,"Balance":3000},
    "Luffy":{"PIN":5952,"Balance":1000}
}    


tries = 3

while tries > 0:
        
        Name = input("Enter your name:")
        if Name not in ATM:
              print("You entered wrong name >> Try Again <<")
              continue
        
        pin = int(input("Enter your PIN:"))
                
        if Name in ATM and  pin == ATM[Name]["PIN"] :
               print(f"Login Successfully Welcome")
               print(f"Yout blance is >> {ATM[Name]["Balance"]} <<") # This coding is for PIN System
               break 

        else:
            tries -=1
            print(f"Wrong PIN >> Attempts {tries} left")
            continue

if tries == 0:
      print("Your Account has LOCKED") 
      
while True:
 user = input("what you would like to do >>> Deposit / Withdraw / Exit <<<:") # This down side coding is for Deposit / Withdraw System 
 if user == "Deposit":
      account = int(input("Emter Amount:")) 
      ATM[Name]["Balance"] += account

      print("Successfully Deposit")
      print(f"Your current Balance >> {ATM[Name]["Balance"]} <<")

 elif user == "Withdraw":
      account = int(input("Enter Amount to Withdraw:"))
      if account <= ATM[Name]["Balance"]:
            ATM[Name]["Balance"] -= account

            print("Successfully Withdraw")
            print(f"Your current Balance >> {ATM[Name]["Balance"]} <<")

      else:
            print("Insufficient blance") 
 elif user == "Exit":
      print(f"Thank you for using our ATM {Name} ") 
      break          
            
 else:
      print("Invaild choice")



        