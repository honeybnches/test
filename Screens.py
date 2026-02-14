from os.path import splitext
import os

from Tools import center

#stage 0 sys init, basics
class Main():
    def __init__(self,cfg,hud):
        self.cfg=cfg
        self.hud=hud
        from os import listdir
        from os.path import isfile,join 
        self.folder=None
        self.id=0
        self.folders=[x for x in listdir(self.cfg.base) if not isfile(join(self.cfg.base,x)) and "!" in x and not "!0" in x]
        self.folderLenth=len(self.folders)
        self.cfg.rt["folder"]=None
        c=1
        for i in self.folders:
           c+=2                
           self.hud.Text(f"box{c}",i,1,c)
    def Input(self):
        if self.cfg.rt["stage"]==0:
            if self.cfg.Action("enter"):
                self.cfg.rt["folder"]=self.cfg.Action(self.cfg.rt["actions"][0],ident=True )
                #self.cfg.rt["meta"][self.cfg.rt["schedule"][self.cfg.rt["selector"]]]["within"]=False
                self.cfg.rt["schedule"]=[]
    def Update(self,ticks):
       
       if self.id >= self.folderLenth or self.id<0:self.id=0
       
       #self.hud.Text(f"{self.cfg.rt["mXY"]}",2,1)
       
       if self.cfg.rt["folder"]!=None:self.cfg.rt["stage"]+=1
                
            

