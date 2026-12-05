list_day5 = []
with open("day5.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day5.append(line.split(" "))
for i in range(len(list_day5[0])):
    list_day5.append(list_day5[0][i])
list_day5.pop(0)
#print(list_day5)

def A(v,x):
    if v == "0":
        return str(x)
    v += str(x)
    return v

def star_A(v,x):
    return str(int(v)*int(x))

def octal(v):
    if v == "0":
        return str(0)
    return oct(int(v)).lstrip("0o")

def divide_A(v,x):
    return str(int(int(v)/int(x)))

def change(v,x,y):
    return v.replace(x,y)

def backspace(v):
    if len(v) == 1:
        return str(0)
    return v[:len(v)-1]

def use_button(v, i, list_5):
    if i == 0 or i == 1:
        r = A(v, list_5[i][1])
    elif i == 2 or i == 8:
        r = change(v, list_5[i][1], list_5[i][4])
    elif i == 3:
        r = divide_A(v, list_5[i][2])
    elif i == 4 or i == 6:
        r = star_A(v, list_5[i][2])
    elif i == 5:
        r = backspace(v)
    else:
        r = octal(v)
        
    rr = int(r)
    if len(str(rr)) > 4:
        return v
    return str(rr)


# PART ONE
result = 0
numbers = []
for i in range(len(list_day5)):
    value_i = "0"
    value_i = use_button(value_i,i,list_day5)
    if value_i not in numbers:
        numbers.append(value_i)
        
    for j in range(len(list_day5)):
        value_j = value_i
        value_j = use_button(value_j,j,list_day5)
        if value_j not in numbers:
            numbers.append(value_j)
            
        for k in range(len(list_day5)):
            value_k = value_j
            value_k = use_button(value_k,k,list_day5)
            if value_k not in numbers:
                numbers.append(value_k)
            
for i in range(len(numbers)):
    result += int(numbers[i])
print("First answer:",result)


# PART TWO
numbers = ["0"]
idx = 0

while idx < len(numbers):
    now = numbers[idx]
    for i in range(len(list_day5)):
        new = use_button(now, i, list_day5)
        if new not in numbers:
            numbers.append(new)
    idx += 1

result = 0
for x in numbers:
    result += int(x)

print("Second answer:", result)

