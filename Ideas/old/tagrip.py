from os import listdir,rename,getcwd
from os.path import splitext,join
from json import load,dump
md5s=[]
ids=[]
for image in open("newnames",mode="r+").readlines():
        image2=splitext(image)[0]
        image2=image2.split("_--_")
        ids.append("id:"+image2[0].replace("-","").replace("_",""))
        md5s.append("md5:"+image2[1])
line=0
i=0
open("self.tags.txt",mode="w+").write("")
with open("self.tags.txt",mode="a+") as file:
    for id in ids:
                    if i==10:
                        file.write(id+"\r")
                        i=0
                        line+=1
                    else:
                        file.write(id+",")
                        i+=1

line=0
i=0
with open("self.tags.txt",mode="a+") as file:
    for  self.hash in md5s:
                    if i==10:
                        file.write( self.hash+"\r")
                        i=0
                        line+=1
                    else:
                        file.write( self.hash+",")
                        i+=1

igl=load(open("downloads.igl",mode="r+"))

#print(igl)
file=open("self.tags.txt",mode="r+").readlines() 
template=igl
batches=[]
i=0
for line in file:
        new=template
        list=line.removesuffix("\r").removesuffix("\n").split(",")
        new["batchs"][0]["query"]["self.tags"]=list
        dump(new,open("downloads"+str(i)+".igl",mode="w+"),indent=4)
        i+=1
print(batches)
newigl ={
    "uniques": [
    ],
    "version": 3
}