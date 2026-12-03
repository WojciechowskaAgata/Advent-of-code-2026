list_day3 = []
with open("day3.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day3.append(line.strip())


#PART ONE
squares = 0
for i in range(len(list_day3)-1):
    for j in range(len(list_day3[i])-1):
        if list_day3[i][j] == "#":
            dots = 0
            while (j+dots+1 < len(list_day3[0]) and i+dots+1 < len(list_day3)):
                if list_day3[i][j+dots+1] == "#":
                    if (list_day3[i+dots+1][j] == "#" and list_day3[i+dots+1][j+dots+1] == "#"):
                        squares +=1
                dots +=1
            
print("First answer:",squares)


#PART TWO
squares2 = 0
for i in range(len(list_day3)-1):
    for j in range(len(list_day3[i])-1):
        if list_day3[i][j] == "#":
            dots = 0
            while (j+dots+1 < len(list_day3[0]) and i+dots+1 < len(list_day3)):
                if list_day3[i][j+dots+1] == "#":
                    if (list_day3[i+dots+1][j] == "#" and list_day3[i+dots+1][j+dots+1] == "#"):
                        squares2 +=1
                dots +=1
            dots2 = 0 
            while (i+dots2+1 < len(list_day3) and j+dots2+1 < len(list_day3[0]) and j-dots2-1>=0 and i+dots2+dots2+2 <len(list_day3)):
                if (list_day3[i+dots2+1][j-dots2-1] == "#" and list_day3[i+dots2+1][j+dots2+1] == "#"):
                    if list_day3[i+dots2+dots2+2][j] == "#":
                        squares2 +=1
                dots2 +=1

            dots3 = 1
            while (i + dots3 < len(list_day3)):
                k = 1
                while (j + k < len(list_day3[0])):
                    if (k != dots3 and list_day3[i+dots3][j+k] == "#"):
                        x3, y3 = i + k, j - dots3
                        x4, y4 = i + dots3 + k, j + k - dots3
                        if (0 <=x3 < len(list_day3) and 0 <= y3 <len(list_day3[0]) and 0 <= x4 < len(list_day3) and 0 <= y4 < len(list_day3[0])):
                            if list_day3[x3][y3] == "#" and list_day3[x4][y4] == "#":
                                squares2 += 1
                    k += 1
                dots3 += 1
print("Second answer:",squares2)