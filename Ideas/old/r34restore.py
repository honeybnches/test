import os,re,bs4,requests,urllib.request,time,json;from os.path import join,splitext,isfile
from multiprocessing.pool import ThreadPool as thread;from random import random,randint 
from PIL import Image; from math import floor

cookies = {
    'user_id': '117291',
    'pass_ self.hash': '8d04d961d6115637799c9a82b578555cf0272813',
    'resize-original': '1',
    'resize-notification': '1',
    'comment_threshold': '0',
    'post_threshold': '0',
    'experiment-mobile-layout': 'true',
    'theme': 'dark',
    'cf_clearance': 'bBHCF4YooH7guRswxpJ2QrChiKrMRtzNOcNDjwiTcNk-1743725498-1.2.1.1-OaR0YmT.EBhsqYw92E9082aPgkOBLt_QbiQ.bWoxQt9qiu9mli84pM4HvP89MG_wvztQm.sEIpIzVN.C8Lr2jqAE6GyDgDSPiU_FP7jRO4.c.WPuuwLwd5NBkv7RmrPOJ.rcNWYb8KQ.IOO7DL2NJ2qy5UUjOEsma47mKsVoQtyLrzndyscMALCS9NCnWElW4N6iW2MP43ofJi3sofVrueZwT508TMZsqd2uzon5Qe.wk4Mh7GmXbCrXQQZ3Z5gss.l6Mt1FaUta25xRFbVR5u0ibv5bpnHsO09mNOmjSVvHm2AJOcxa8gAmhclKxwOU0wwtilPxiLR00VQH_iD6jR1AfifWoKjFtuPjqdmiTHw',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/jxl,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'max-age=0',
    # 'cookie': 'user_id=117291; pass_ self.hash=8d04d961d6115637799c9a82b578555cf0272813; resize-original=1; resize-notification=1; comment_threshold=0; post_threshold=0; experiment-mobile-layout=true; theme=dark; tag_blacklist=ai%2520ai_art%2520ai_assisted%2520ai_generated; self.tags=chastity%2520chastity_cage%2520hunniebisque_%28edit%29%2520mtf_transformation%2520chubby%2520chubby_female%2520edit%2520precum%2520dark-skinned_female%2520dark-skinned_futanari%2520small_penis%2520small%2520small_penis_transfem%25201transfem%2520chubby_transfem%25201transgirl%2520dark-skinned_transgirl; cf_clearance=bBHCF4YooH7guRswxpJ2QrChiKrMRtzNOcNDjwiTcNk-1743725498-1.2.1.1-OaR0YmT.EBhsqYw92E9082aPgkOBLt_QbiQ.bWoxQt9qiu9mli84pM4HvP89MG_wvztQm.sEIpIzVN.C8Lr2jqAE6GyDgDSPiU_FP7jRO4.c.WPuuwLwd5NBkv7RmrPOJ.rcNWYb8KQ.IOO7DL2NJ2qy5UUjOEsma47mKsVoQtyLrzndyscMALCS9NCnWElW4N6iW2MP43ofJi3sofVrueZwT508TMZsqd2uzon5Qe.wk4Mh7GmXbCrXQQZ3Z5gss.l6Mt1FaUta25xRFbVR5u0ibv5bpnHsO09mNOmjSVvHm2AJOcxa8gAmhclKxwOU0wwtilPxiLR00VQH_iD6jR1AfifWoKjFtuPjqdmiTHw',
    'dnt': '1',
    'priority': 'u=0, i',
    'referer': 'https://rule34.xxx/index.php?page=post&s=list&self.tags=user:xarenth',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36',
}

    

root=join(os.path.dirname(os.getcwd()),"plus")
print("root="+root)
posts=[p for p in os.listdir(root) if p.startswith("0r34") and len(p.split("    "))>=4]
new=input("new?(y/n)")

print(len(posts))

pOut=join(root,"requal")    
print("resolve="+pOut)
os.makedirs(pOut,exist_ok="True");os.makedirs(join(pOut,"orig"),exist_ok="True");os.makedirs(join(pOut,"qual"),exist_ok="True")
if new=="y":
    os.remove("record")

if not isfile("record"):pData={};new=True
else:
    pData=json.load(open("record",mode="r",encoding="utf-8"))
    new=False
 

for p in posts:
    if p not in pData:
        os.rename(join(root,p),join(root,re.sub(r"""(?<! ) (?! )""","_",p.replace("____","    "))))
        id=p.split("    ")[3]
        namext=splitext(p)
        if len(re.findall(r'[^0-9]',id))==0:
            pData[p]={
                "id":id,
                "ext1":namext[-1],
                "name":namext[0],
                "url":"",
                "ext2":"",
                "ext3":".jpg"
            }
        else:print(p)


failData={}
failCount=0
print(len(pData))
effChk=os.listdir(pOut)
print(len(pData))
for img in effChk:
    img=splitext(img)[0]
    try:del pData[img]
    except:pass



def urlGet(key):
    global pData
    id=pData[key]["id"]
    pData[key]["ext3"]=".png"; pData[key]["path1"]=root; pData[key]["path2"]=pOut
    if pData[key]["url"]=="":
        params = {'page': 'post','s': 'view','self.tags': 'user:xarenth','id': id}
        url="https://rule34.xxx/index.php?page=key&s=view&id="+str(id) 
        data=bs4.BeautifulSoup(requests.get(url,params=params, cookies=cookies, headers=headers).content,"html5lib")
        try:
            pData[key]["url"]=data.find("div", {'class','sidebar'}).find("div",{'class','link-list'}).find("ul").find('a',attrs={'href': re.compile("^https://")})["href"];
            pData[key]["ext2"]=splitext(pData[key]["url"])[-1].split("?")[0]
        except:
            print(url)
    if "images" not in pData[key]["url"]:del pData[key]

def fileGet(key):
    global failCount
    post=pData[key]
    params = {'page': 'post','s': 'view','self.tags': 'user:xarenth','id': post["id"]}
    fNew=join(pOut,"orig",post["name"]+post["ext2"])
    if not os.path.exists(fNew):
        open(fNew, mode="wb").write(requests.get(post["url"],params=params, cookies=cookies, headers=headers).content)   
        if os.path.getsize(fNew)<=10:
                    print(int(os.path.getsize(fNew)))
                    print(post["url"])
                    print("NO DATA")
                    os.remove(fNew)
        else:
                    try: Image.open(fNew);print("PASS")
                    except:os.remove(fNew)
    #Exception as e:print(e);failData[key]=pData[key];del pData[key];failCount+=1


def imgGet(key):
                global pData
                img3=join(pData[key]["path2"],"qual",pData[key]["name"]+pData[key]["ext3"])
                img2=join(pData[key]["path2"],"orig",pData[key]["name"]+pData[key]["ext2"])
                if not os.path.exists(img3):
                    img2 = Image.open(img2)
                    img2.convert('RGB')
                    h2=img2.height
                    w2=img2.width
                    a2=(w2/h2)
                    if w2>h2:
                        w2=2160
                        h2=floor(w2/a2)
                    elif w2<h2:
                        h2=2160
                        w2=floor(h2*a2)
                    d2=(w2,h2)

                    img2=img2.resize(d2, Image.Resampling.LANCZOS)
                    img2.save(img3,format="PNG",quality=100,subsampling=0)

                #print("next")
                
                
            
thread(10).map(urlGet,pData.keys())
json.dump(pData,open("record",mode="w+",encoding="utf-8"),indent=4)

thread(10).map(fileGet,pData.keys())
json.dump(failData,open("fail",mode="w+",encoding="utf-8"),indent=4)
print(failCount)
thread(7).map(imgGet,pData.keys())
