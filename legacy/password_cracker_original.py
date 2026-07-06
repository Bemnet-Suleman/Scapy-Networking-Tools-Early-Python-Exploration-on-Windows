print ("""=================|please upvote, and like|==================""")
from random import*
while True :
    i=str(input("the password : "))
    pd=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"," ","0","1","2","3","4","5","6","7","8","9","@","#","£","_","&","-","+","(",")","/","*",'"',"'",":",";","!","?","~","`","|","•",",","√","π","÷","×","¶","∆","€","¥","$","¢","^","°","=","{","}","%","©","®","™","✓","[","]",".","\\"]
    dp=str(pd).upper()
    dd=dp[0:129]+"]"
    d=list(dd)
    while d.count("'")!=0:
           d.remove("'") 
    while d.count(",")!=0:
           d.remove(",")
    while d.count(" ")!=0:
           d.remove(" ")
    d.remove("[")
    d.remove("]")    
    pd=pd+d
    guess=""
    if len(i)==0:
        print("😕there is no password.")
    if len(i)>=1:
       while guess!=i[0]:
          guess=""
          for l in i[0]:
               gt=pd[randint(0,108)]
               guess=str(gt)+str(guess)
          print(gt)
    g=""
    if len(i)>=2:
        while g!=i[1]:
         g=""
         for k in i[1]:
             gt=pd[randint(0,108)]
             g=str(gt)+str(g)
         print(gt)
    gu=""
    if len(i)>=3:
       while gu!=i[2]:
        gu=""
        for m in i[2]:
            gt=pd[randint(0,108)]
            gu=str(gt)+str(gu)
        print(gt)
    ge=""
    if len(i)>=4:
        while ge!=i[3]:
          ge=""
          for a in i[3]:
            gt=pd[randint(0,108)]
            ge=str(gt)+str(ge)
          print(gt)
    gee=""
    if len(i)>=5:
        while gee!=i[4]:
          gee=""
          for b in i[4]:
            gt=pd[randint(0,108)]
            gee=str(gt)+str(gee)
          print (gt)
    gta=""
    if len(i)>=6:
      while gta!=i[5]:
        gta=""
        for c in i[5]:
            gt=pd[randint (0,108)]
            gta=str(gt)+str(gta)
        print (gt)
    gat=""
    if len(i)>=7:
     while gat!=i[6]:
        gat=""
        for d in i[6]:
            gt=pd[randint (0,108)]
            gat=str(gt)+str(gat)
        print (gt)
    gas=""
    if len(i)>=8:
       while gas!=i[7]:
         gas=""
         for e in i[7]:
            gt=pd[randint (0,108)]
            gas=str(gt)+str(gas)
         print (gt)
    getc=""
    if len(i)>=9:
        while getc!=i[8]:
            getc=""
            for j in i[8]:
                gt=pd[randint (0,108)]
                getc=str(gt)+str(getc)
            print (getc)
    gg=""
    if len(i)>=10:
         while gg!=i[9]:
             gg=""
             for y in i[9]:
                 gt=pd[randint (0,108)]
                 gg=str(gt)+str(gg)
             print (gg)
                 







    if len(i)!=0:
       print("😏the password is : ",guess,g,gu,ge,gee,gta,gat,gas,getc,gg)