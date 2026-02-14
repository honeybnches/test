import os,json,re
ionary={}
rejects={}
suffixes = ["tion","sion","ment","ness","ity","er","or","al","ic","able","ible","ous","ful","less","ive","ent",
"ant","ary","ish","like","ize","ise","ify","ate","en","ly","ward","wise","wise","y","ie","let","ette","ship","_"
"dom","hood","age","ance","ence","ism","ist","ian","graph","logy","phile","phobia","scope","centric","form","type"]
for x in [x for x in os.listdir(os.getcwd()) if x.endswith("list")]:
    y=open(x,"r+").readlines()
    form=str(os.path.splitext(x)[0])
    ionary.setdefault(form,["'"])
    for z in [z for z in y if not z.startswith(" ") and not re.match(r'[0-9]',z)]:
        a=z.split(" ")[0]
        b=ionary[form][-1]
        if (b in a and len(b)> 4 and (a.removeprefix(b) in suffixes or "_" in a)) or (b[0:-3]==a[0:-3] and b[0:-3] in ("ise","ize")):
            rejects.setdefault(b,[])
            rejects[b].append(a)
        elif len(a)>1:
            ionary[form].append(a)
    del ionary[form][0]
ionary["rejects"]=rejects
json.dump(ionary,open("dict.ionary","w+"),indent=4)