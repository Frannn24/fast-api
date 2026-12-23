counter = 1

while counter <= 10:
    print(f"Current counter: {counter}")
    counter += 1
else:
    print("Counter has reached its limit.")
    

response= ""

while response.lower() != "yes":
    response = input("Do you want to exit the loop? (yes/no): ")
    print(f"You entered: {response}")
else:
    print("Exiting the loop.")