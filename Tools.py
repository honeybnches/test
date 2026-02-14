blacklist=["!0albums","!0edit","!0fail","!0gif","!0plus","!0change","!0py","!0artBooks","!0drawn","!0edited","!0favs","!0personal","!1manga","!0vids","!0swf"]
ABCD="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
abcd="abcdefghijklmnopqrstuvwxyz" 
one9="1234567890"

def ratio(a,b):
    import math
    simple=math.gcd(a,b)
    return [a/simple,b/simple]

def center(a,b,c=None):
    d=(a/2-b/2)
    if c!=None:return int(d/c)

    return d

def hashgen(size):
    import random
    return random.choices(ABCD+one9,k=size)

def within(who,what="Rect|Tuple|List"):
        if (who[0]>what[0] and who[0]<what[0]+what[2]) and (who[1]>what[1] and who[1]<what[1]+what[3]):return True