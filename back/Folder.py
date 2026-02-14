from os.path import join,splitext,getsize,exists
from os import makedirs, walk,listdir,remove,rename
from random import random,shuffle,randint,choice
from json import load, dump
from multiprocessing.pool import ThreadPool as _t
from PIL import Image
class Sort():
        #ring 3, labels, highly obfuscated from bare metal
        def __init__(self,cfg,hud,folder=None):

                self.cfg=cfg
                self.cfg.rt["s"]={}
                self._rt=self.cfg.rt["s"]
                self.hud=hud
                self.cfg=cfg
                if folder==None:
                    self.cfg.rt["s"]["path"]=join(self.cfg.base,self.cfg.rt["folder"])
                    
                else:self.cfg.rt["s"]["path"]=join(self.cfg.base,folder);self.cfg.rt["folder"]=folder
                for _ in self.cfg.lc["presets"]["ids"]:
                    if _ in self.cfg.rt["folder"]:
                        self.cfg.rt["s"]["preset"]=self.cfg.lc["presets"][self.cfg.lc["presets"]["ids"][_]]
                        self.cfg.rt["s"]["filters"]=self.cfg.rt["s"]["preset"]["filters"]
                        self.cfg.rt["s"]["pointer"]=self.cfg.rt["s"]["preset"]["pointer"]
                        self.cfg.rt["s"]["filter"]=self.cfg.rt["s"]["filters"][self.cfg.rt["s"]["pointer"]]
                        self.cfg.rt["s"]["preset"]["many"]=len(self.cfg.rt["s"]["filters"])
                        break

                
                self.cfg.rt["s"]["more"]=True
                self.cfg.rt["s"]["reverse"]=False
                self.cfg.rt["s"]["index"]=0 
                self.cfg.rt["s"]["data"] = {}
                self.cfg.rt["s"]["found"]=[]
                self.cfg.rt["s"]["cached"]=[]

                vals=self.cfg.rt["s"]["filters"].values()
                self.categories={_:"" for _ in vals}
                self.cfg.rt["s"]["lists"]={_:[] for _ in vals}

                for rt,drs,fls in walk(self.cfg.rt["s"]["path"]):
                    for file in fls:
                            if file.endswith((".jpg",".png","jpeg")) and rt.split("\\")[-1][:2] not in ("!1","!0"):
                                folder=rt.split("\\")[-1]
                                key=folder+"\\"+file
                                path=join(rt,file)
                                self.cfg.rt["s"]["data"][key]=self.categories.copy()
                                self.cfg.rt["s"]["data"][key].update({"name":file,"path":path,"folder":folder,
                                                                      "title":file.split(".")[0][:100],
                                                                      "size":int(getsize(path)/8192)})
                                self.cfg.rt["s"]["found"].append(key)
                                
                multi=_t(10)
                multi.imap(self.size_dims,self.cfg.rt["s"]["found"])
                multi.close()
                multi.join()
                self.cfg.rt["s"]["lists"]={_: sorted(self.cfg.rt["s"]["found"],key=lambda x:self.cfg.rt["s"]["data"][x][_],reverse=self.cfg.rt["s"]["reverse"]) for _ in vals}
                self.cfg.rt["outpaths"]={out:join(self.cfg.rt["s"]["path"],self.cfg.lc["outs"][out]) for out in self.cfg.lc["outs"]}

                

                    
        def size_dims(self,file):
                    pixie=Image.open(self.cfg.rt["s"]["data"][file]["path"])
                    self.cfg.rt["s"]["data"][file].update({"image":pixie, "width":pixie.width,"height":pixie.height,"aspect":pixie.width/pixie.height})
                    pixie.close()

                    if self.cfg.rt["s"]["preset"]["identifier"]=="booru":
                        entries=self.cfg.rt["s"]["data"][file]["name"].split(".")[0].split("-+-")
                        if len(entries)>=self.cfg.rt["s"]["preset"]["length"]:
                            for entry in range(self.cfg.rt["s"]["preset"]["length"]):
                                tag=self.cfg.rt["s"]["filters"][str(entry)]
                                self.cfg.rt["s"]["data"][file][tag]=entries[int(entry)]
                                self.cfg.rt["s"]["lists"][tag].append(file)

                    print(file)

                    
        
        def Phase3(self,mx=10):
            for item in self.adjoin:
                path=join(self.cfg.rt["s"]["path"],item);files=[x for x in listdir(path) if x.endswith((".jpg",".png","jpeg"))]
                self.adjoin[item].setdefault("many",0)
                self.adjoin[item].setdefault("to",self.cfg.rt["s"]["next"][item])
                lenth=len(files)          

                if self.adjoin[item]["many"]>mx:
                    self.adjoin[item]["many"]=0;self.adjoin[item]["max"]+=mx*2
                elif lenth>0 and lenth>self.adjoin[item]["max"]:
                    self.adjoin[item]["many"]+=1
                    for i in range(mx):
                            file=choice(files)
                            innen=join(path,file)
                            if exists(innen):
                                    outen=join(self.cfg.rt["s"]["path"],self.adjoin[item]["to"],file)
                                    self.adjoin[item]["files"].setdefault(file,0)
                                    if item==self.cfg.lc["outs"]["no"]:remove(innen)
                                    else:
                                       self.adjoin[item]["files"][file]+=1
                                       rename(innen,outen);self.Scribe(outen);self.done=False;self.Update()
                                       self.Tally(item,-1)
                                    
                            
                dump(self.adjoin,open(join(self.cfg.rt["s"]["path"],"adjoin.json"),"w+"),indent=4)


        def Update(self,limit=None):
            ticks=self.cfg.rt["tick"]
            mem=self.cfg.rt["ram"]
            if limit==None:limit=self.cfg.lc["limit"]

            if int(self.cfg.rt["s"]["pointer"])>=self.cfg.rt["s"]["preset"]["many"]:self.cfg.rt["s"]["filter"]="random"
            else:self.cfg.rt["s"]["filter"]=self.cfg.rt["s"]["filters"][str(self.cfg.rt["s"]["pointer"])]

            if len(self.cfg.rt["s"]["cached"])<limit and mem<self.cfg.lc["mem"] and len(self.cfg.rt["s"]["found"])>0:
                self.Cache()
                self.cfg.rt["s"]["image"]=self.cfg.rt["s"]["data"][self.cfg.rt["s"]["cached"][self.cfg.rt["s"]["index"]]]
                return False
            return True

        def Input(self):
            for out in self.cfg.lc["outs"]:
                if self.cfg.Action(out):self.Cache.Move(self.img,self.cfg.lc["outs"][out])
            if self.cfg.Action("space"):self.cfg.privacy= not self.cfg.privacy
            if self.cfg.Action("prev") and self.img>0:self.img-=1
            elif self.cfg.Action("next") and self.img+1<len(self.cfg.rt["s"]["lists"]["3"]):self.img+=1
            elif self.cfg.Action("L3") :self.cfg.rt["s"]["more"]= not self.cfg.rt["s"]["more"]
            elif self.cfg.Action("tabright"): self.Scan(1)
            elif self.cfg.Action("tableft"):  self.Scan(-1)
            elif self.cfg.Action("flip"):  self.cfg.rt["s"]["lists"]["2"].reverse();self.cfg.rt["s"]["lists"]["3"].reverse()
            elif self.cfg.Action("update"):self.Update(0,self.cfg.lc["limit"])

        def Cache(self):
            item=self.cfg.rt["s"]["found"][self.cfg.rt["s"]["index"]]
            self.cfg.Action("blit",True)
            self.cfg.Action(self.cfg.rt["s"]["data"][item]["path"],True)
            del self.cfg.rt["s"]["found"][self.cfg.rt["s"]["index"]]
            self.cfg.rt["s"]["cached"].append(item)

        def Move(self,index=0,out=None,sub=None):
            
            if out == "!0recover" and len(self.cfg.rt["s"]["lists"]["4"])>0:
                
                file = self.cfg.rt["s"]["data"][self.cfg.rt["s"]["lists"]["4"][-1]]
                
                
                if file["subfolder"]!= None:path0=join(self.cfg.rt["s"]["path"],file["moved"],file["subfolder"],file["name"])
                else:path0=join(self.cfg.rt["s"]["path"],file["moved"],file["name"])
                path1=file["path"]
                self.cfg.rt["s"]["lists"][3].insert(0,self.cfg.rt["s"]["lists"]["4"][-1])
                
                file["moved"]=None
                file["subfolder"]=None
                for _ in self.cfg.rt["s"]["lists"]:
                    self.cfg.rt["s"]["lists"][_].insert(0,self.cfg.rt["s"]["lists"]["4"][-1])
                del self.cfg.rt["s"]["lists"]["4"][-1]
                
            else:
                
                file = self.cfg.rt["s"]["data"][self.cfg.rt["s"]["lists"]["3"][index]]
                path0=file["path"]
                if sub != None:
                    if not sub.startswith("!0"):
                        sub="!0"+sub
                    path1=join(self.cfg.rt["s"]["path"],out,sub)
                    makedirs(path1,exist_ok=True)
                    path1=join(path1,file["name"])
                    file["subfolder"]=sub
                else:path1=join(self.cfg.rt["s"]["path"],out,file["name"])
                file["moved"]=out
                
                self.cfg.rt["s"]["lists"]["4"].append(self.cfg.rt["s"]["lists"]["3"][index])
                
                del self.cfg.rt["s"]["lists"]["3"][index]
                
            
            if exists(path0):
                if exists(path1):rename(path1,join(self.out["!0change"],file["name"]))
                rename(path0,path1)
            else:print(f":::::Move.py::: in moving to {out}, missing file {path0}")
            



        def Scan(self,bump):
            self.cfg.rt["s"]["pointer"]+=bump
            if self.cfg.rt["s"]["pointer"]<0:self.cfg.rt["s"]["pointer"]=0
            if self.cfg.rt["s"]["pointer"]>=len(self.cfg.rt["s"]["preset"]):shuffle(self.cfg.rt["s"]["lists"]["3"])
            else:
                self.cfg.rt["s"]["lists"]["3"]= [x for x in self.cfg.rt["s"]["lists"][self.cfg.rt["s"]["preset"][str(self.cfg.rt["s"]["pointer"])]] if x in self.cfg.rt["s"]["lists"][3]] 
                self.cfg.rt["s"]["lists"]["2"]= self.cfg.rt["s"]["lists"][self.cfg.rt["s"]["preset"][str(self.cfg.rt["s"]["pointer"])]].copy()

        def Draw(self):
            self.hud.Text(str(len(self.cfg.rt["s"]["cached"])),1,5)
            self.hud.Text("title",self.cfg.rt["s"]["image"]["name"],0,1,size=0.5,flags="C")
            if not self.cfg.privacy:self.hud.Image("image",self.cfg.rt["images"][self.cfg.rt["s"]["image"]["path"]][0],0,4,0.5,flags="C")
            self.hud.Text("cached",f"{len(self.cfg.rt["s"]["cached"])} cached",1,3,size=0.5)
            
            if self.cfg.rt["s"]["filter"]=="random":self.hud.Box("random",9,2,size=0.5)
            else:self.hud.Text(f"{self.cfg.rt["s"]["filter"]}: {self.cfg.rt["s"]["image"][self.cfg.rt["s"]["filter"]]}",9,2,size=0.5)
            
            wide=3
            i=0;k=0
            for _ in [[self.cfg.lc["outs"]["favs"],"yellow",None],
            [self.cfg.lc["outs"]["edit"],"purple",None],
            [self.cfg.lc["outs"]["refs"],"gray",None],
            [self.cfg.lc["outs"]["yes"],"blue",None],
            [self.cfg.lc["outs"]["no"],"red",None],
            [self.cfg.lc["outs"]["revs"],"green",None],
            ["outfit","white",None],
            ["chastity","white",None],
            ["creep","white",None],
            ["animal","white",None],
            ["complexion","white",None],
            ["pose","white",None],
            ["comic","white",None]]:
                
                self.hud.Button(f"move{i:02d}",10+k,10+i,1,1,_[0],color=_[1],action=_[2])
                k+=1
                if k>wide:k=0;i+=1



            self.hud.Button("move14",9,19,1,1,action="tableft")
            self.hud.Button("move15",11,19,1,1,action="tabright")
            self.hud.Button("move16",17,15,1,1,"piss",color="yellow")
            self.hud.Button("move17",10,19,1,1,action="flip")
        
        
            #tracker vals

            #image vals

            if self.cfg.rt["s"]["more"]:
               self.hud.Text("cache",f"{len(self.cfg.rt["s"]["cached"])} cached",1,2,size=0.5)
               self.hud.Text("outs1",f"{len(listdir(self.cfg.rt["outpaths"]["yes"]))}  yes",1,4,size=0.5)
               self.hud.Text("outs2",f"{len(listdir(self.cfg.rt["outpaths"]["no"]))}   no",1,6,size=0.5)
               self.hud.Text("outs3",f"{len(listdir(self.cfg.rt["outpaths"]["edit"]))} edit",1,8,size=0.5)
               self.hud.Text("outs4",f"{len(listdir(self.cfg.rt["outpaths"]["favs"]))} favs",1,10,size=0.5)
               self.hud.Text("outs5",f"{len(listdir(self.cfg.rt["outpaths"]["refs"]))} refs",1,12,size=0.5)
            else:
               self.hud.Text("cache",f"{len(self.cfg.rt["s"]["cached"])+len(self.cfg.rt["s"]["found"])} left",1,2,size=0.5)
               self.hud.Text("outs1",f"{(len(listdir(self.cfg.rt["outpaths"]["yes"]))+1)/ self.cfg.lc["limits"]["yes"]["max"]} % yes filled",1,4,size=0.5)
               self.hud.Text("outs2",f"{(len(listdir(self.cfg.rt["outpaths"]["no"]))+1)/  self.cfg.lc["limits"]["no"]["max"]}  % no filled",1,6,size=0.5)
               self.hud.Text("outs3",f"{(len(listdir(self.cfg.rt["outpaths"]["edit"]))+1)/self.cfg.lc["limits"]["edit"]["max"]}% edit filled",1,8,size=0.5)
               self.hud.Text("outs4",f"{(len(listdir(self.cfg.rt["outpaths"]["favs"]))+1)/self.cfg.lc["limits"]["favs"]["max"]}% favs filled",1,10,size=0.5)
               self.hud.Text("outs5",f"{(len(listdir(self.cfg.rt["outpaths"]["refs"]))+1)/self.cfg.lc["limits"]["refs"]["max"]}% refs filled",1,12,size=0.5)
            #Label
        

            #self.Write(str(self.Cache.data["counts"]["cached"])+" cached"+str(self.ram)+" mb/ "+str(self.Cache.data["counts"]["moved"])+" restorable",self.screen,30, (0,self.w/2,-3.5,self.h))
        
            if self.cfg.rt["s"]["reverse"]:self.hud.Text("revscount","reverse sort",1,14)
            else:self.hud.Text("revscount","forward sort",1,14)
