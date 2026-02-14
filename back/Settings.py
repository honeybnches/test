from os import getcwd,makedirs
from json import load, dump
from os.path import exists, join,abspath,dirname
from re import S
import os

class Settings():
    def __init__(self,config="config"):
        
        self.base=dirname(getcwd())
        self.Font=None
        self.cfg=join(self.base,config)


        #resets cfg
        for x in os.listdir(self.cfg):
            if "def" not in x and not x.endswith("def"):
                os.remove(join(self.cfg,x))
        if not exists(self.cfg):makedirs(self.cfg)
        self.screen=None
        self.lc={} #Local Dictionary, PreAssigned Static Variables
        self.rt={} #Runtime Dictionary, Dynamic, constantly allocated Variables

        
    def init(self,*configs):
        for name in configs:
            db=join(self.cfg,name)+".json"
            if not exists(db):
                if exists(db+".def"):
                    default=load(open(db+".def","r+"))
                    self.lc.update(default)
                    dump(default,open(db,"w+"),indent=4)
            else:self.lc.update(load(open(db,"r+")))
            self.Save(db)

        self.dicts={}
        self.bools={}
        self.lists={}
        self.ints={}
        self.lc["outs"]["revs"]="!0recover"
        self.rt["stage"]=0
        self.rt["text"]=""
        self.rt["write"]=[]
        self.rt["actions"]=[]
        self.rt["triggers"]={}
        self.rt["writing"]=False
        self.privacy=False
        self.rt["next"]={
            }

    def Action(self,action,add=False,const=False,ident=False):
        if action in self.rt["actions"]:
            if not const: del self.rt["actions"][self.rt["actions"].index(action)]
            if ident:return action
            return True
        elif add:self.rt["actions"].append(action)
        return False

    def Save(self,name):
        try:
            save={}
            name+=".json"
            for x in load(open(name,"r+")).keys():
                save[x]=self.lc[x]
            dump(save,open(name,"w+",encoding="utf-8"),indent=4)
        except:pass

    

