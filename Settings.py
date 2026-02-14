from os import getcwd,makedirs
from json import load, dump
from os.path import exists, join,abspath,dirname
from re import S
import os

class Settings():
    def __init__(self,config="config"):
        
        self.base=dirname(getcwd())
        self.configs=join(self.base,config)
        #resets cfg
        self.reset=True
        self.renderer=None
        self.time=None
        
        if self.reset:
            for x in os.listdir(self.configs):
                if "def" not in x and not x.endswith("def"):
                    os.remove(join(self.configs,x))
            del self.reset
        if not exists(self.configs):makedirs(self.configs)
        self.screen=None
        self.lc={} #Local Dictionary, PreAssigned Static Variables
        self.rt={} #Runtime Dictionary, Dynamic, constantly allocated Variables
        self.quit=None
        
    def init(self):
        for name in load(open(join(self.configs,"dev.def"),"r+"))["imports"]:
            db=join(self.configs,name)+".json"
            if not exists(db):
                if exists(db+".def"):
                    default=load(open(db+".def","r+"))
                    self.lc.update(default)
                    dump(default,open(db,"w+"),indent=4)
            else:self.lc.update(load(open(db,"r+")))
            self.Save(db)
        
        self.rt["running"]=True
        self.lc["revs"]="!0recover"
        self.rt["stage"]=0
        self.rt["text"]=""
        self.rt["write"]=[]
        self.rt["actions"]=[]
        self.rt["actionLog"]=[]
        self.rt["triggers"]={}
        self.rt["writing"]=False
        self.rt["privacy"]=False
        self.rt["next"]={}

    def Action(self,action,add=False,const=False,ident=False):
        
        if action in self.rt["actions"]:
            if not const: del self.rt["actions"][self.rt["actions"].index(action)]
            if ident:return action
            self.rt["actionLog"].append(action)
            return True
        elif add:self.rt["actions"].append(action);self.rt["actionLog"].append(action)
        #self.rt["actionLog"].append({action:False})
        return False

    def Save(self,name):
        try:
            save={}
            name+=".json"
            for x in load(open(name,"r+")).keys():
                save[x]=self.lc[x]
            dump(save,open(name,"w+",encoding="utf-8"),indent=4)
        except:pass

    

