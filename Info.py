

import pygame,psutil,time
from Tools import ratio
def hwInfo(cfg):
    cfg.lc["threads"] =psutil.cpu_count(logical=True)
    cfg.lc["cores"] = psutil.cpu_count(logical=False)
    cfg.lc["freq"] = psutil.cpu_freq().current
    cfg.lc["mem"] = int(psutil.virtual_memory().total/(1024**2))

def dims(cfg):
    pygame.init()
    cfg.lc["width"]=int(round(pygame.display.Info().current_w/cfg.lc["numcolumns"])*cfg.lc["numcolumns"])
    cfg.lc["height"]=int(round(pygame.display.Info().current_h/cfg.lc["numrows"])*cfg.lc["numrows"])
    cfg.lc["aspect"]=ratio(cfg.lc["width"],cfg.lc["height"])
    pygame.quit()

class Readout():
    def __init__(self,cfg):
        self.cfg=cfg
        self.cfg.time=pygame.time
        self.clock=self.cfg.time.Clock()
        self.process = psutil.Process()
        for _ in ["i_ram","i_tick","i_time","i_fps"]:self.cfg.rt.setdefault(_,0)
        self.tick=self.cfg.renderer.text("tick",f"tick: ","white",(0,0,1,0.33))
        self.ram=self.cfg.renderer.text("ram",f"RAM(MB):","white",(1,0,1,0.33))
        self.fps=self.cfg.renderer.text("fps",f"FPS: ","white",(2,0,1,0.33))
        self.actions=self.cfg.renderer.text("actions",f"","white",(0,19,20,0.33))

    def Events(self):
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                self.cfg.rt["text"]+=event.unicode
    def Update(self):
        self.dt=self.clock.tick(0)
        self.cfg.rt["ram"]=int(self.process.memory_info().rss/1024**2)   
        self.cfg.rt["tick"]=self.cfg.time.get_ticks()
        self.cfg.rt["fps"]=self.clock.get_fps()
        self.ram.Push(f"{self.cfg.rt["ram"]} MB")
        self.tick.Push(f"{self.cfg.rt["tick"]} ms")
        self.actions.Push(f"{self.cfg.rt["actionLog"][-10:]}")
        self.fps.Push(f"FPS:{int(1000.0/self.dt)}")