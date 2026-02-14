import json,random

numwords=1
words=json.load(open("dict.ionary","r+"))
wordList={}
wLimit=8
i=0
go=""
def getWords():
    for a in list(words.keys())[0:-1]:
        #print(a)
        wordList.setdefault(a,"")
        for x in range(numwords):
            lim=10
            while lim>8:
                item=random.choice(words[a])
                lim=len(item)
            wordList[a]+=f", {str(item)}"
        wordList[a]=wordList[a][2:]
    for x in wordList:
        print(f"{x}: {wordList[x]}")

while go == "":
    getWords()
    wordList={}
    go=input("press enter to continue")