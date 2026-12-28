# Maakt de kicks van Beatlab, zelf gesynthetiseerd (geen samples van derden):
#   python3 tools/maak-kick.py sounds
# -> sounds/kick.wav (korte, droge kick) en sounds/kick-808.wav (lange, diepe 808-boem)
import numpy as np, wave, sys, os
sr=44100

def schrijf(pad,x):
    x=x/np.max(np.abs(x))*0.97
    w=wave.open(pad,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr)
    w.writeframes((x*32767).astype('<i2').tobytes());w.close()

def maak(L,f_eind,f_mid,f_start,t_mid,t_val,t_decay,drive,klik,fade):
    t=np.arange(int(sr*L))/sr
    f=f_eind+(f_mid-f_eind)*np.exp(-t/t_mid)+(f_start-f_mid)*np.exp(-t/t_val)
    body=np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t/t_decay)
    n=np.random.default_rng(909).standard_normal(len(t))
    hp=np.concatenate([[0],np.diff(n)])
    x=body+klik*(hp*np.exp(-t/0.004)*0.25+np.sin(2*np.pi*1800*t)*np.exp(-t/0.003)*0.2)
    x=np.tanh(x*drive)/np.tanh(drive)   # saturatie: warmer en hoorbaar op telefoonspeakers
    k=int(sr*fade);x[-k:]*=np.linspace(1,0,k)
    return x

uit=sys.argv[1] if len(sys.argv)>1 else 'sounds'
schrijf(os.path.join(uit,'kick.wav'),maak(0.42,48,58,230,0.25,0.028,0.17,1.8,1.0,0.03))
schrijf(os.path.join(uit,'kick-808.wav'),maak(0.9,44,52,120,0.4,0.018,0.32,2.6,0.35,0.08))
