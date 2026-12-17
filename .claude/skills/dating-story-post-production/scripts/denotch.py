"""Notch-only hum removal: removes fixed tones, leaves the rest of the sound alone.
usage: denotch.py in.mov out.wav freqs(comma)"""
import sys, subprocess, numpy as np
from scipy.signal import iirnotch, filtfilt, butter
src,out,freqs=sys.argv[1],sys.argv[2],sys.argv[3]
sr=48000
raw=subprocess.run(['ffmpeg','-v','error','-i',src,'-vn','-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout
x=np.frombuffer(raw,np.float32).reshape(-1,2).T.astype(np.float64)
for f in [float(v) for v in freqs.split(',') if v]:
    b,a=iirnotch(f, Q=f/5.0, fs=sr)
    x=filtfilt(b,a,x,axis=1); x=filtfilt(b,a,x,axis=1)
b,a=butter(2,60/(sr/2),'high'); x=filtfilt(b,a,x,axis=1)
y=np.clip(x,-1,1).astype(np.float32).T
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','2','-i','-','-c:a','pcm_s16le',out],input=y.tobytes(),check=True)
