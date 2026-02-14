import pygame 
import os,re
from multiprocessing import Process,Pool
import pygame.display
from pygame.typing import RectLike
from time import sleep
import multiprocessing as mp
from Settings import Settings as S
from os.path import isfile,join
from Tools import ratio
from Folder import Sort
from Info import Readout,dims,hwInfo
#Debugging
import cProfile,pstats,atexit
profiler = cProfile.Profile()
profiler.enable()
from Render import Scheduler
#Initialize Display
import HUD,Screens,Inputs
import Ideas.Screens
#Display Settings
import Fonts
class Game:
    def __init__(self):
        self.cfg=S()
        self.cfg.init("settings","inputs","adjoin","presets")
        self.cfg.rt["running"]=True
        self.running=self.cfg.rt["running"]
        hwInfo(self.cfg)
        dims(self.cfg,ratio)
        self.cfg.screen = pygame.display.set_mode((self.cfg.lc["width"],self.cfg.lc["height"]),pygame.NOFRAME | pygame.SCALED | pygame.DOUBLEBUF, vsync=1)
        self.cfg.screen.fill((0, 0, 0))
        pygame.init()
        self.delta=0;self.tick=0;self.ram=0;self.cfg.lc["verbose"]
        self.cfg.Font=Fonts.Default(self.cfg)
        pygame.display.set_caption("Malboro Ciggarettes")
        self.Queue=Scheduler(self.cfg)
        self.hud=HUD.Boxes(self.cfg,self.Queue)
        self.stats=Readout(self.cfg,self.hud)
        self.mouse=Inputs.Mouse(self.cfg,pygame.mouse)
        self.key=Inputs.Keys(self.cfg,pygame.key)
        self.joy=Inputs.Joystick(self.cfg,pygame.joystick)
        self.sort=Sort(self.cfg,self.hud,"!1r34")
        self.hud.Text("Typelog",self.cfg.rt["text"],1,19,0.75)
        
        
        
    def Events(self):
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                self.cfg.rt["text"]+=event.unicode
            if self.cfg.Action("esc"):
                for folder in [ f for f in os.listdir() if os.path.isdir(f)and len(os.listdir(f))==0 ]:os.removedirs(folder)
                self.running = False
            

    def Inputs(self):
        self.mouse.Input()
        self.key.Input()
        if self.joy.on:self.joy.Input()
        self.hud.Input()
        #self.splash.Input()
        self.hud.Input()
        self.sort.Input()

        

    def Updates(self):
        
        if self.joy.on:self.joy.Update(self.tick)
        #if self.cfg.rt["stage"]==0:self.splash.Update(self.tick)
        self.hud.Update()
        self.stats.Update()
        self.sort.Update(10)
        self.Queue.Update()
    def Draws(self):
        self.sort.Draw()
        
        self.Queue.Draw()

    def Loop(self):
        while self.running:
            
            pygame.event.pump() 
            if self.running:
                
                self.Inputs()
                self.Events()
            if self.running:
                self.Updates()
            if self.running:
                self.cfg.screen.fill((10, 10, 10))
                self.Draws()
                pygame.display.flip()
                pygame.time.Clock().tick(100)
def print_profile_report():
    profiler.disable()
    print("\n=== cProfile Report ===")
    stats = pstats.Stats(profiler).strip_dirs().sort_stats("cumtime")
    stats.print_stats(30)  # Top 30 functions

floop = Game()
floop.Loop()
atexit.register(print_profile_report)
