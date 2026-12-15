# Maakt sounds/kick.wav: python3 tools/maak-kick.py sounds/kick.wav
import numpy as np, wave, sys
sr=44100; L=0.42; t=np.arange(int(sr*L))/sr
# pitch: snelle val 230->58 Hz, dan langzaam naar 48 Hz
f=48+ (58-48)*np.exp(-t/0.25) + (230-58)*np.exp(-t/0.028)
ph=2*np.pi*np.cumsum(f)/sr
body=np.sin(ph)*np.exp(-t/0.17)
# korte tik bovenin voor de aanslag
rng=np.random.default_rng(909)
n=rng.standard_normal(len(t))
# simpele hoogdoorlaat via verschil
hp=np.concatenate([[0],np.diff(n)])
click=hp*np.exp(-t/0.004)*0.25 + np.sin(2*np.pi*1800*t)*np.exp(-t/0.003)*0.2
x=body+click
x=np.tanh(x*1.8)/np.tanh(1.8)          # warme saturatie
fade=np.ones_like(t); k=int(sr*0.03); fade[-k:]=np.linspace(1,0,k); x*=fade
x=x/np.max(np.abs(x))*0.97
pcm=(x*32767).astype('<i2')
w=wave.open(sys.argv[1],'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(pcm.tobytes());w.close()
print(len(pcm), 'samples', round(len(pcm)/sr,3),'s')
