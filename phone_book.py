phone_book = {
    "Mayank": "9049199799",
    "Pratik": "7845129635",
    }


while True: 
    
    user_input = input("What do you want to do (Add contact/ Modify existing contact/ Close app?")
    user_input = user_input.lower()
    
    if ("close" in user_input):
       break
   
    elif("add contact" in user_input or "new contact" in user_input):
       new_name = input("Enter your Name: ")
       new_number = input("Enter phone number: ")
       phone_book[new_name] = new_number
       print(phone_book)

    elif ("modify" in user_input):
       update = input("Which contact do you want to upgrade?")
       update2 = input("Enter new number: ")
       phone_book[update] = update2
       
    else:
        print("invalid prompt")


print ("Final Updated PhoneBook:", phone_book)











    
    