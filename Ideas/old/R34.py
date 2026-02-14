import queue
import requests as req,xml,os,math
import re,json
from bs4 import BeautifulSoup as soup, SoupStrainer as strain
from urllib import parse
from math import ceil,floor
from Tools import ABCD
from datetime import datetime as dT
from zoneinfo import ZoneInfo as zone
from datetime import timedelta as delta
import calendar
import openpyxl
from openpyxl.styles import PatternFill


class r34:
    def __init__(self,cfg):
        self.cfg=cfg
        self.tags={}
        self.times_={}
        self.cookies=self.cfg.lc["cookies"]
        self.apiKey=self.cfg.lc["apiKey"]
        self.userId=self.cfg.lc["userId"]
        self.url=self.cfg.lc["url"]
        self.cfg.rt["R_data"]={"dates":{},"scores":[],"posts":0,"tags":{}}
        self.params=""
        self.Params()
        self.region="US/Pacific"
        self.limit=1
        self.pages=ceil(int(self.Get(0).find("posts")["count"])/1000)
        print(f"{self.pages} pages")
        self.limit=1000
        self.many=100
        self.Dates()
        self.Fill( )

    def Params(self):
        self.params={
            "tags":{"query":"request string: ","prefix":"&tags=","default":"score%3a>%3d4000"},
            "min":{"query":"score mimumum: ","prefix":"+score%3a>%3d","default":"0"},
            "max":{"query":"score maximum: ","prefix":"+score%3a<%3d","default":"99999"}
            }
        keys=list(self.params.keys())
        cont=True
        for _ in range(len(keys)):
            
            if _ ==0 or self.params[keys[_-1]]["val"]!="":
                _=keys[_]
                if cont: self.params[_]["val"]=input(self.params[_]["query"]) 
                else: self.params[_]["val"]=""
                if self.params[_]["val"] !="":
                    self.params[_]["val"]=self.params[_]["prefix"]+parse.quote(self.params[_]["val"])
                else:self.params[_]["val"]=self.params[_]["prefix"]+self.params[_]["default"];cont=False
        params=""
        for x in keys:params+=self.params[x]["val"]
        self.params=params
        print(self.params)
        
    def Get(self,pid):
        self.xml=soup(req.get(f"{self.cfg.lc["url"]}{self.params}&pid={pid}&limit={self.limit}&api_key={self.cfg.lc["apiKey"]}&user_id={self.cfg.lc["userId"]}",cookies=self.cfg.lc["cookies"]).text,features="xml")
        
        return self.xml


    def flatTime(self,time):
        time=dT.strptime(time,"%a %b %d %H:%M:%S %z %Y").astimezone(zone(self.region))
        step=[[1,24],[15,60],[30,60],[30,60]]

        clock=[time.hour,time.minute,time.second,time.microsecond]
        add=0
        for _ in reversed(range(len(clock))):
            new=round((clock[_]+add)/step[_][0])*step[_][0]
            add=0
            if new>=step[_][1]:new=0;add=1
            clock[_]=new
        if clock[0]==0:time+=delta(days=1);clock=[clock[0],0,0,0]
        time = time.replace(hour=clock[0],minute=clock[1],second=clock[2],microsecond=clock[3])
        return time.strftime("%a %H:%M")


    def Dates(self):
        for day in list(calendar.day_abbr):self.cfg.rt["R_data"]["dates"][day]={f"{str(hrs).zfill(2)}:{mins}":{"tags":[],"count":0,"score":[],"posts":0}   for hrs in range(24) for mins in ["00","15","30","45"] } 
                
    def Fill(self):
        page=0
        for page in range(self.pages):
            print("page "+str(page+1)+ " of "+ str(self.pages))
            self.xml=self.Get(page).find_all("post")
            for item in self.xml:
                time=self.flatTime(item["created_at"]).split(" ")
                self.cfg.rt["R_data"]["dates"][time[0]][time[1]]["tags"]+=item["tags"].replace("  "," ").split(" ")
                for tag in self.cfg.rt["R_data"]["dates"][time[0]][time[1]]["tags"]:    
                    self.cfg.rt["R_data"]["tags"].setdefault(tag,0)
                    self.cfg.rt["R_data"]["tags"][tag]+=1
                self.cfg.rt["R_data"]["dates"][time[0]][time[1]]["count"]+=1
                self.cfg.rt["R_data"]["dates"][time[0]][time[1]]["score"].append(round(int(item["score"])/50)*50)
                self.cfg.rt["R_data"]["scores"].append(round(int(item["score"])/50)*50)
                self.cfg.rt["R_data"]["dates"][time[0]][time[1]]["posts"]+=1
                self.cfg.rt["R_data"]["posts"]+=1
        
            page+=1
        self.cfg.rt["R_data"]["tags"]= dict(sorted(self.cfg.rt["R_data"]["tags"].items(),key= lambda x : self.cfg.rt["R_data"]["tags"][x[0]],reverse=True))
        [print(f"{_}: {self.cfg.rt["R_data"]["tags"][_]}") for _ in list(self.cfg.rt["R_data"]["tags"].keys())[:self.many]]
    def scoreLogic(self):
        self.times=self.cfg.rt["i_data"]["dates"]
        print(self.times)
        for day in self.dates:
            
            
            cell=self.columns[self.column]+str(self.row+1)
            for i in self.cfg.rt["i_data"]["sheets"]:
                self.cfg.rt["i_data"]["sheets"][i][cell]=day
            for time in self.times[day]:

                self.column+=1
                
                if self.column>=26:pre=self.columns[preInt];self.column=0
                cell=pre+self.columns[self.column]+str(self.row+1)
                self.column+=1
                date=self.times[day][time]
                #"average","total","peak","posts","floor","q1","q2","q3","q4"
                if date["count"]>0:
                    date["score"].sort(reverse=True)
                    self.cfg.rt["i_data"]["sheets"]["peak"][cell]=max(date["score"])
                    self.cfg.rt["i_data"]["sheets"]["total"][cell]=sum(date["score"])
                    self.cfg.rt["i_data"]["sheets"]["floor"][cell]=min(date["score"])
                    self.cfg.rt["i_data"]["sheets"]["average"][cell]=floor(self.cfg.rt["i_data"]["sheets"]["total"][cell]/date["count"])
                    self.cfg.rt["i_data"]["sheets"]["skew"][cell]=self.cfg.rt["i_data"]["sheets"]["average"]["Z1"]-self.cfg.rt["i_data"]["sheets"]["average"][cell]
                

                    if date["count"]>=8:
                        quart=floor(date["count"]/4)
                        if quart<1:quart=1
                        date["quart"]=quart
                        date["quartile"]={}
                        quartiles=[(0,quart),(quart+1,quart*2),(quart*2+1,quart*3),(quart*3+1,-1)]
                        #print(quartiles)
                        i=0
                        for i in range(len(quartiles)):
                            chunk=date["score"][quartiles[i][0]:quartiles[i][1]]
                            if chunk==[]:date["quartile"]["q"+str(i+1)]=[0,0,0]
                            else:
                                self.cfg.rt["i_data"]["sheets"]["q"+str(i+1)][cell]=[max(chunk),floor(sum(chunk)/quart),min(chunk)]
                
            self.row+=1
            pre=""
            self.column=0
        del self.cfg.rt["i_data"]["scores"]
    def Input():None
    def Draw():None
    def Update():None
    class Excel:
        def __init__(self,cfg):
            self.sheets=["average","peak","skew","total","floor","q1","q2","q3","q4","posts"]
            self.columns=["ABCDEFGHIJKLM","ABCDEFGHIJKLM"]
            self.row=1
            
            days=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
            hours=[]
            for i in range(24):
                i=str(i).zfill(2)
                for j in(":00",":15",":30",":45"):
                    hours.append(i+j)
            for i in self.sheets:
                for i in["data","xlsx"]:self.cfg.rt["i_data"].setdefault(i,{})
                self.cfg.rt["i_data"].setdefault("times",{})
                self.cfg.rt["i_data"].setdefault("scores",[])
                for day in days:
                    self.cfg.rt["i_data"]["times"].setdefault(day,{})
                    for time in hours:
                        self.cfg.rt["i_data"]["times"][day][time]={"count":0,"score":[],"average":0,"total":0,"peak":0,"posts":0,"floor":0,"quart":0,"skew":0,"min":0,"max":0,"quartile":{"q1":(0,0,0),"q2":(0,0,0),"q3":(0,0,0),"q4":(0,0,0)},"tags":{}}
        def colorCell(self,val,max_,min_, avg_):
        # Normalize around the mean: white = mean, red = min, green = max
            if val != None:
                if val <= avg_:
                    # Red→White side
                    t = (val - min_) / (avg_ - min_ + 1e-9)
                    r = 255
                    g = int(255 * t)
                    b = g
                else:
                    # White→Green side
                    t = (val - avg_) / (max_ - avg_ + 1e-9)
                    g = 255
                    r = int(255 * (1 - t))
                    b = r
                if t < float(0.0001):
                    r=255;g=255;b=255
                if t> float(1.00000000000):
                    r=0;g=255;b=0
                color = f"{r:02X}{g:02X}{b:02X}"

                return PatternFill(start_color=color, end_color=color, fill_type="solid")


        def excelFill(self):
            os.makedirs("excel",exist_ok=True)
            workbook = openpyxl.Workbook()
        
            for sheet in self.cfg.rt["i_data"]["sheets"]:
                workbook.create_sheet(sheet)
                Sheet=workbook.get_sheet_by_name(sheet)
                for tile in self.cfg.rt["i_data"]["sheets"][sheet]:
                    if type(self.cfg.rt["i_data"]["sheets"][sheet][tile])==list:Sheet[tile]=self.cfg.rt["i_data"]["sheets"][sheet][tile][1]
                    else:Sheet[tile]=self.cfg.rt["i_data"]["sheets"][sheet][tile]
            column=1
            row=1
            try:workbook.save('info.xlsx')
            except:input("close the spreadsheet");workbook.save('info.xlsx')