from pathlib import Path
import wave,numpy as np,glob
F=48000
def read(p):
 with wave.open(glob.glob('audio/*-'+p+'s-*.wav')[0]) as w:return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float).reshape(-1,2)
rain=read('11')[F//2:F*10+F//2];rain*=960/np.std(rain)
feet=read('5');out=rain.copy()
for j,t in enumerate([.91,1.36,1.75,2.16,2.59,3.31,5.11,5.5,5.8,6.1,6.49,7.08,.83,1.275,1.72,2.54]):
 src=[.10,.95,1.70,2.5][j%4] if j!=15 else 3.5
 a=feet[int((src-.04)*F):int((src+(.56 if j==15 else .245))*F)].copy()
 a[:490]*=np.linspace(0,1,490)[:,None];a[-1700:]*=np.linspace(1,0,1700)[:,None]
 a*=(.46 if j==15 else .21 if j<12 else .13)*32767/abs(a).max()
 a*=([1,.45] if j>=12 else [.75,1] if 1.25<t<6 else [1,.93])
 k=round((t-.04)*F);out[k:k+len(a)]+=a
out[:4800]*=np.linspace(0,1,4800)[:,None];out[-14400:]*=np.linspace(1,0,14400)[:,None]
print(np.max(abs(out)))
with wave.open('rain_mix.wav','wb') as w:
 w.setparams((2,2,F,0,'NONE',''));w.writeframes(np.clip(out,-32767,32767).astype('<i2').tobytes())
