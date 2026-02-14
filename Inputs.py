import pygame
blacklist=["030048e66d0400004fc2000000000000"]
keylog=""


class Input():
    def __init__(self,cfg):

        self.cfg=cfg
        self.joy=pygame.joystick()
        self.count = self.joy.get_count()
        self.queue=[[0,0]]
        self.padMode=False

        self.Count()
    
        self.ignore=False
        self.wait=0

        def Count(self):
            self.count = self.joy.get_count()
            if self.count>0 and self.joy.Joystick(0).get_guid() not in blacklist:
                self.joystick = self.joy.Joystick(0)
                self.padMode=True
                print(f"{self.count} Controller(s) Connected")


        def Event(self,event):
            if event.type == pygame.JOYDEVICEADDED:self.joy.Count()
    
            if event.type == pygame.JOYDEVICEREMOVED:self.joy.padMode=False
        def Debug(self,event):
            if self.cfg.verbose:
                for joystick in self.joysticks.values():
                    if event.type==pygame.JOYBUTTONDOWN:
                        for i in range(joystick.get_numbuttons()):
                            k=joystick.get_button(i)
                            if k>=1:print(f"Button{i}: {joystick.get_button(i)}")
                    elif event.type==pygame.JOYAXISMOTION:
                        for i in range(joystick.get_numaxes()):
                            k=joystick.get_axis(i)
                            if (k>0.1 or k<-0.1) and k!=1.0 and k!=-1.0:print(f"Axis{i}: {k}")
                    elif event.type==pygame.JOYHATMOTION:
                        for i in range(joystick.get_numhats()):print(f"Hat{i}: {joystick.get_hat(i)}")

        def joyTilt(self,axis,model="ps5",deadzone=0.1):
            self.cfg.rt["triggers"].setdefault(axis,{"held":False})
            tilt=self.joystick.get_axis(self.cfg.lc[model]["default"][axis])
            if  self.cfg.rt["triggers"][axis]["held"]:
                if "T" in axis and tilt>deadzone*2:None
                elif tilt<-deadzone*2 and tilt>deadzone*2:None
                else:self.cfg.rt["triggers"][axis]["held"]=False
            else:
                self.cfg.rt["triggers"][axis]["held"]=True
                if "T" in axis:
                    if tilt>deadzone:
                        tilt=round(tilt*10)

                        return True
                else: 
                    if tilt<-deadzone:return True 
                    elif tilt>deadzone:return True
            return False


        def joyDown(self,key,model="i_ps5",index=0):
            if index!=0: self.joystick=self.joysticks[index]
            return self.joystick.get_button(self.cfg.lc[model]["default"][key])

        def joyBuzz(self,amt=[0.5,0.5,1000],index=0):
            if index!=0: self.joystick=self.joysticks[index]
            if type(amt[0])==list: 
                for  i in amt:
                    self.queue.append(i)
                    self.queue[0][0]+=i[2]
            else:self.queue.append(amt)
        def Input(self):
            self.timeout=True
            if not self.ignore and self.wait==0:
                self.ignore=True
                for _ in self.cfg.lc["i_joy"]["binds"]["buttons"]:
                    if self.joyDown(_):self.cfg.Action(self.cfg.lc["i_joy"]["binds"][_],True)
                if self.joyTilt("LT"):self.cfg.Action(self.cfg.lc["outs"]["revs"],True);self.ignore=False
                elif self.joyTilt("RT"):self.cfg.Action(self.cfg.lc["outs"]["no"],True);self.ignore=False
                #elif self.Tilt("LSV",deadzone=0.2,value=-0.5):self.counters["yD"]+=self.counters["LSV"];self.counters["LSV"]=0
                #elif self.Tilt("LSH",deadzone=0.2,value=0.5):self.counters["xD"]+=self.counters["LSH"];self.counters["LSH"]=0           
            
                else: self.timeout=False;self.ignore=False

        def Update(self,tick):
            #Input delay logic
            if self.ignore:self.wait=tick+200;self.ignore=False
            if tick>self.wait:self.wait=0

            if self.queue[0][0]>=3000:
                self.queue=self.queue[:1]
                self.queue[0][0]=0
            
            if len(self.queue)>1 and tick>self.queue[0][1]:
                self.queue[0][1]=tick
                self.joystick.rumble(self.queue[1][0],self.queue[1][1],self.queue[1][2]);self.queue[0][0]+=self.queue[1][2];self.queue[0][1]+=self.queue[1][2]
                del self.queue[1]

class Keys():
        def __init__(self,cfg):
            self.cfg=cfg
            self.keys=pygame.key
        def Pressed(self,key):
            return self.press[self.keys.key_code(key)]
        def Held(self,key):
            return self.held[self.keys.key_code(key)]
        def Input(self):
            self.press = self.keys.get_just_pressed()
            self.held= self.keys.get_pressed()
            for _ in self.cfg.lc["i_kb"]["binds"]:
                if self.Pressed(_):self.cfg.Action(self.cfg.lc["i_kb"]["binds"][_],True)

class Mouse():
        def __init__(self,cfg):
            self.cfg=cfg
            self.cfg.rt["mXY"]=(0,0)
            self.xy=()
        def Pressed(self,m):
            return self.press[self.keys.key_code(m)]
        def Held(self,m):
            return self.held[self.keys.key_code(m)]
        def Input(self):
            self.Pressed = pygame.mouse.get_just_pressed()
            self.Held = pygame.mouse.get_pressed()
            self.cfg.rt["mXY"] = pygame.mouse.get_pos()
            for _ in self.cfg.lc["i_m"]["binds"]:
                if self.Pressed[int(_)]:  self.cfg.Action(self.cfg.lc["i_m"]["binds"][_],True)
           