class Main():
    def __init__(self,base,hud,stage,settings):
        self.cfg.rt["stage"]=stage
        self.cfg.rt=settings.data
        self.hud=hud
        from os import listdir
        from os.path import isfile,join 
        self.folder=None
        self.id=0
        self.folders=[x for x in listdir(base) if not isfile(join(base,x)) and "!" in x and not "!0" in x]
        self.folderLenth=len(self.folders)
        self.cfg.rt["folder"]=None
    def Update(self,ticks,action):
            c=2
            if "enter" in action:self.cfg.rt["folder"]=self.folders[self.id]
            elif "left" in action or "decr" in action:self.id-=1 
            elif "right" in action or "incr" in action:self.id+=1 
            if self.id >= self.folderLenth or self.id<0:self.id=0
            for i in self.folders:
                c+=3                               
                self.hud.Text(f"folder{c}",f"{self.folders.index(i)}: {i}",1,c)

            self.hud.Text("enterer",f"enter a folder num: ",1,(c+4))
            self.hud.Text("idchud",self.folders[self.id],14,(c+4))
            if self.cfg.rt["folder"]!=None:self.cfg.rt["stage"]["0"]=False;self.cfg.rt["stage"]["1"]=True
