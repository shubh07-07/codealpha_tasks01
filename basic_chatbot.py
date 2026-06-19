def bot_response(speak):
    if speak == "hello":
        print("hey there!")
    elif speak == "how are you?":
        print("im fine.")
    elif speak == "bye":
        print("goodbye!")
        
    else:
        print("sorry i coudnt understand u ")     
while True:   
    speak = input("say something!:")
    speak = speak.lower().strip()     
    reply = bot_response(speak)
    if speak == "bye":
        break   
       

    
