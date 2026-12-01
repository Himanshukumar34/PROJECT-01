import random
 
while True:
    num2=random.choice(["rock","paper","scissor"])
                                                          #computer choose our choice
    num3=str(input(" For play game type ok :")) #players choose our choice
    if num3=="ok":
        num1=str(input("Enter any choice (rock ,paper,scissor):  "))
        if num1==num2:     #when both players choose same choice  
            print("Game is tie")

        elif num1=="scissor" and num2=="paper": 
           print("You WIN the GAME  ")   


        elif num1=="paper" and num2=="rock": 
           print("You WIN the GAME  ")    
        

        elif num1=="rock" and num2=="scissor": 
            print("You WIN the GAME  ")    
            
            
        else:                      #this time computer win the game
            print("YOU lose the Game ,try again ")
    else:
        print("THANKS YOU ")
        break

    
