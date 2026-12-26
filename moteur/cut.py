import subprocess,json,os,glob,numpy as np
from scipy.io import wavfile
# segments source (s) + pause ajoutee apres (s)
SEG=[(7.20,10.15,0),(19.45,20.95,.1),(24.35,27.42,0),(30.55,34.25,.1),(35.42,38.25,0),(38.80,39.80,.25),(45.84,48.98,.1),(54.88,58.98,.1),(64.38,68.78,.15),(76.40,77.05,0),(77.66,80.44,0),(84.02,87.75,.25),(89.22,92.98,.12),(93.98,95.0,.1),(95.98,97.05,0),(97.45,99.15,0),(99.22,99.80,0),(100.28,101.85,.25),(102.02,104.0,.2),(111.85,113.2,.05),(113.48,114.35,.05),(115.05,116.4,.3)]
sr,a=wavfile.read("../x/full.wav");a=a/32768
A=[];D=[];n=0;src=[]
for i,(s,e,g) in enumerate(SEG):
    k=round((e-s)*30);c=a[round(s*sr):round(s*sr)+k*1600].copy();r=np.linspace(0,1,720);c[:720]*=r;c[-720:]*=r[::-1]
    D.append((round(n/30,3),s));src+=[s+j/30 for j in range(k)];G=round(g*30);src+=[s+(k+j)/30 for j in range(G)]
    A+=[c,np.zeros(G*1600)];n+=k+G
wavfile.write("voice.wav",sr,(np.concatenate(A)*32767).astype(np.int16));json.dump(dict(n=n,seg=D,src=src),open("cut.json","w"));print(n,n/30,D)
