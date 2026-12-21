samples = ["the cat saw the dog. The dog saw the cat!", "Verona is beautiful. Is Verona beautiful in winter? Yes, Verona is beautiful in every season!", "The history of the city is long, and the story of the old bridge is the story of the people who built it.", "Verona is famous for its Roman arena, its narrow streets and the balcony of Juliet. Every year thousands of visitors walk through the old town, take photos in the main square and taste local food. Some visitors stay for a weekend, while others stay for a week. Most of them say the same thing: they want to come back.", "Don't worry; it's a well-known fact that 2 plus 2 equals 4. Isn't it?", "   many     spaces    here   !!! hello! "]

word_dictionary = {}

def sentence_count(input_str):
    count = 0
    for n in range(len(input_str)):
        letter = input_str[n]
        if  not n == len(input_str)-1 and letter == " " and input_str[n+1] == " ":
            letter = ""
        if (not letter.isalpha() and not letter.isspace() and (letter == "." or letter == "!" or letter == "?") and input_str[n + 1].isspace()) or (n == len(input_str) and (letter == "." or letter == "!" or letter == "?") and input_str[n + 1].isspace()):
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

def word_count(word_list):
    word_dict = []
    words = []
    word_counts = []
    limit = 0
    redo = True
    for word in word_list:
        count = word_list.count(word)
        word_info = {
            "word": word,
            "count": count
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
                    if count < min(word_counts):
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

print(sentence_count(samples[5]))