#function to check whether first and last letters of a word match
def match_words(words):
    ctr = 0
    lst = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            ctr += 1
            lst.append(word)
            print("list if words with the same first and last letter: ", lst)
            return ctr
count = match_words(["abc", "fuf", "ghg", "lol", "xyz", '123435121'])
print("number of words with matching first and last letters =  ", count)