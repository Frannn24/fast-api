my_list = [1, 2, 3, 4, 5]

addition = 0

for number in my_list:
    addition += number
    print(f"Current number: {number}, Current addition: {addition}")
    

for index, number in enumerate(list(range(100))):
    addition += number
    print(f"Current number: {number}, Current addition: {addition}")
    print(index, number)