import math
samples = ["the cat saw the dog. The dog saw the cat!", "Verona is beautiful. Is Verona beautiful in winter? Yes, Verona is beautiful in every season!", "The history of the city is long, and the story of the old bridge is the story of the people who built it.", "Verona is famous for its Roman arena, its narrow streets and the balcony of Juliet. Every year thousands of visitors walk through the old town, take photos in the main square and taste local food. Some visitors stay for a weekend, while others stay for a week. Most of them say the same thing: they want to come back.", "Don't worry; it's a well-known fact that 2 plus 2 equals 4. Isn't it?", "   many     spaces    here   !!! hello! "]

word_dictionary = {}

def sentence_count(input_str):
    count = 0
    for n in range(len(input_str)):
        letter = input_str[n]
        if  not n == len(input_str)-1 and letter == " " and input_str[n+1] == " ":
            letter = ""
        if (not letter.isalpha() and not letter.isspace() and (letter == "." or letter == "!" or letter == "?") and not n+1 == len(input_str) and input_str[n + 1].isspace()) or (n+1 == len(input_str) and (letter == "." or letter == "!" or letter == "?")):
            count += 1
    return count

def clean_input(input_str):
    input_str = input_str.lower()
    output_str = ""
    for n in range(len(input_str)):
        letter = input_str[n]
        if letter.isalpha() or (letter == " " and not n == len(input_str)-1 and not input_str[n+1] == " ") or (not letter.isalpha() and not input_str[n-1].isspace() and not n == len(input_str)-1 and not input_str[n+1].isspace()):
            output_str += letter
    return output_str

def split_input(input_str):
    clean_str = clean_input(input_str)
    word_list = clean_str.split(" ")
    for word in word_list:
        if word == "" or not word.isalpha():
            word_list.remove(word)
    return word_list

def average_word_length(word_list):
    words = len(word_list)
    total_length = 0
    for word in word_list:
        total_length += len(word)
    average_length = round(total_length / words, 2)
    return average_length

def word_count(input_str):
    word_list = split_input(input_str)
    word_dict = []
    words = []
    word_counts = []
    limit = 0
    redo = True
    for word in word_list:
        count = word_list.count(word)
        length = len(word)
        word_info = {
            "word": word,
            "count": count,
            "length": length,
        }
        if word not in words:
            if len(word_counts) == 0:
                word_counts.append(count)
                word_dict.append(word_info)
            else:
                if count in word_counts:
                    for c in range(limit):
                        if word_counts[c] == count and redo:
                            word_dict.insert(word_counts.index(count), word_info)
                            word_counts.insert(word_counts.index(count), count)
                            redo = False
                else:
                    if count < int(min(word_counts)):
                        word_counts.append(count)
                        word_dict.append(word_info)
                    else:
                        for c in range(limit):
                            if count > word_counts[c] and redo:
                                word_dict.insert(word_counts.index(word_counts[c]), word_info)
                                word_counts.insert(word_counts.index(word_counts[c]), count)
                                redo = False
            words.append(word)
            limit = len(word_counts)
            redo = True
    return word_dict

def longest_word(word_dic):
    max_length_word = [{
        "length": 0
    },]
    for word in word_dic:
        max_length = max_length_word[0]["length"]
        if word["length"] > max_length:
            max_length_word.clear()
            max_length_word.append(word)
        if word["length"] == max_length:
            max_length_word.append(word)
    return max_length_word

def unique_words(word_dic):
    unique_word_length = 1
    unique_word_list = []
    for word in word_dic:
        if word["count"] == unique_word_length:
            unique_word_list.append(word)
    if len(unique_word_list) == 0:
        return "There are no unique words in this text."
    return unique_word_list

def show_word_info(word_data):
    if type(word_data) == str:
        print(word_data)
    else:
        # print(f"Word: {word_data[0]["word"]}\n"
        #       f"Count: {word_data[0]["count"]}\n"
        #       f"Length: {word_data[0]["length"]}\n")
        print(word_data)

def word_search(word_dic, phrase, word_list):
    phrase = phrase.lower()
    found_info = []
    previous_words_info = []
    next_words_info = []
    prv_words = []
    nxt_words = []
    found = False
    for word_info in word_dic:
        word = word_info["word"]
        if word == phrase:
            found_info.append(word_info)
            found = True
    if found:
        for n in range(len(word_list)):
            wrd = word_list[n]
            if phrase == wrd:
                prv_words.append(word_list[n-1])
                nxt_words.append(word_list[n+1])
    if len(found_info) == 0:
        return "No result were found"
    else:
        return [found_info, prv_words, nxt_words]

print(sentence_count(samples[1]))
unique = unique_words(word_count(samples[3]))
for w in unique:
    show_word_info(w)
print("----------")
word_d = word_count(samples[3])
show_word_info(word_search(word_d, "VERONA", split_input(samples[3])))