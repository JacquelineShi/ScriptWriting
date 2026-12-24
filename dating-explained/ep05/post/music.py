"""EP05 music test: take 1's music under take 2's sound effects. Stems from demucs (htdemucs).
From the world closing (25.7 s) to the end take 2 plays as it was, so nothing cuts out when he leaves.
(An earlier test had no music from 33.4 s until the tear; Jackie heard it as the sound dropping out.)
usage: python3 music.py stems_dir take2.wav out.wav   (stems_dir holds a44/ = take 1 and b44/ = take 2)"""
import sys,soundfile as sf,numpy as np
from scipy.signal import butter,sosfiltfilt
d,b,out=sys.argv[1:];r=44100
L=lambda k,s:sf.read(f'{d}/{k}/{s}.wav')[0]
A=L('a44','bass')+L('a44','other');fx=L('b44','drums')+L('b44','vocals');B=sf.read(b)[0]
n=min(map(len,(A,fx,B)));A,fx,B=A[:n],fx[:n],B[:n];t=np.arange(n)/r
# take 2's closing cloth carries a low boom (26.5 to 27.25 s) that shows once its own music is gone: keep only the rustle
w=(np.clip((t-25.2)/.5,0,1)*np.clip((28.4-t)/.5,0,1))[:,None]
hp=lambda x:x*(1-w)+sosfiltfilt(butter(3,230,'high',fs=r,output='sos'),x,axis=0)*w
fx,B=hp(fx),hp(B)
g=np.clip((t-25.7)/.8+.5,0,1)[:,None];full=g*g*(3-2*g)
y=(A*.8+fx)*(1-full)+B*full
sf.write(out,y*min(1,.97/np.abs(y).max()),r)
