def  match_word(words):
    ctr = 0
    lst = []
    for word in words:
        if len(word) > 1 and word [0] == [-1]:
            ctr += 1
            lst.append(word)

    print("list of words with first and last characters same \n",lst)        
    return ctr

count = match_word(['abc', 'cfc', 'xyz', 'aba', '1221'])    
print("number of words having first and last characters same:", count)