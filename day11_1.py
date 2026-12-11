list_day11 = []
with open("day11.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day11.append(line.split()[2::])
print(list_day11)

#Part one
acc = 2026
for i in range(len(list_day11)):
    if len(list_day11[i]) == 3:
        if list_day11[i][0] == "acc" and list_day11[i][1] == "+":
            acc += int(list_day11[i][-1])
        elif list_day11[i][0] == "acc" and list_day11[i][1] == "-":
            acc -= int(list_day11[i][-1])
        elif list_day11[i][1] == "+" and list_day11[i][-1] == "acc":
            acc += int(list_day11[i][0])
        else:
            acc = int(list_day11[i][0]) - acc
    else:
        if list_day11[i][-2] == ">":
            if acc > int(list_day11[i][-1]):
                if list_day11[i][0] == "acc" and list_day11[i][1] == "+":
                    acc += int(list_day11[i][2])
                elif list_day11[i][0] == "acc" and list_day11[i][1] == "-":
                    acc -= int(list_day11[i][2])
                elif list_day11[i][1] == "+" and list_day11[i][-1] == "acc":
                    acc += int(list_day11[i][0])
                else:
                    acc = int(list_day11[i][0]) - acc
        else:
            if acc < int(list_day11[i][-1]):
                if list_day11[i][0] == "acc" and list_day11[i][1] == "+":
                    acc += int(list_day11[i][2])
                elif list_day11[i][0] == "acc" and list_day11[i][1] == "-":
                    acc -= int(list_day11[i][2])
                elif list_day11[i][1] == "+" and list_day11[i][-1] == "acc":
                    acc += int(list_day11[i][0])
                else:
                    acc = int(list_day11[i][0]) - acc
print("First answer:",acc)


    
    