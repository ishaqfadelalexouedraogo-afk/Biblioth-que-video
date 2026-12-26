import sys,json,cv2,numpy as np,onnxruntime as ort,os
w=int(sys.argv[1]);J=json.load(open("cut.json"));src=J["src"];N=len(src);a,b=N*w//4,N*(w+1)//4
o=ort.SessionOptions();o.intra_op_num_threads=1;S=ort.InferenceSession("rvm_mobilenetv3_fp32.onnx",o)
c=cv2.VideoCapture("src.mp4");F=c.get(5)
W=max(0,a-8);rec=[np.zeros((1,1,1,1),np.float32)]*4;d=np.array([.4],np.float32);pos=-1;f=None
for i in range(W,b):
    t=round(src[i]*F)
    if pos<0 or t<pos or t>pos+40: c.set(1,t);pos=t-1
    while pos<t: ok,f=c.read();pos+=1
    x=cv2.cvtColor(f,4).astype(np.float32).transpose(2,0,1)[None]/255
    _,p,*rec=S.run(None,{"src":x,**{f"r{k+1}i":rec[k] for k in range(4)},"downsample_ratio":d})
    if i>=a: cv2.imwrite(f"f/{i:04d}.jpg",f,[1,95]);cv2.imwrite(f"m/{i:04d}.webp",np.dstack([f,(p[0,0]*255).astype(np.uint8)]),[cv2.IMWRITE_WEBP_QUALITY,93])
