import numpy as np, cv2, json
from PIL import Image, ImageDraw
def key_auto(rgb):
    f=rgb.astype(np.float32)/255.0
    corner=np.median(np.concatenate([f[:20,:20].reshape(-1,3),f[-20:,-20:].reshape(-1,3)]),axis=0)
    dark_bg = corner.mean() < 0.5
    sat=f.max(axis=2)-f.min(axis=2)
    dist = f.max(axis=2) if dark_bg else 1.0-f.min(axis=2)
    return (np.clip((np.maximum(dist,sat*1.5)-0.06)/0.25,0,1)*255).astype(np.uint8), ("black" if dark_bg else "white")
def clusters(alpha, k):
    ink=(alpha>40).astype(np.uint8)
    big=cv2.dilate(ink, np.ones((41,41),np.uint8))          # merge parts of one icon
    n,lab,stats,cent=cv2.connectedComponentsWithStats(big,connectivity=8)
    comps=[(stats[i,cv2.CC_STAT_AREA],i) for i in range(1,n)]
    comps=sorted(comps,reverse=True)[:k]
    boxes=[]
    for _,i in comps:
        ys,xs=np.where((lab==i)&(ink>0)); boxes.append([xs.min(),ys.min(),xs.max()+1,ys.max()+1,(xs.min()+xs.max())/2,(ys.min()+ys.max())/2])
    # reading order: split rows by y-median of centers, then x
    ys=sorted(b[5] for b in boxes); rows=2 if k==6 else 1
    if rows==2:
        cut=(ys[len(ys)//2-1]+ys[len(ys)//2])/2
        top=sorted([b for b in boxes if b[5]<cut],key=lambda b:b[4]); bot=sorted([b for b in boxes if b[5]>=cut],key=lambda b:b[4])
        return top+bot
    return sorted(boxes,key=lambda b:b[4])
names={"sheet1":["usdc","token","flame","press","stack_green","pile_green"],
       "sheet2":["server","gpu","crowd","person","hand_phone","hand_coin"],
       "sheet3":["question","check","magnifier","hourglass","chest","calendar"],
       "sheet4":["warning","panel","clock","person_think","person_wave","bubble"],
       "sheet5":["clapper","doc_stamp","docs_stack","invoice","laptop","stack_blue"],
       "sheet6":["scale","clamp","timer","hacker","stack_capped","chart_flat"]}
report={}
for sheet,labels in names.items():
    im=np.array(Image.open(f"sheets/{sheet}.png").convert("RGB")); a,bg=key_auto(im)
    boxes=clusters(a,6)
    if len(boxes)!=6: print("WARN",sheet,"found",len(boxes),"clusters (bg",bg,")")
    for b,name in zip(boxes,labels):
        x0,y0,x1,y1=[int(v) for v in b[:4]]; p=6; x0,y0=max(0,x0-p),max(0,y0-p); x1,y1=min(im.shape[1],x1+p),min(im.shape[0],y1+p)
        Image.fromarray(np.dstack([im[y0:y1,x0:x1],a[y0:y1,x0:x1]]),"RGBA").save(f"assets/{name}.png"); report[name]={"size":[x1-x0,y1-y0],"bg":bg}
    print(sheet,bg,len(boxes))
for name in ["tub_scene","faucet_split","market_scene","crowd_push"]:
    im=np.array(Image.open(f"sheets/{name}.png").convert("RGB")); a,bg=key_auto(im); ys,xs=np.where(a>40)
    p=8; y0,y1,x0,x1=max(0,ys.min()-p),ys.max()+p+1,max(0,xs.min()-p),xs.max()+p+1
    Image.fromarray(np.dstack([im[y0:y1,x0:x1],a[y0:y1,x0:x1]]),"RGBA").save(f"assets/{name}.png")
    report[name]={"size":[int(x1-x0),int(y1-y0)],"bg":bg,"crop":[int(x0),int(y0),int(x1),int(y1)],"raw":[im.shape[1],im.shape[0]]}
    print(name,bg,report[name]["crop"])
json.dump(report,open("assets/_index.json","w"),indent=1)
items=sorted(report); cols=7; cell=220
sheet=Image.new("RGB",(cols*cell,((len(items)+cols-1)//cols)*cell),(24,24,24))
for k,n in enumerate(items):
    a=Image.open(f"assets/{n}.png"); a.thumbnail((cell-20,cell-40)); x,y=(k%cols)*cell,(k//cols)*cell
    sheet.paste(a,(x+10,y+10),a); ImageDraw.Draw(sheet).text((x+8,y+cell-22),n,fill=(220,220,220))
sheet.save("assets/_contact.jpg"); print(len(items),"assets")
