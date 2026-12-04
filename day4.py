list_day4 = []
with open("day4.txt", "r") as file:
    lines = file.readlines()
for line in lines:
    list_day4.append(line.strip())
#print(list_day4)

#barcodes: r (red), o (orange), y (yellow), g (green), b (blue), v (violet)

# part one
instructions_counter = 0
for i in range(len(list_day4)):
    if (list_day4[i].count("?") == len(list_day4[i]) or list_day4[i].count("?") == len(list_day4[i]) - 1):
        instructions_counter +=1
    else:
        for k in range(1, len(list_day4[i]) + 1):
            pattern = ["?"] * k
            match  = True
            for j in range(len(list_day4[i])):
                symbol = list_day4[i][j]
                number_pattern = j % k
                if symbol != "?":
                    if pattern[number_pattern] == "?":
                        pattern[number_pattern] = symbol
                    elif pattern[number_pattern] != symbol:
                        match = False
                        break

            if match:
                instructions_counter += k
                break

print("First answer:",instructions_counter)

# part two
long_barcode = ""
for i in range(len(list_day4)):
    long_barcode += list_day4[i]
#print(long_barcode)
    
instructions_counter2 = 0
for k in range(1, len(long_barcode) + 1):
    pattern = ["?"] * k
    match  = True
    for j in range(len(long_barcode)):
        symbol = long_barcode[j]
        number_pattern = j % k
        if symbol != "?":
            if pattern[number_pattern] == "?":
                pattern[number_pattern] = symbol
            elif pattern[number_pattern] != symbol:
                match = False
                break

    if match:
        instructions_counter2 += k
        break

print("Second answer:",instructions_counter2,"\n")
