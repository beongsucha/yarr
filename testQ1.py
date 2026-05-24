import random

number_list = [0]*3
a = 1

for i in range(3):
    number_list[a-1] = random.randint(50,100)

    a += 1
    

if(int(number_list[0]) < int(number_list[1])):
    max = int(number_list[1])
    min = int(number_list[0])
    if (int(number_list[1]) < int(number_list[2])):
        max = int(number_list[2])
        mid = int(number_list[1])

    else:
        mid = int(number_list[2])

else:
    
    max = int(number_list[0])
    min = int(number_list[1])

    if (int(number_list[0]) < int(number_list[2])):
        max = int(number_list[2])
        mid = int(number_list[0])

    else:
        mid = int(number_list[2])


number_list = [max, mid, min]
        

if (int(number_list[0]) == int(number_list[1]) or int(number_list[1]) == int(number_list[2])):

    
    print("같은 수 있음")
    print(number_list)
else:
    print(number_list)
