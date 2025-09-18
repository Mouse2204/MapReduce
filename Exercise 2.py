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
        total = sum(value)
        count = len(value)
        emit(key, (total, count))
class Reduce:
    def Reducer(key, value):
        total = 0
        total_count = 0
        for temp, count in value:
            total+=temp
            total_count+=count
        if total_count:
            avg_temp = total/(total_count)
        else:
            avg_temp = 0
        emit(key, avg_temp)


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
    total_temp = sum(temps)
    count = len(temps)
    combiner_output[year].append((total_temp, count))
    emit(year, (total_temp, count))

reducer_output = defaultdict(list)

print("\n--- Reducer Output ---")
for year, temps in combiner_output.items():
    total_temp =0
    total_count = 0
    for temp_sum, count in temps:
        total_temp+=temp_sum
        total_count+=count
    if total_count:
        avg_temp = total_temp/(total_count)
    else:
        avg_temp = 0
    reducer_output[year].append(avg_temp)
    emit(year, avg_temp)

