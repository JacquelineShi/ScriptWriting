import numpy as np, wave
sr=48000
w=wave.open('a.wav'); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(float)
db=lambda s:20*np.log10(np.sqrt((s**2).mean())/32768+1e-9)
c=[(db(x[int(t*sr):int((t+.4)*sr)]),round(t,2)) for t in np.arange(1,44,.05)]
print(sorted(c)[:12])
A=437/24; B=473/24; L=3.8       # cut out, cut in, patch length
hit=20.105                        # just before the plate lands
shift=A+L-B
h0=min((v,t) for v,t in c if 23<t<25)[1]; print('hum',h0,'shift',shift)
rng=np.random.default_rng(1); m=6*sr
F=np.fft.rfftfreq(m,1/sr); sh=np.where(F<40,0,1/(1+(F/220)**2))+.04*np.exp(-((F-900)/500)**2)
hum=np.stack([np.fft.irfft(np.fft.rfft(rng.normal(size=m))*sh,m) for _ in(0,1)],1); hum+=hum[:,::-1]*.8
hum*=(1+.18*np.sin(2*np.pi*2.2*np.arange(m)/sr))[:,None]; hum*=32768*10**(-36/20)/hum.std()
n=int((len(x)/sr+shift)*sr)
out=np.zeros((n,2)); t=np.arange(n)/sr
def g(a,b,up): 
    v=np.clip((t-a)/(b-a),0,1); return (v if up else 1-v)[:,None]
k=min(n,len(x)); out[:k]+=x[:k]*g(19.28,19.5,0)[:k]
s=int(shift*sr); out[s:s+len(x)]+=x[:n-s]*g(hit+shift-.015,hit+shift,1)[s:]
i=int(19.28*sr); out[i:i+len(hum)]+=hum[:n-i]*(g(19.28,19.5,1)*g(hit+shift-.015,hit+shift,0))[i:i+len(hum)]
o=wave.open('mix.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(sr); o.writeframes(np.clip(out,-32768,32767).astype(np.int16).tobytes()); o.close()
print(n/sr, [round(db(out[int(q*sr):int((q+.2)*sr)]),1) for q in np.arange(18.6,24.4,.2)])
