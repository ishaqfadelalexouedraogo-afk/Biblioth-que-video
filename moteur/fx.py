import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
sr=48000;N=int(57.2*sr);fx=np.zeros(N);R=np.random.default_rng(1)
def add(t,s,v): i=int(t*sr);s=s[:max(0,N-i)];fx[i:i+len(s)]+=s*v
def wh(d,lo,hi): m=int(d*sr);w=sosfilt(butter(2,[lo,hi],"band",fs=sr,output="sos"),R.normal(size=m));return w/abs(w).max()*np.sin(np.pi*np.linspace(0,1,m))**2
def tone(f,d,k): t=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*t)*np.exp(-t*k)*np.minimum(1,t*400)
def low(d=.6): t=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(45*t+9*(1-np.exp(-t*14))))*np.exp(-t*6)
for t in (4.5,7.6,15.5,18.75,22.95,27.35,45.02,51.2,54.0): add(t-.03,wh(.5,300,3200),.16);add(t+.33,low(),.17)
for t in (38.75,): add(t,wh(.5,200,2200),.16)
for t in (1.35,1.72,3.72,14.5,33.75,37.5,50.42): add(t-.02,wh(.3,700,5000),.1);add(t+.05,low(.35),.12)   # blocs rouges
for t in (4.75,5.3,28.4,29.0,29.7,30.35,31.3,31.6,31.9,52.0): add(t,tone(1100,.14,36),.05)
for t in (7.72,8.6,9.66,10.48,54.2,54.55,54.9): add(t,low(.4),.13);add(t,tone(900,.15,34),.035)
for i in range(9): add(23.1+i*.13,tone(700+i*70,.1,45),.03)
for t0,s in((14.15,1),(45.12,.8)):
    for k in range(28): add(t0+s*(k%14*.035+k//14*.15),tone(3200+R.random()*900,.07,70),.018)
wavfile.write("fx.wav",sr,(np.clip(fx,-1,1)*32767).astype(np.int16))
