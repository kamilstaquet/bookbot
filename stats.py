def get_book_text(input):
    with open(input, encoding="utf-8") as f:
        file_contents = f.read()
    print (file_contents)

def get_words_count(input):
    with open(input, encoding="utf-8") as f:
        file_contents = f.read()
        words = file_contents.split()
        number_of_words = len(words)
    return (f"Found {number_of_words} total words")

def get_char_count(input):
    result = {}
    with open(input, encoding="utf-8") as f:
        file_contents = f.read().lower()
    count = 0
    for char in file_contents:
        if char in result:
            result[char] += 1
        else:    
            result[char] = 1
    return (result)

def sorted_dictionary(input):
    sorted_dic = []
    for char, num in input.items():
        if char.isalpha() == True:
            sorted_dic.append({"char": char, "num": num})
            sorted_dic.sort(key=get_num, reverse=True)
    return (sorted_dic)

def get_num(item):
    return item["num"]

def print_report(book_path, derp,input):
    print ("============ BOOKBOT ============")
    print (f"Analyzing book found at {book_path}...")
    print ("----------- Word Count ----------")
    print (derp)
    print ("--------- Character Count -------")
    for item in input:
        print (f"{item['char']}: {item['num']}")
    print ("============= END ===============")