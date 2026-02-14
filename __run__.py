import Ideas.old.R34 as r
from Settings import Settings as _s


class Main:
    def __init__(self):

        self.cfg=_s()
        self.cfg.init()
    def Run(self):
        run=r.r34(self.cfg)
main=Main()
main.Run()