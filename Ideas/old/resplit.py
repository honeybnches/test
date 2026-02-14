from os import listdir,rename,getcwd
from os.path import splitext,join
from json import load,dump
baseImg=listdir()
renameImg={}
def merge(text):
    return join(getcwd(),text)
i=0

for image in open("newnames",mode="r+").readlines():
        image2=splitext(image)[0]
        for name in baseImg:
            name2=splitext(name)[0]
            if image2.split("_--_")[-2] in name2:
                if image2.split("_--_")[-1] in name2:
                    print("found "+ image.split("_--_")[-1]+" in "+ name)
                    print("=========================================================")
                    if name[0:50] not in renameImg:
                        renameImg[name[0:50]]=(name,image)
with open("renames",mode="w+") as rens:
    dump(renameImg,rens)
with open("renames",mode="r+") as rens:
    images=load(rens)
    try:
        for image in images:rename(merge(images[image][0]),merge("new"+images[image][1].replace("\n","")))
    except:pass
