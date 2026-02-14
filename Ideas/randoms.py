import json,random
from os.path import join
class Words():
    def __init__(self, path):
        self.numwords=1
        self.words=json.load(open(join(path,"dict.ionary"),"r+"))
        self.wordList={}
        self.wLimit=8
        self.i=0
    def get(self):
        wordList={}
        for a in list(self.words.keys())[0:-1]:
            #print(a)
            wordList.setdefault(a,"")
            for x in range(self.numwords):
                lim=10
                while lim>8:
                    item=random.choice(self.words[a])
                    lim=len(item)
                wordList[a]+=f", {str(item)}"
            wordList[a]=wordList[a][2:]
        for x in wordList:
            print(f"{x}: {wordList[x]}")