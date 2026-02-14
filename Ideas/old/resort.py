import os
from os.path import splitext
to=1
fro=6
for item in [x for x in os.listdir() if x.endswith((".png",".jpg",".jpeg",".gif"))]:
    item=splitext(item)
    ext=item[-1]
    name1=item[0]
    slices=name1.split("_--_")
    old=slices[to]
    new=slices[to+1]
    del slices[to]
    del slices[to]
    slices.insert(fro,old)
    slices.insert(fro,new)
    name2=None
    for x in slices:
        if name2==None:
            name2=x
        else: name2=name2+"_--_"+x
    name1=name1+ext
    name2=name2+ext
    with open("!renamed",mode="a+") as file:
        file.write("["+name1+","+name2+"]\r")
    os.rename(name1,name2)
    print(name1)
    print(name2)
    print("======================================================")