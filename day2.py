list_day2 = []
list_day2_copy = []
with open("day2.txt") as file:
    lines = file.readlines()
for element in lines:
    list_day2.append(element.strip())
list_day2_copy = list_day2.copy()

input_day2 = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv";
while len(input_day2) < len(list_day2[0]):
    input_day2 += input_day2
    input_day2 += input_day2
    input_day2 += input_day2
    input_day2 += input_day2


#first part
steps = 0
while (len(list_day2[0]) > 0):
     if input_day2[steps] == list_day2[0][0]:
         list_day2[0] = list_day2[0][1::]
     steps+=1
print("First answer:",steps-1)


# second part
#distance: r - 6, v-5, b - 4, g-3, y - 2, o - 1
r = 6
v = 5
b = 4
g = 3
y = 2
o = 1
max_steps = 0
text = list_day2_copy[0]
list_day2 = []
for i in range(len(text)):
    list_day2.append(text[i])
    
if list_day2.count("r") > 0:
    max_steps += (list_day2.count("r"))*r
if list_day2.count("v") > 0:
    max_steps += v
    max_steps += (list_day2.count("v") - 1)*6
b+=1
g +=1
y+=1
o+=1
if list_day2.count("b") > 0:
    max_steps += b
    max_steps += (list_day2.count("b") - 1)*6
g+=1
y+=1
o+=1
if list_day2.count("g") > 0:
    max_steps += g
    max_steps += (list_day2.count("g") - 1)*6
y+=1
o+=1
if list_day2.count("y") > 0:
    max_steps += y
    max_steps += (list_day2.count("y") - 1)*6
o+=1
if list_day2.count("o") > 0:
    max_steps += o
    max_steps += (list_day2.count("o") - 1)*6
print("Second part:",max_steps-1)


    
        
