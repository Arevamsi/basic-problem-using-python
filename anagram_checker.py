word1 = input("enter yout word").replace(" ","").lower()
word2 = input("enter yout word").replace(" ","").lower()

if(len(word1) == len(word2)):
    print("Anagram")
else:
    print("Not Anagram")