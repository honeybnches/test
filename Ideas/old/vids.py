import os
os.makedirs("!0vids",exist_ok=True)

blacklist=["!0edit","!0pass","!0change","!0fail","!0vids","!0gif"]
for x,y,z in os.walk(os.getcwd()):
    for a in x:
            for c in z:
                if c.endswith(("mp4","webm",".gif")) and not any(item in x.split("\\") for item in blacklist):
                    os.makedirs(os.path.join(os.getcwd(),"!0vids",x.split("\\")[-1]),exist_ok=True)
                    try:
                        os.rename(os.path.join(x,c),os.path.join(os.getcwd(),"!0vids",x.split("\\")[-1],c))
                    except:print(c)