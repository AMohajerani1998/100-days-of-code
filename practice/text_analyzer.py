samples = ["the cat saw the dog. The dog saw the cat!", "Verona is beautiful. Is Verona beautiful in winter? Yes, Verona is beautiful in every season!", "The history of the city is long, and the story of the old bridge is the story of the people who built it.", "Verona is famous for its Roman arena, its narrow streets and the balcony of Juliet. Every year thousands of visitors walk through the old town, take photos in the main square and taste local food. Some visitors stay for a weekend, while others stay for a week. Most of them say the same thing: they want to come back.", "Don't worry; it's a well-known fact that 2 plus 2 equals 4. Isn't it?"]

word_dictionary = {}

def sentence_count(input_str):
    count = 1
    for n in range(len(input_str)):
        if not n == len(input_str) - 1:
            if not input_str[n].isalpha() and not input_str[n].isspace() and input_str[n] == "." and input_str[n + 1].isspace():
                count += 1
    return count

def clean_input(input_str):
    input_str = input_str.lower()
    output_str = ""
    for n in range(len(input_str)):
        if input_str[n].isalpha() or input_str[n].isspace() or (not input_str[n].isalpha and not input_str[n-1].isspace() and not n == len(input_str)-1 and not input_str[n+1].isspace()):
            output_str += input_str[n]
    return output_str

def split_input(input_str):
    clean_str = clean_input(input_str)
    word_list = clean_str.split(" ")
    for word in word_list:
        if word.isdecimal():
            word_list.remove(word)
        if word == "":
            word_list.remove(word)
    return word_list

def word_count(word_list):
    word_dict = []
    words = []
    max_count = []
    for word in word_list:
        count = word_list.count(word)
        word_info = {
            "word": word,
            "count": count
        }
        if word not in words:
            if not len(max_count) == 0:
                for n in max_count:
                    if count >= n:
                        max_count.insert(max_count[max_count.index(n)+1], count)
                        word_dict.insert(max_count[max_count.index(n)+1], word_info)
            else:
                max_count.append(count)
                print(max_count)
                word_dict.append(word_info)
            words.append(word)
    return word_dict

print(word_count(split_input(samples[3])))