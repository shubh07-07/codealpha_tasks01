import random
names = [ "circle","square"  ,"cube" ,"green" ,"red" ]
secret_word=random.choice(names)
blank_list = ["_"]*len(secret_word)
attempts = 6
print(blank_list)
while attempts>0:
    print("\n" + " ".join(blank_list))
    print(f"attempts left:{attempts}")
    guess = input("enter a letter:").lower()
    if guess in secret_word:
        print("the guess is correct...")
        for i in range(len(secret_word)):
               if secret_word[i] == guess:                   
                    blank_list[i] = guess                                
    else:
       print("ur guess was wrong.. try again!")
       attempts -= 1     
    if "_" not in blank_list:
        print(f"congratulations! ypu have won...")
        break
    if attempts == 0:
        print("you are out of attempts.. better luck next time!")    
        break

 

        





       
           
   


