list_day8 = []
with open("day8.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day8.append(line.split())

#Part one
seed = list_day8[0][-1]
password_start = int(list_day8[1][-1])
password_length = int(list_day8[-1][-1])

step = 1
while len(seed) < (password_length + password_start):
    seed += seed[step-1:step+(step-1)][::-1]
    step +=1
print("First answer:",seed[password_start-1:password_start-1+password_length])

