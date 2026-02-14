from Settings import Settings as _s
from Folder import Sort
from Info import Readout,dims,hwInfo
import cProfile,pstats,atexit
profiler = cProfile.Profile()
profiler.enable()
from Render import Scheduler as _r
from HUD import Boxes
from Inputs import Mouse,Keys
from Ideas.old.R34 import r34
class Game:
    def __init__(self):
        self.cfg=_s()
        self.cfg.init()
        hwInfo(self.cfg)
        dims(self.cfg)
        self.cfg.renderer=_r(self.cfg)
        self.render=self.cfg.renderer
        
        curr="s"#input("(s)ort, (r)34: ")
        self.delta=0;self.tick=0;self.ram=0;self.cfg.lc["verbose"]
        if curr=="s":self.curr=Sort(self.cfg,"!1r34")
        elif curr=="r":self.curr=r34(self.cfg)

        self.mouse=Mouse(self.cfg)
        self.keys=Keys(self.cfg)
        self.info=Readout(self.cfg)
    def Events(self):
        self.info.Events()
    def Inputs(self):
        self.mouse.Input()
        self.keys.Input()
        self.curr.Input()
    def Updates(self):
        self.info.Update()
        self.render.Update()
        self.curr.Update()
    def Draws(self):
        self.render.Draw()
    def Loop(self):
        while self.cfg.rt["running"]:
            
            if self.cfg.rt["running"]:
                self.Inputs()
                self.Events()
            if self.cfg.rt["running"]:
                self.Updates()
            if self.cfg.rt["running"]:
                
                self.Draws()
            self.cfg.renderer.Quit()

def print_profile_report():
    profiler.disable()
    print("\n=== cProfile Report ===")
    stats = pstats.Stats(profiler).strip_dirs().sort_stats("cumtime")
    stats.print_stats(50)  # Top 30 functions

floop = Game()
floop.Loop()
atexit.register(print_profile_report)
