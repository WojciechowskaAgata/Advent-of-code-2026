list_day7 = []
with open("day7.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day7.append(line.strip())
print(list_day7)

#Part one
list_day7_1 = []
symbols = ["+","-"]
counter = 0
for i in range(len(list_day7)):
    small_list = []
    location = list_day7[i][:list_day7[i].index(' ')]
    instruction = ""
    j = list_day7[i].index(' ')+1                                                                                                                                                                                                                   
    while (list_day7[i][j].isdigit() != True and list_day7[i][j].isupper() != True and list_day7[i][j] not in symbols):
        instruction += list_day7[i][j]
        j += 1
    r = list_day7[i][j::]
    small_list.append(location)
    small_list.append(instruction)
    small_list.append(r)
    list_day7_1.append(small_list)
counter = len(list_day7_1)

counter2 = 0
locations = []
loc = []
for i in range(len(list_day7_1)):
    if list_day7_1[i][1] == "is at ":
        locations.append([list_day7_1[i][0],list_day7_1[i][2].split(",")[0], list_day7_1[i][2].split(",")[1]])
        loc.append(list_day7_1[i][0])
#print(locations)
counter2 = len(locations)

while (counter2 < counter and "SHOVEL" not in loc):
    for j in range(len(list_day7_1)):
        point = list_day7_1[j][0]
        if list_day7_1[j][1] == "is " and point not in loc:
            s = ""
            for k in range(len(list_day7_1[j][2])):
                if list_day7_1[j][2][k].isupper():
                    s += list_day7_1[j][2][k]
            d = list_day7_1[j][2][:list_day7_1[j][2].index(" ")]
            dx = int(d.split(",")[0])
            dy = int(d.split(",")[1])
            for i in range(len(locations)):
                if locations[i][0] == s:
                    locations.append([point, int(locations[i][1]) + dx, int(locations[i][2]) + dy])
                    loc.append(point)
        elif list_day7_1[j][1] == "is between " and point not in loc:
            s1 = ""
            s2 = ""
            k0 = 0
            for k in range(len(list_day7_1[j][2])):
                if list_day7_1[j][2][k].isupper():
                    s1 += list_day7_1[j][2][k]
                elif s1 != "":
                    k0 = k
                    break
            for z in range(k0, len(list_day7_1[j][2])):
                if list_day7_1[j][2][z].isupper():
                    s2 += list_day7_1[j][2][z]
            x1 = y1 = x2 = y2 = None
            for i in range(len(locations)):
                if locations[i][0] == s1:
                    x1 = int(locations[i][1])
                    y1 = int(locations[i][2])
                if locations[i][0] == s2:
                    x2 = int(locations[i][1])
                    y2 = int(locations[i][2])
            if x1 != None and x2 != None:
                locations.append([point, (x1 + x2) // 2, (y1 + y2) // 2])
                loc.append(point)
    poprzedni = counter2
    counter2 = len(locations)
    #print(counter, counter2)
    if counter2 == poprzedni:
        break

#print(locations)
for i in range(len(locations)):
    if locations[i][0] == "SHOVEL":
        print(locations[i])
