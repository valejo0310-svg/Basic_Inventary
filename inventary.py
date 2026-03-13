from time import sleep
# Welcome message made by importing functions from python's library
welcome = """
╔════════════════════════════════════════════════════════════╗
        WELCOME TO THE SALES RECORD, RIWI STORE!!
╚════════════════════════════════════════════════════════════╝
"""

for i in welcome:
    print(i, end="", flush=True)
    sleep(0.005)

def Information_registration ():
# Creation of a list called "Sales" where all the data i going to get stored
# Creation of variable that will be used as the iterator for the "for" loop
  Sales = []
  quantity = int(input("How many products do you wish to purchase today?: "))

  # For loop to process the data input
  for i in range(quantity):
  #Aesthetics' part of the code 
    print ("="*60)
  # Use of the reserved word "try" and "except" to prevent the system from closing if the user puts the wrong data type
    product = input("\nIntroduce the product you wish to purchase: ")
    try:
      quantity1 = float(input("Introduce the product's quantity: "))
        
    except ValueError:
                print("Please introduce a valid value ")
    try:
      price = float(input("Introduce product's price: "))         
    except ValueError:
        print("Please introduce a valid value ")

    print("\nProduct added sucessfully")
  #Dictionary created to store all the data previously introduced on the loop
    sell = {
                "product": product,
                "quantity": quantity1,
                "price": price
            }
  #We use the reserved word "append" so all the information added of the dictionary will be shown in the list
    Sales.append(sell)
       

  #Calculate basic operations such as product's amount and the aproximate price 
  #Creation of a empty variable that will be modified to help the code can run smoothly
  total = 0
  # "For" loop created useing the list "Sales" as an iterator and the dictionary "sell"  as the variable
  # So the program can take the information from the list and use it
  for sell in Sales:
      
  # Dictionary print with the added values by the client along side the total
      print("\nProduct:", sell["product"])
      print("Quantity:", sell["quantity"])
      print("Price:", sell["price"])
      print("--------------------")
      total += sell["quantity"] * sell["price"]
      # Final message that shows the total of the purchase
  print(f"Your total purchase price is: {total}")

Information_registration()

