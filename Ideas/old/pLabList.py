import os
from bs4 import BeautifulSoup as Soup
from bs4 import SoupStrainer as Strain
from requests import get
from multiprocessing.pool import ThreadPool as multi
list = open("plist.txt", encoding="utf-8").readlines()
relist=[]
iter=0
print(len(list))
def titlegrab(link):
    global iter
    iter+=1
    if iter%10==0:print(iter)
    
    if "  |  " not in link:
        title=Soup(get(link).content,features="html5lib").find("title").text
        relist.append(link.replace(("\r"),"").replace(("\n"),"") +"  |  "+title+"\r")
    elif "\r" in link:
        relist.append(link)

multi(20).map(titlegrab,list)

os.system("cls")
print(str(len(relist))+"/"+str(len(list)))

if len(list)==len(relist):
    open("plist.txt", encoding="utf-8", mode="w+")
    for link in relist:
        open("plist.txt", encoding="utf-8", mode="a+").write(link)
else:
    for link in relist:
        open("plist.txt", encoding="utf-8", mode="a+").write(link)
