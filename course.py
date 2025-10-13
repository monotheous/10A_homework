import json
from pprint import pprint

numbers = [1,3,6,9,8,5,1,3,4,5,8]
#         [0,1,2,3,4,5,6,7,8,9,10] index

print(numbers)
print(numbers,sep=',')


print("sorted by list : ",sorted(numbers))
print(f"maximum {max(numbers)} , minimum {min(numbers)}")

#join 
#string str python
print(" , ".join(map(str,numbers)))

fruits = ["apple","cherry","banana"]
print(" | ".join(fruits))

json
print(json.dumps(numbers,indent=9))
