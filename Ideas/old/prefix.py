import cv2,os,time
if os.path.exists("renamed"):
    for line in open("renamed","r").readlines()[::-1]:
        line=line.split(",")
        if os.path.exists(line[1][::-1][1:][::-1]):
            os.rename(line[1][::-1][1:][::-1],line[0])
    os.rename("renamed","renamed."+str(time.time()/1000)+".bak")
jeff=[]
for vid in [x for x  in os.listdir() if os.path.isfile(x) and not x.startswith("2_") and x.endswith(".mp4")]:
        name=vid
        print(name)
        vid=cv2.VideoCapture(vid)
        height = vid.get(cv2.CAP_PROP_FRAME_HEIGHT)
        width = vid.get(cv2.CAP_PROP_FRAME_WIDTH)
        bits = vid.get(cv2.CAP_PROP_BITRATE)
        length= int(vid.get(cv2.CAP_PROP_FRAME_COUNT)/vid.get(cv2.CAP_PROP_FPS))
        
        aspect = width/height
        #6000/(1920*1080)*1000*1000=4000
        bitvol=(bits/(height*width)*1000*1000)
        brevity={"1200":"20_","900":"15_","600":"10_","540":"9_","480":"8_","420":"7_","360":"6_","300":"5_","240":"4_","180":"3_","120":"2_","60":"1_","0":"0_"}
        base={"10000":"10_","9000":"9_","8000":"8_","7000":"7_","6000":"6_","5000":"5_","4000":"4_","3000":"3_","2000":"2_","1000":"1_","0":"0_"}
        for item in brevity:
            
            if length>int(item):
                #print(bitvol)
                lastfix=brevity[item]
                break

        for item in base:
            
            if bitvol>int(item):
                #print(bitvol)
                midfix=base[item]
                break
        if aspect<=1:
            prefix="0_"
        else:
            prefix="1_"
        print(name +" to "+prefix+midfix+lastfix+name) 
        jeff.append((name,prefix+midfix+lastfix+name))   
        vid.release()
cv2.destroyAllWindows()
with open("renamed", "a") as log:
    for x in jeff:
        os.rename(x[0],x[1])
        log.write(x[0]+","+x[1]+"\r")            