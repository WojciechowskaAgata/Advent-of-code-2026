list_day8 = []
with open("day8.txt") as file:
    lines = file.readlines()
for line in lines:
    list_day8.append(line.split())

#Part two
password_start = int(list_day8[1][-1])
password_length = int(list_day8[-1][-1])
seed = list_day8[0][-1]
password_start += 100000000000000
start_lenght = len(seed)

password = ""
for idx_start in range(password_start-1, password_start-1 + password_length):
    idx = idx_start
    while idx >= start_lenght:
        too_small, too_big = 1, 1
        while start_lenght + too_big * (too_big+1) // 2 <= idx:
            too_big *= 2
        while too_small < too_big:
            middle = (too_small + too_big) // 2
            if start_lenght + middle * (middle+1) // 2 <= idx:
                too_small = middle + 1
            else:
                too_big = middle
                
        k = too_small
        length_before_step = start_lenght + (k-1) * k // 2
        pos_in_part = idx - length_before_step
        start = k-1
        end = start + (k-1)
        idx = end - pos_in_part
    password += seed[idx]
print("Second answer:", password)