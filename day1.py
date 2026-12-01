#DAY 1 - ADVENT OF CODE 2026
list_day1 = []
with open("day1.txt") as file:
    lines = file.readlines();
for element in lines:
    list_day1.append(int(element.strip()))
#print(list_day1)

dictionary = {}
for i in range(len(list_day1)):
    if list_day1[i] not in dictionary:
        dictionary[list_day1[i]] = 1
    else:
        dictionary[list_day1[i]] += 1

######## 3 most common
dictionary_copy = dictionary.copy()
top3_keys = []

for i in range(3):
    max_key = None
    max_value = -1
    
    for key, value in dictionary_copy.items():
        if value > max_value:
            max_value = value
            max_key = key
            
    if max_key is not None:
        top3_keys.append(max_key)
        del dictionary_copy[max_key]
#print(top3_keys)

multiply = 1
for i in range(len(top3_keys)):
    multiply *= top3_keys[i]
print("First half:",multiply)

#### 3 least common
dictionary_copy2 = dictionary.copy()
min3_keys = []

for i in range(3):
    min_key = None
    min_value = max(dictionary.values()) + 1 
    
    for key, value in dictionary_copy2.items():
        if value < min_value:
            min_value = value
            min_key = key
            
    if min_key is not None:
        min3_keys.append(min_key)
        del dictionary_copy2[min_key]
#print(min3_keys)

multiply2 = 1
for i in range(len(min3_keys)):
    multiply2 *= min3_keys[i]
print("Second half:",multiply2)