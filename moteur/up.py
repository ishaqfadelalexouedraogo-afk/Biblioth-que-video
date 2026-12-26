import cv2,sys,os,json
w=int(sys.argv[1]);os.makedirs("hf",exist_ok=True)
A=[(0,4.5),(11.4,15.5),(30.85,45.02),(47.22,51.2)]
F=[n for a,b in A for n in range(int(a*30)-1,int(b*30)+2) if 0<=n<1536][w::4]
for n in F:
    f=cv2.resize(cv2.imread(f"f/{n:04d}.jpg"),(1920,1080),interpolation=cv2.INTER_LANCZOS4)
    b=cv2.GaussianBlur(f,(0,0),2.2);cv2.imwrite(f"hf/{n:04d}.jpg",cv2.addWeighted(f,1.55,b,-.55,0),[1,95])
