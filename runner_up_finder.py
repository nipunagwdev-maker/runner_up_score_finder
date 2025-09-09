#take the user inputs
user_inputs = input("Enter your scores : ")

#make the empty list to save as integers
scores = []

#use try to avoid charactors take as inputs
try:
    for i in user_inputs:
        scores.append(int(i))

except ValueError:
    pass

#just checking the list we have made
#print(scores)

temp_max =scores[0]
for x in scores:
    if x > temp_max:
        list_max= x
    else:
        list_max = temp_max
        

#print(list_max)

#so the max value of the list is founded, it's list_max

scores.remove(list_max)
print(scores)


temp_max =scores[0]
for x in scores:
    if x > temp_max:
        list_max= x
    else:
        list_max = temp_max
        
print(list_max)


    