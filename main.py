import os
def main():
    f='/input/'+os.listdir('/input')[0]
    data=open(f).read().split()
    i=0; T=int(data[i]); i+=1; out=[]
    for _ in range(T):
        n=int(data[i]); W=int(data[i+1]); i+=2
        items=[]
        for _ in range(n):
            w=int(data[i]); v=int(data[i+1]); i+=2
            if w<=W: items.append((w,v))
        if not items:
            out.append('0'); continue
        sw=sum(w for w,_ in items); sv=sum(v for _,v in items)
        if sw<=W:
            out.append(str(sv)); continue
        if len(items)<=30:
            h=len(items)//2
            A=items[:h]; B=items[h:]
            def gen2(lst):
                res=[(0,0)]
                for w,v in lst:
                    res+= [(a+w,b+v) for a,b in res]
                return res
            la=gen2(A); lb=gen2(B)
            lb.sort()
            best=[]
            cm=-1
            for w,v in lb:
                if v>cm: cm=v
                best.append((w,cm))
            ws=[x[0] for x in best]
            ans=0
            import bisect as bi
            for w,v in la:
                if w>W: continue
                j=bi.bisect_right(ws,W-w)-1
                if j>=0:
                    t=v+best[j][1]
                    if t>ans: ans=t
            out.append(str(ans)); continue
        nW=len(items)*W
        if nW<=2000000 and W>0:
            dp=[0]*(W+1)
            for w,v in items:
                if v==0: continue
                head=[x+v for x in dp[:W+1-w]]
                dp[w:]=[a if a>=b else b for a,b in zip(dp[w:],head)]
            out.append(str(dp[W])); continue
        if len(items)*sv<=2000000:
            INF=float('inf')
            mw=[INF]*(sv+1); mw[0]=0
            top=0
            for w,v in items:
                top+=v
                if v==0:
                    continue
                for vv in range(min(top, len(mw)-1), v-1, -1):
                    t=mw[vv-v]+w
                    if t<mw[vv]: mw[vv]=t
            a=0
            for vv in range(sv, -1, -1):
                if mw[vv]<=W:
                    a=vv; break
            out.append(str(a)); continue
        out.append('0')
    open('/output/'+os.listdir('/input')[0].replace('.in','.out'),'w').write('\n'.join(out)+'\n')
main()
