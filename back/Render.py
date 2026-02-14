
from re import I
from pygame import *
from Tools import within,center


class Scheduler:
    #level 0
    def __init__(self,cfg):
        self.cfg=cfg
        self.cfg.rt["shapes"]={}
        self.cfg.rt["text"]=""
        self.cfg.rt["images"]={}
        self.cfg.rt["meta"]={}
        self.cfg.rt["schedule"]=[]

    def Image(self,data,scale,borders=False):
        if type(data)==Surface:blit=[data,data]
        else:data=image.load(data).convert()
        blit=[data,data]
        if borders:
            r=data.width/data.height
            w=self.cfg.rt["xborder"] 
            h=self.cfg.rt["yborder"] 
            height = w / r
            if height > h :height = h; width = height * r
            blit[0]=transform.smoothscale(data,(int(round(width/self.cfg.rt["xbit"])*self.cfg.rt["xbit"]),int(round(height/self.cfg.rt["ybit"])*self.cfg.rt["ybit"])))
        
        if scale!=1:blit[1]=transform.smoothscale_by(blit[0],scale)
        return blit

    def Text(self,data,size,flags,color,wrap):
        y=self.cfg.rt["ybit"];x=self.cfg.rt["xbit"]
        blit0=self.cfg.Font.font(int(size*y)).render(str(data),"s" in flags,color,wraplength=self.cfg.rt["xbit"]*wrap)
        blit1=self.cfg.Font.font(int(size*y)).render(">"+str(data),"s" in flags,"grey",wraplength=self.cfg.rt["xbit"]*wrap)
        blit=[blit0,blit1]
        return blit

    def Box(self,hsh,width,height,girth,color,flags):
        
        if hsh not in self.cfg.rt["shapes"]:
            blit=[Surface((width, height), SRCALPHA),Surface((width, height), SRCALPHA)]
            if "f" in flags:blit[0].fill(0,0,0),blit[1].fill(0,0,0)
            draw.rect(blit[0],color,blit[0].get_rect(),girth)
            draw.rect(blit[1],"grey",blit[1].get_rect(),girth)
            self.cfg.rt["shapes"][hsh]=blit
        else:
            blit=self.cfg.rt["shapes"][hsh]
    def Update(self):
        if self.cfg.Action("blit"):
            path=self.cfg.rt["actions"][0]
            if self.cfg.Action(path):
                path=path.split("|")
                if len(path)>1:self.cfg.rt["images"][path[0]]=self.Image(path[0],int(path[1]),"borders" in path[2])
                else:self.cfg.rt["images"][path[0]]=self.Image(path[0],1,False)
        for x in [x for x in self.cfg.rt["meta"].keys() if x in self.cfg.rt["schedule"]]:
            val=x.split("_")[0]
            data=self.cfg.rt["meta"][x]

            if val == "i":data["blit"]=self.Image(data["data"],data["scale"])
            elif val == "t":data["blit"]=self.Text(data["data"],data["size"],data["flags"],data["color"],data["wrap"])  
            elif val == "b":data["blit"]=self.Box(data["hash"],data["width"],data["height"],data["girth"],data["color"],data["flags"])
            
            if data["blit"]!=None and data["hash"] in self.cfg.rt["schedule"]:
                data["rect"]=(data["left"],data["top"],data["blit"][0].width,data["blit"][0].height)
                del self.cfg.rt["schedule"][self.cfg.rt["schedule"].index(data["hash"])]
        #Garbage Cleaner

    def Draw(self):
            for item in self.cfg.rt["meta"].keys():
                    if item not in self.cfg.rt["schedule"]:
                        data=self.cfg.rt["meta"][item]
                        if within(self.cfg.rt["mXY"],data["rect"]) or data["hash"]==list(self.cfg.rt["meta"].keys())[self.cfg.rt["selector"]]:data["within"]=True
                        else:data["within"]=False
                        if "blit" in data:
                            if data["within"]:
                                self.cfg.screen.blit(data["blit"][1],(data["rect"][0],data["rect"][1]))
                            else:
                                self.cfg.screen.blit(data["blit"][0],(data["rect"][0],data["rect"][1]))
                        else:
                            self.cfg.rt["schedule"].append(item)
