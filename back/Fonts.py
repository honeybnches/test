from pygame import font as f,Font


class Default():
    def __init__(self,cfg):
        f.init()
        self.f=Font
        self.lib={}
        
    def font(self,size):
        if size not in self.lib:self.lib[size]=self.f(None, size)
        return self.lib[size]

