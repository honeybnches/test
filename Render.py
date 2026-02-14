
from re import I, S
from sched import scheduler
from pygame import display,transform,Surface,draw,DOUBLEBUF,NOFRAME,SCALED,SRCALPHA,image
import pygame
from Tools import within,center
 

class Scheduler:
    #level 0
    def __init__(self,cfg):
        self.cfg=cfg
        self.cfg.rt.update({"schedule":[]})
        self.cfg.screen = display.set_mode((self.cfg.lc["width"],self.cfg.lc["height"]),NOFRAME | SCALED , vsync=0)
        self.cfg.screen.fill((0, 0, 0))
        display.set_caption(self.cfg.lc["message"])
        self.fonts={}
        self.schedule=[]
        self.cache={}
        self.order=[]
        self.cfg.rt["xbit"]=int(self.cfg.screen.width/self.cfg.lc["numcolumns"])
        self.cfg.rt["ybit"]=int(self.cfg.screen.height/self.cfg.lc["numrows"])
        self.cfg.rt["xy"]=[int(self.cfg.lc["numcolumns"]/2),int(self.cfg.lc["numrows"]/2)]
        self.cfg.rt["yborder"]=self.cfg.screen.height-self.cfg.rt["ybit"]*self.cfg.lc["yborder"]
        self.cfg.rt["xborder"]=self.cfg.screen.width-self.cfg.rt["xbit"]*self.cfg.lc["xborder"]
        self.cfg.rt["selector"]=0
        self.cfg.rt["mXY"]=(0,0)
    def Font(self,size):
        if size not in self.fonts:self.fonts[size]=pygame.Font(None, size)
        return self.fonts[size]
    def Config(self,what):
        if what in self.cfg.rt:return self.cfg.rt[what]
        elif what in self.cfg.rt:return self.cfg.lc[what]

    def text(self, *args, **kwargs):
        return Scheduler.Text(self, *args, **kwargs)
    def image(self, *args, **kwargs):
        return Scheduler.Image(self, *args, **kwargs)
    def box(self, *args, **kwargs):
        return Scheduler.Box(self, *args, **kwargs)

    def button(self, *args, **kwargs):
        return Scheduler.Button(self, *args, **kwargs)
    def Push(self,where,what):
        if self.cache[where]!=what:
            self.cache[where]=what
    def Quit(self):
        if self.cfg.Action("quit") or self.cfg.Action("esc"):
            self.cfg.rt["running"]=False
            pygame.quit()
    def Pull(self,what):
        del self.cache[what]
    class Image:
        def __init__(self,renderer,pollid,path=None,dims=(0,0,1),flags=("bd"),act=None):
            self.renderer=renderer
            self.cfg=self.renderer.cfg
            self.pollid="i_"+pollid
            renderer.schedule.append(self)
            renderer.order.append(self.pollid)
            self.renderer.cache[self.pollid]=path
            
            self.path=path
            self.scale=dims[-1]
            self.flags=flags
            self.dims=dims
            self.Blit()
            self.act=act
            self.Transform()
            self.within=False
            

            self.discrete="d" in flags

        def Blit(self):
            if self.path==None:i=Surface((100,100))
            else:i=self.Cache(self.path)
            blit=[i]
            if "b" in self.flags:
                r=i.width/i.height
                w=self.cfg.rt["xborder"] 
                h=self.cfg.rt["yborder"] 
                width=w
                height = width / r
                if height > h :height = h; width = height * r
                blit[0]=transform.smoothscale(i,(int(round(width/self.cfg.rt["xbit"])*self.cfg.rt["xbit"]),int(round(height/self.cfg.rt["ybit"])*self.cfg.rt["ybit"])))
            if self.scale!=1:blit.append(transform.smoothscale_by(blit[0],self.scale))
            else:blit.append(blit[0])
            self.blit=blit
        def Transform(self,dims=(0,0)):
            if dims!=(0,0): self.dims=dims
            self.dims=list(self.dims)
            x=self.dims[0]
            y=self.dims[1]
            if "C" in self.flags:
                x=center(self.cfg.lc["width"],self.blit[0].width,self.cfg.rt["xbit"])+x
            if "M" in self.flags:
                y=center(self.cfg.lc["height"],self.blit[0].height,self.cfg.rt["ybit"])+y
            self.bounds=(x*self.cfg.rt["xbit"],y*self.cfg.rt["ybit"],self.blit[0].width,self.blit[0].height)

        def Append(self,lst):
            lst.append(self)
        def Poll(self):
            if self.renderer.cache[self.pollid]!=self.path:
                self.path=self.renderer.cache[self.pollid]
                self.Blit();self.Transform()
        def Cache(self,path):
            if path not in self.renderer.cache:
                #print(path)
                self.renderer.cache[path]=image.load(path).convert()
            return self.renderer.cache[path]
        def Push(self,what):
            self.renderer.Push(self.pollid,what)
        

    class Text:
        def __init__(self,renderer,pollid="",text="Lorem Ipsum",color="white",dims=(0,0,1,0.5),act=None,flags=("S")):
            pygame.init()
            self.renderer=renderer
            self.cfg=self.renderer.cfg
            renderer.schedule.append(self)
            
            self.pollid="t_"+pollid
            self.renderer.cache[self.pollid]=text
            renderer.order.append(self.pollid)
            self.font=self.renderer.Font            
            self.text=text
            self.color=color
            self.flags=flags 
            self.dims=dims
            self.act=act
            self.within=False
            self.Blit()
            self.Transform()
        def Blit(self):
            blit0=self.renderer.Font(int(self.dims[3]*self.cfg.rt["ybit"])).render(str(self.text),"S" in self.flags,self.color,wraplength=int(self.cfg.rt["xbit"]*self.dims[2]))
            blit1=self.renderer.Font(int(self.dims[3]*self.cfg.rt["ybit"])).render(">"+str(self.text),"S" in self.flags,"grey",wraplength=int(self.cfg.rt["xbit"]*self.dims[2]))
            self.blit=[blit0,blit1]

        def Transform(self,dims=(0,0)):
            if dims!=(0,0): self.dims=dims
            x=self.dims[0]
            y=self.dims[1]
            if "C" in self.flags:x=center(self.cfg.lc["width"],self.blit[0].width,self.cfg.rt["xbit"])+x
            if "M" in self.flags:y=center(self.cfg.lc["height"],self.blit[0].height,self.cfg.rt["ybit"])+y
            
            
            self.bounds=(x*self.cfg.rt["xbit"],y*self.cfg.rt["ybit"],self.blit[0].width,self.blit[0].height)

        def Poll(self):
            if self.renderer.cache[self.pollid]!=self.text:
                self.text=self.renderer.cache[self.pollid]
                self.Blit();self.Transform()
        def Push(self,what):
            self.renderer.Push(self.pollid,what)


    class Box:
        def __init__(self,renderer,pollid,color="white",dims=(0,0,1,1),girth=1,act=None,flags=("")):
            self.renderer=renderer
            self.cfg=self.renderer.cfg
            renderer.schedule.append(self)
            self.pollid="b_"+pollid

            self.renderer.cache[self.pollid]=dims
            renderer.order.append(self.pollid)

            self.act=act
            
            self.color=color
            self.flags=flags 
            self.girth=girth
            self.dims=dims
            self.within=False
            self.Blit()
            self.Transform()
            
        def Blit(self):
                box=Surface((self.dims[2]*self.cfg.rt["xbit"], self.dims[3]*self.cfg.rt["ybit"]), SRCALPHA)
                blit=[box,box.copy()]
                if "F" in self.flags:blit[0].fill(0,0,0),blit[1].fill(0,0,0)
                draw.rect(blit[0],self.color,blit[0].get_rect(),self.girth)
                draw.rect(blit[1],"grey",blit[1].get_rect(),self.girth)
                self.blit=blit

        def Transform(self,dims=(0,0,1,1)):
            if dims!=(0,0,1,1): self.dims=dims
            x=self.dims[0]
            y=self.dims[1]
            if "C" in self.flags:x=center(self.cfg.lc["width"],self.blit[0].width,self.cfg.rt["xbit"])+x
            if "M" in self.flags:y=center(self.cfg.lc["height"],self.blit[0].height,self.cfg.rt["ybit"])+y
            self.bounds=(x*self.cfg.rt["xbit"],y*self.cfg.rt["ybit"],self.blit[0].width,self.blit[0].height)
        def Poll(self):
            if self.renderer.cache[self.pollid]!=self.dims:
                self.dims=self.renderer.cache[self.pollid]
                self.Blit();self.Transform()
        def Push(self,what):
            self.renderer.Push(self.pollid,what)
    class Button:
        def __init__(self,renderer,pollid,text="Lorem Ipsum",color=("white","white"),dims=(0,0,1,1,1,1),girth=1,action=None,flags=((),())):
            self.renderer=renderer
            self.Text=self.renderer.text(pollid,text,color[0],dims[0:4],action,flags=flags[0])
            self.Box=self.renderer.box(pollid,color[1],dims[0:2]+dims[4:],1,action,flags[1])
    def Update(self):
        for item in self.schedule:
            item.Poll()
            item.within=False
            if within(self.cfg.rt["mXY"],item.bounds):
                item.within=True
                if "b_" in item.pollid:
                    if "t_"+item.pollid[2:] in self.cache:
                        self.schedule[self.order.index("t_"+item.pollid[2:])].within=True
                if self.cfg.Action("lclick") and item.act !=None:
                    print(item.act)
                    self.cfg.Action(item.act,True)
                
                
    def Draw(self):
        self.cfg.screen.fill((20,20,20))
        for item in self.schedule:
            if item.within:
                self.cfg.screen.blit(item.blit[1],(item.bounds[0],item.bounds[1]))
            else:
                self.cfg.screen.blit(item.blit[0],(item.bounds[0],item.bounds[1]))
        
        pygame.display.flip()