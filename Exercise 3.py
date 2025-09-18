from collections import defaultdict
def emit(key, value):
    print(f"{key}\t{value}")
 
class Map:   
    def Mapper(key, value):
        words = value.split()
        for word in words:
            length_word = len(word)
            emit(length_word, 1)

class Reduce:
    def Reducer(key, value):
        count = sum(value)
        emit(key, count)

        

input_data = ["This is a test data for the word length distribution problem"]

mapper_output = defaultdict(list)

print("\n--- Mapper Output ---")
for line in input_data:
    words = line.split()
    for word in words:
        length_word = len(word)
        mapper_output[length_word].append(1)
        emit(length_word, 1)


    

reducer_output = defaultdict(int)

print("\n--- Reducer Output ---")
for length, counts in mapper_output.items():
    total_count = sum(counts)
    reducer_output[length] = total_count
    emit(length, total_count)

