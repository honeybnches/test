

import pygame,psutil,time

def hwInfo(cfg):
    cfg.lc["threads"] =psutil.cpu_count(logical=True)
    cfg.lc["cores"] = psutil.cpu_count(logical=False)
    cfg.lc["freq"] = psutil.cpu_freq().current
    cfg.lc["mem"] = int(psutil.virtual_memory().total/(1024**2))

def dims(cfg,ratio):
    pygame.init()
    cfg.lc["width"]=int(round(pygame.display.Info().current_w/cfg.lc["numcolumns"])*cfg.lc["numcolumns"])
    cfg.lc["height"]=int(round(pygame.display.Info().current_h/cfg.lc["numrows"])*cfg.lc["numrows"])
    cfg.aspect=ratio(cfg.lc["width"],cfg.lc["height"])
    pygame.quit()

class Readout():
    def __init__(self,cfg,hud):
        self.hud=hud
        self.time=pygame.time
        self.clock=self.time.Clock()
        self.real=time.perf_counter()
        self.process = psutil.Process()
        self.cfg=cfg
        for _ in ["ram","tick","time","delta"]:self.cfg.rt.setdefault(_,0)
        self.t0=self.tick=pygame.time.get_ticks()
        self.p0=time.perf_counter()
        self.p1=0
        self.fps=0

    def Update(self):
        self.cfg.rt["ram"]=int(self.process.memory_info().rss/1024**2)   
        self.cfg.rt["tick"]=self.time.get_ticks()-self.t0
        self.ms=(time.perf_counter()-self.p0)*1000
        self.fps=self.clock.get_fps()
        if self.ms==0 or self.ms>=self.p1+5000:self.cfg.rt["delta"]=(self.cfg.rt["tick"]-self.ms);self.p1=self.ms
        self.hud.Text("tickrate",f"tick:{self.cfg.rt["tick"]}",0,0,0.33)
        self.hud.Text("delta",f"delta:{self.cfg.rt["delta"]:.5f}",1,0,0.33)
        self.hud.Text("memtrack",f"RAM:{self.cfg.rt["ram"]} MB",2,0,size=0.33)
        self.hud.Text("frames",f"FPS:{self.fps}",3,0,0.33)

        self.hud.Text("actionlog",f"{self.cfg.rt["actions"]}",1,18)