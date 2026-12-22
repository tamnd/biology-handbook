import random,statistics as st,math
r=random.Random(20270102)
def se(v): return st.stdev(v)/len(v)**.5
for g in ("small","large"):
    b=[]
    for i in range(5):
        mu=r.gauss(300,30); c=[round(r.gauss(mu,55),-1) for _ in range(3)]
        b.append(round(st.mean(c)))
        print(g,i+1,c,b[-1])
    print(g,"mean",st.mean(b),"sd",round(st.stdev(b),1),"se",round(se(b),1))
c=[round(r.gauss(71,9.6)) for _ in range(30)]
print("cheek",c,round(st.mean(c),1),round(st.stdev(c),1),round(se(c),2))
for t in (1,4,9):
    v=[round(max(.5,r.gauss(1.4*math.sqrt(t),.3))*2)/2 for _ in range(5)]
    print("t",t,v,st.mean(v),round(se(v),2))
for a in (10,20,30):
    v=[round(r.gauss(2.8,.3)*2)/2 for _ in range(5)]
    m=st.mean(v); print("a",a,v,m,"share",round(1-((a-2*m)/a)**3,3))
