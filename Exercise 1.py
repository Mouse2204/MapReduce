from collections import defaultdict
def emit(key, value):
    print(f"{key}\t{value}")
 
class Map:   
    def Mapper(key, value):
        year_month, temp=value.split(",")
        year = year_month[:4]
        emit(year, temp)

class Combine:
    def Combiner(key, value):
        max_temp = max(value)
        emit(key, max_temp)
        
class Reduce:
    def Reducer(key, value):
        max_temp = max(value)
        emit(key, max_temp)

input_data = [
    "200707,100",
    "200706,90",
    "200508,85",
    "200607,80",
    "200708,120",
    "200606,115"
]

mapper_output = defaultdict(list)

print("\n--- Mapper Output ---")
for line in input_data:
    year_month, temp = line.split(",")
    year = year_month[:4]
    
    mapper_output[year].append(int(temp))
    emit(year, temp)  

combiner_output = defaultdict(list)

print("\n--- Combiner Output ---")
for year, temps in mapper_output.items():
    max_temp = max(temps)
    combiner_output[year].append(max_temp)
    emit(year, max_temp)

reducer_output = defaultdict(list)

print("\n--- Reducer Output ---")
for year, temps in combiner_output.items():
    max_temp = max(temps)
    reducer_output[year].append(max_temp)
    emit(year, max_temp)