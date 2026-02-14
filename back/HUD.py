from sys import flags
from Tools import ratio,ABCD,center,hashgen, within

class Boxes():
    #ring 1
    def __init__(self,cfg,renderer):
        self.cfg=cfg
        self.renderer=renderer
        self.screen=self.cfg.screen
        
        self.cfg.rt["xbit"]=int(self.screen.width/self.cfg.lc["numcolumns"])
        self.cfg.rt["ybit"]=int(self.screen.height/self.cfg.lc["numrows"])
        self.cfg.rt["xy"]=[int(self.cfg.lc["numcolumns"]/2),int(self.cfg.lc["numrows"]/2)]
        self.cfg.rt["yborder"]=self.cfg.screen.height-self.cfg.rt["ybit"]*self.cfg.lc["yborder"]
        self.cfg.rt["xborder"]=self.cfg.screen.width-self.cfg.rt["xbit"]*self.cfg.lc["xborder"]
        self.cfg.rt["grid"]=[[],[]]
        self.color=(125,125,155)
        self.selectedChroma=(0,0,55)
        
        
        
        self.cfg.rt["selector"]=0
        for _ in range(self.cfg.lc["numcolumns"]):
            self.cfg.rt["grid"][0].append(_*self.cfg.rt["xbit"])
        for __ in range(self.cfg.lc["numrows"]):                               
            self.cfg.rt["grid"][1].append(__*self.cfg.rt["ybit"])
        #print(self.cfg.rt["grid"])
            #self.cfg.rt["grid"][_].append([[Rect(self.cfg.rt["columns"]*_,self.cfg.rt["rows"]*__,self.cfg.rt["columns"],self.cfg.rt["rows"]),None,None]])
        #(c)onstant
        #(C)enter
        #(M)iddle
        #(s)tatic
        #(o)verwite
        #(F)ill


    def Element(self,meta={"left":1,"top":1,"blit":None,"flags":[]}):   
        #centering script
        if "C" in meta["flags"]:meta["left"]=int(len(self.cfg.rt["grid"][0])/2-int(meta["blit"][0].width/2/self.cfg.rt["xbit"]))+meta["left"]
        else:meta["left"]=meta["left"]
        meta["left"]=self.cfg.rt["grid"][0][meta["left"]]
        #middling script
        if "M" in meta["flags"]:meta["top"]=int(len(self.cfg.rt["grid"][1])/2)+meta["top"]
        else:meta["top"]=meta["top"]
        meta["top"]=self.cfg.rt["grid"][1][meta["top"]]

        if meta["blit"]==None:self.cfg.rt["schedule"].append(meta["hash"])
        self.cfg.rt["meta"][meta["hash"]]=meta
        return meta["hash"]

    def Box(self,key,left,top,width,height,color="white",thickness=1,flags="see script notes",action=""):
        unique=f"b_{key}"
        width*=self.cfg.rt["xbit"]
        height*=self.cfg.rt["ybit"]
        flags=list(flags)

        return self.Element({"blit":None,"left":left,"top":top,"width":width,"height":height,"color":color,"girth":thickness,"hash":unique,"flags":flags,"action":action})




    def Image(self,key,image,left,top,scale=1,center=False,middle=False,flags=[],action=""):
        if image==None:blit=key
        else: blit=image
        unique=f"i_{key}";flags=list(flags)
        meta={"data":blit,"blit":None,"scale":1,"left":left,"top":top,"center":center,"middle":middle,"hash":unique,"flags":[],"action":action}
        return self.Element(meta)


    def Text(self,key,text,left=1,top=1,size=1,font=None,color="white",flags=[],wrap=1,action=""):
        unique=f"t_{key}";flags=list(flags)
        return self.Element({"data":text,"left":left,"top":top,"blit":None,"size":size,"color":color,"hash":unique,"flags":[],"wrap":int(self.cfg.rt["xbit"]*wrap),"action":action})
    
    def Button(self,key,left=1,top=2,right=4,bottom=4,text="Lorem Ipsum",size=0.5,font=None,flags=["edit","enter","static"],action="",color=None):
        if color==None:color="white"
        self.Box(key,left,top,right,bottom,color,flags=flags,action=action)
        box=self.Text(text,key,left,top,size,font,color,flags=flags)


    def Update(self):
        if self.cfg.rt["selector"]>=len(self.cfg.rt["meta"]):self.cfg.rt["selector"]=0
        if self.cfg.rt["selector"]<0:self.cfg.rt["selector"]=0
        for item in self.cfg.rt["meta"].keys():
            data=self.cfg.rt["meta"][item]
            if data["blit"]!=None and within(self.cfg.rt["mXY"],data["rect"]):data["within"]=True
            else:data["within"]=False
            self.cfg.rt["selector"]=list(self.cfg.rt["meta"].keys()).index(data["hash"])

            if self.cfg.Action("rclick") and self.cfg.rt["released"] and "edit" in data["flags"]:
                
                self.cfg.rt["released"]=False
                self.cfg.rt["writing"]=True
                
            elif self.cfg.Action("lclick"):
                if data["action"]!="":self.cfg.Action(data["action"])
                self.cfg.Action("enter",True)
                self.cfg.Action(data["data"],True)
                self.cfg.rt["released"]=False
                
            else:color=self.selectedChroma;self.cfg.rt["released"]=True         

    def Input(self): 
        if self.cfg.Action("right"):self.cfg.rt["selector"]+=1
        if self.cfg.Action("left"):self.cfg.rt["selector"]-=1
        #if self.cfg.Action("enter"):self.cfg.Action("write",True); self.cfg.rt["text"]=""
        if self.cfg.Action("backspace"):self.cfg.rt["text"]=self.cfg.rt["text"][:-1]
        if self.cfg.Action("cycl"):self.cycleGrid()   
