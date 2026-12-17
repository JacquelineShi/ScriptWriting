"""Remove steady tonal hum and reduce stationary hum-like noise from one clip's audio.
usage: dehum.py in.mov out.wav noise_t0 noise_t1 freqs(comma) prop"""
import sys, subprocess, numpy as np, noisereduce as nr
from scipy.signal import iirnotch, filtfilt, butter
src,out,t0,t1,freqs,prop=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),sys.argv[5],float(sys.argv[6])
sr=48000
raw=subprocess.run(['ffmpeg','-v','error','-i',src,'-vn','-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout
x=np.frombuffer(raw,np.float32).reshape(-1,2).T.astype(np.float64)
# 1. notch each tone and its close neighbourhood
for f in [float(v) for v in freqs.split(',') if v]:
    b,a=iirnotch(f, Q=f/6.0, fs=sr)   # about 6 Hz wide
    x=filtfilt(b,a,x,axis=1)
    b,a=iirnotch(f, Q=f/6.0, fs=sr)
    x=filtfilt(b,a,x,axis=1)          # twice for depth
# 2. gentle high-pass below speech
b,a=butter(2,70/(sr/2),'high'); x=filtfilt(b,a,x,axis=1)
# 3. stationary noise reduction using a speech-free stretch as the profile
noise=x[:,int(t0*sr):int(t1*sr)]
y=np.vstack([nr.reduce_noise(y=x[c],sr=sr,y_noise=noise[c],stationary=True,prop_decrease=prop,n_fft=4096) for c in range(2)])
y=np.clip(y,-1,1).astype(np.float32).T
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','2','-i','-','-c:a','pcm_s16le',out],input=y.tobytes(),check=True)
