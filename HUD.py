from sys import flags
from Tools import ratio,ABCD,center,hashgen, within

class Boxes():
    #ring 1
    def __init__(self,cfg,renderer):None
    def Update(self):None
        #if self.cfg.rt["selector"]>=len(self.cfg.rt["meta"]):self.cfg.rt["selector"]=0
        #if self.cfg.rt["selector"]<0:self.cfg.rt["selector"]=0
        #for item in self.cfg.rt["meta"].keys():
        #    data=self.cfg.rt["meta"][item]
        #    if data["blit"]!=None and within(self.cfg.rt["mXY"],data["rect"]):data["within"]=True
        #    else:data["within"]=False
        #    self.cfg.rt["selector"]=list(self.cfg.rt["meta"].keys()).index(data["hash"])
        #
        #    if self.cfg.Action("rclick") and self.cfg.rt["released"] and "edit" in data["flags"]:
        #        
        #        self.cfg.rt["released"]=False
        #        self.cfg.rt["writing"]=True
        #        
        #    elif self.cfg.Action("lclick"):
        #        if data["action"]!="":self.cfg.Action(data["action"])
        #        self.cfg.Action("enter",True)
        #        self.cfg.Action(data["data"],True)
        #        self.cfg.rt["released"]=False
        #        
        #    else:color=self.selectedChroma;self.cfg.rt["released"]=True         

    def Input(self): None
        #if self.cfg.Action("right"):self.cfg.rt["selector"]+=1
        #if self.cfg.Action("left"):self.cfg.rt["selector"]-=1
        ##if self.cfg.Action("enter"):self.cfg.Action("write",True); self.cfg.rt["text"]=""
        #if self.cfg.Action("backspace"):self.cfg.rt["text"]=self.cfg.rt["text"][:-1]
        #if self.cfg.Action("cycl"):self.cycleGrid()   
