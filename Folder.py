from os.path import join,splitext,getsize,exists
from os import makedirs, walk,listdir,remove,rename
from random import random,shuffle,randint,choice
from json import load, dump
from multiprocessing.pool import ThreadPool as _t
from PIL import Image
class Sort():
        #ring 3, labels, highly obfuscated from bare metal
        def __init__(self,cfg,folder=None):
                self.cfg=cfg
                if folder==None:self.cfg.rt["s_path"]=join(self.cfg.base,self.cfg.rt["folder"])
                    
                else:self.cfg.rt["s_path"]=join(self.cfg.base,folder);self.cfg.rt["folder"]=folder

                for _ in self.cfg.lc["p"]["ids"]:
                    if _ in self.cfg.rt["folder"]:
                        self.cfg.rt["s_preset"]=self.cfg.lc["p"][self.cfg.lc["p"]["ids"][_]]
                        self.cfg.rt["s_filters"]=self.cfg.rt["s_preset"]["filters"]
                        self.cfg.rt["s_pointer"]=int(self.cfg.rt["s_preset"]["pointer"])
                        self.cfg.rt["s_filter"]=self.cfg.rt["s_filters"][str(self.cfg.rt["s_pointer"])]
                        self.cfg.rt["s_preset"]["many"]=len(self.cfg.rt["s_filters"])
                        break

                self.Moves=[]
                self.cfg.rt.update({"s_reverse":True,"s_index":0,"s_search":"","s_data":{},"s_found":[],"s_cached":[],"s_moved":[]})

                vals=self.cfg.rt["s_filters"].values()
                self.categories={_:"" for _ in vals}
                self.cfg.rt["s_lists"]={_:[] for _ in vals}
                
                for rt,drs,fls in walk(self.cfg.rt["s_path"]):
                    for file in fls:
                            if file.endswith((".jpg",".png","jpeg")) and rt.split("\\")[-1][:2] not in ("!1","!0"):
                                folder=rt.split("\\")[-1]
                                key=folder+"\\"+file
                                path=join(rt,file)
                                self.cfg.rt["s_data"][key]=self.categories.copy()
                                self.cfg.rt["s_data"][key].update({"key":key,"name":file,"path":path,"folder":folder,"title":file.split(".")[0][:100],"to":None,"size":int(getsize(path)/8192)})
                                self.cfg.rt["s_found"].append(key)
                
                    
                self.counts={}
                multi=_t(10)
                multi.imap(self.size_dims,self.cfg.rt["s_found"])
                multi.close()
                multi.join()
                
                self.cfg.rt["s_lists"]={_: sorted(self.cfg.rt["s_found"],key=lambda x:self.counts[str(self.cfg.rt["s_data"][x][_])],reverse=self.cfg.rt["s_reverse"]) for _ in vals}
                self.cfg.rt["s_found"]=self.cfg.rt["s_lists"]["artist"]
                self.init()

                

        def init(self):
                self.filter=self.cfg.renderer.text("filter","None",dims=(9,2,1,0.5))
                
                wide=3
                reg=0;dY=0
                keys=list(self.cfg.lc["buttons"]["sort"].keys())
                for i in range(0, len(keys), 5):
                    for dX in range(5):
                        if reg>=len(keys):break
                        nom=keys[reg]
                        data=self.cfg.lc["buttons"]["sort"][nom]
                        if "dims" not in data:dims=(15+dX,10+dY,1,0.5,1,1)
                        if "action" in data:action=data["action"]
                        else:action=nom
                        #if data["color"] =="white":data["color"]=(randint(50,100),randint(50,100),randint(50,100))
                        data["color"]=(data["color"],data["color"])
                        self.cfg.renderer.button(f"move{reg:02d}",nom,data["color"],dims,1,action)
                        self.Moves.append(action)
                        print(data)
                        reg+=1
                    dY+=1
                self.trackers={};t=1
                
                for out in self.cfg.lc["outs"]:
                    self.cfg.lc["outs"][out]["path"]=join(self.cfg.rt["s_path"],self.cfg.lc["outs"][out]["in"])
                    self.cfg.lc["outs"][out]["count"]=len([f for r, _, fs in walk(self.cfg.lc["outs"][out]["path"]) for f in fs])
                    self.trackers[out]=self.cfg.renderer.text(out+"count",self.cfg.lc["outs"][out]["count"],dims=(0,2+t,2,0.5))
                    t+=1
                self.cached=self.trackers[out]=self.cfg.renderer.text("cachecount",f"{len(self.cfg.rt["s_cached"])} in cache",dims=(0,2+t,2,0.5))
                self.remaining=self.trackers[out]=self.cfg.renderer.text("remcounr",f"",dims=(0,3+t,2,0.5))
                self.title=self.cfg.renderer.text("title",None,dims=(0,1,20,0.5),flags="C")
                self.image=self.cfg.renderer.image("image",None,dims=(-1,2,1),flags="bC")
                self.filter=self.cfg.renderer.text("filter",None,dims=(18,8,3,1),flags="")
                self.filterSub=self.cfg.renderer.text("filterSub",None,dims=(18,9,3,0.5),flags="")
                if self.cfg.rt["s_reverse"]:self.cfg.renderer.text("revscount","reverse sort",dims=(1,14,1,0.5))
                else:self.cfg.renderer.text("revscount","forward sort",dims=(1,14,1,0.5))
                self.Scan(0)

                    
        def size_dims(self,file):
            try:
                    pixie=Image.open(self.cfg.rt["s_data"][file]["path"])
                    self.cfg.rt["s_data"][file].update({"width":pixie.width,"height":pixie.height,"aspect":pixie.width/pixie.height,"pixels":round(pixie.width*pixie.height/1000)*1000})
                    pixie.close()


                    if self.cfg.rt["s_preset"]["identifier"]=="booru":
                        entries=self.cfg.rt["s_data"][file]["name"].split(".")[0].split("-+-")
                        if len(entries)>=self.cfg.rt["s_preset"]["length"]:
                            for entry in range(self.cfg.rt["s_preset"]["length"]):
                                tag=self.cfg.rt["s_filters"][str(entry)]
                                self.cfg.rt["s_data"][file][tag]=entries[int(entry)]
                                self.cfg.rt["s_lists"][tag].append(file)
                        else:
                            del self.cfg.rt["s_found"][self.cfg.rt["s_found"].index(file)]
                            rename(self.cfg.rt["s_data"][file]["path"],join(self.cfg.rt["s_path"],"!0change",self.cfg.rt["s_data"][file]["name"]))
                    for _ in list(self.cfg.rt["s_data"][file].keys()):
                        peg=str(self.cfg.rt["s_data"][file][_])
                        self.counts.setdefault(peg,0)
                        self.counts[peg]+=1
                    #print(file)
            except Exception as e:
                print(f"size_dims:::::{file}:::::{e}")
                if file in self.cfg.rt["s_found"]:del self.cfg.rt["s_found"][self.cfg.rt["s_found"].index(file)]
                if file in self.cfg.rt["s_cached"]:del self.cfg.rt["s_cached"][self.cfg.rt["s_cached"].index(file)]
        def Input(self):
            for out in self.cfg.lc["outs"]:
                if self.cfg.Action(out):self.Move(out)
            
            if self.cfg.Action("revs"):self.Move(self.cfg.lc["revs"])
            if self.cfg.Action("prev") and self.img>0:self.img-=1
            elif self.cfg.Action("next") and self.img+1<len(self.cfg.rt["s_lists"]["3"]):self.img+=1
            elif self.cfg.Action("L3") :self.cfg.rt["s_more"]= not self.cfg.rt["s_more"]
            elif self.cfg.Action("tabright"): self.Scan(1)
            elif self.cfg.Action("tableft"):  self.Scan(-1)
            elif self.cfg.Action("flip"):  self.cfg.rt["s_found"].reverse();self.cfg.rt["s_cached"].reverse()
            elif self.cfg.Action("update"):self.Update(0,self.cfg.lc["limit"])
            for _ in self.Moves:
                if self.cfg.Action(_):self.Move("yes",_)

        def Update(self):
            if len(self.cfg.rt["s_cached"])==0 and len(self.cfg.rt["s_found"])==0:self.cfg.renderer.Quit()
            else:
                if ( len(self.cfg.rt["s_cached"])<self.cfg.lc["limit"] or (self.cfg.rt["ram"]<self.cfg.lc["memlimit"] and self.cfg.rt["tick"]%200==0 ) )and len(self.cfg.rt["s_found"])>0  :self.Cache()
            
            
            
                self.cfg.rt["s_image"]=self.cfg.rt["s_data"][self.cfg.rt["s_cached"][self.cfg.rt["s_index"]]]
                self.cfg.rt["s_filterSub"]=f"{self.cfg.rt["s_image"][self.cfg.rt["s_filter"]]}"
                self.filter.Push(self.cfg.rt["s_filter"])
                self.cached.Push(f"{len(self.cfg.rt["s_cached"])} in cache")
                self.title.Push(self.cfg.rt["s_image"]["name"])
                self.image.Push(self.cfg.rt["s_image"]["path"])
                self.filterSub.Push(self.cfg.rt["s_filterSub"])
                for out in self.cfg.lc["outs"]:self.trackers[out].Push(f"{self.cfg.lc["outs"][out]["count"]} in {out}")
                self.remaining.Push(f"{len(self.cfg.rt["s_found"]+self.cfg.rt["s_cached"])} remaining")
                self.Clear()
        def Clear(self):
            if  self.cfg.lc["memlimit"]<self.cfg.rt["ram"] and len(self.cfg.rt["s_moved"])>20:
                img=self.cfg.rt["s_moved"][0]
                self.cfg.renderer.Pull(self.cfg.rt["s_data"][self.cfg.rt["s_moved"][0]]["path"])
                del self.cfg.rt["s_data"][self.cfg.rt["s_moved"][0]]
                del self.cfg.rt["s_moved"][0]
        
        def Cache(self):
            
            item=self.cfg.rt["s_found"][0]
            
            self.image.Cache(self.cfg.rt["s_data"][item]["path"])
            del self.cfg.rt["s_found"][self.cfg.rt["s_found"].index(item)]
            self.cfg.rt["s_cached"].append(item)

        def Move(self,Out=None,sub=None):
            path0=None
            out=Out
            if "!0" not in Out:out=self.cfg.lc["outs"][Out]["in"]
            if out == "!0recover":
                if len(self.cfg.rt["s_moved"])>0:
                    file = self.cfg.rt["s_data"][self.cfg.rt["s_moved"][-1]]
                    path0=join(self.cfg.rt["s_path"],file["to"],file["name"])
                    path1=file["path"]
                    print(f"recovering {file["key"]}")
                    self.cfg.rt["s_cached"].insert(0,file["key"])
                    for _ in self.cfg.rt["s_lists"]:self.cfg.rt["s_lists"][_].insert(0,file["key"])
                    del self.cfg.rt["s_moved"][-1]
                
                    self.cfg.lc["outs"][file["Out"]]["count"]-=1
                    del file["Out"]
                    file["to"]=None
            else:
                file = self.cfg.rt["s_data"][self.cfg.rt["s_cached"][self.cfg.rt["s_index"]]]
                path0=file["path"]
                self.cfg.lc["outs"][Out]["count"]+=1
                if sub != None:
                    if not sub.startswith("!0"):sub="!0"+sub
                    out=join(out,sub)
                path1=join(self.cfg.rt["s_path"],out)
                makedirs(path1,exist_ok=True)
                path1=join(path1,file["name"])
                
                
                del self.cfg.rt["s_cached"][self.cfg.rt["s_cached"].index(file["key"])]
                self.cfg.rt["s_moved"].append(file["key"])
                file["to"]=out
                file["Out"]=Out
            if exists(path0):
                if exists(path1):rename(path1,join(self.cfg.rt["path"],"!0change",file["name"]))
                rename(path0,path1)
            else:print(f":::::Move.py::: in moving to {out}, missing file {path0}")
            



        def Scan(self,bump):
            self.cfg.rt["s_pointer"]+=bump
            
            if self.cfg.rt["s_pointer"]<0:self.cfg.rt["s_pointer"]=0
            if self.cfg.rt["s_pointer"]>=self.cfg.rt["s_preset"]["many"]:self.cfg.rt["s_lists"]["random"]=self.cfg.rt["s_cached"].copy();shuffle(self.cfg.rt["s_lists"]["random"]);self.cfg.rt["s_filter"]="random"
            else:self.cfg.rt["s_filter"]=self.cfg.rt["s_filters"][str(self.cfg.rt["s_pointer"])]
            self.cfg.rt["s_cached"]=[x for x in self.cfg.rt["s_lists"][self.cfg.rt["s_filter"]] if x in self.cfg.rt["s_cached"]]
            self.cfg.rt["s_found"]=[x for x in self.cfg.rt["s_lists"][self.cfg.rt["s_filter"]] if x in self.cfg.rt["s_found"]]