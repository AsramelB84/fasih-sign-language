from pathlib import Path
from PIL import Image, ImageOps, ImageEnhance
import numpy as np, json
root=Path('/home/ubuntu/waselni_project/training_vdzsl')
out=Path('/home/ubuntu/waselni_project/fasih_android/app/src/main/assets/model')
out.mkdir(parents=True,exist_ok=True)
map_names={'مرحبا':'SALAM','شكرا':'THANK_YOU','نعم':'YES','لا':'NO','من فضلك':'PLEASE','أين':'WHERE','صباح':'GOOD_MORNING','فهم':'UNDERSTAND'}
labels=['SALAM','THANK_YOU','YES','NO','PLEASE','WHERE','GOOD_MORNING','UNDERSTAND']
def feat(path):
    im=Image.open(path).convert('L')
    # preserve the square framing used in the dataset
    im=ImageOps.fit(im,(32,32),method=Image.Resampling.BILINEAR,centering=(0.5,0.5))
    a=np.asarray(im,dtype=np.float32)/255.0
    # local contrast helps when camera background differs
    a=(a-a.mean())/(a.std()+1e-5)
    return np.clip(a,-3,3).reshape(-1)
protos=[]; counts=[]
for d in root.iterdir():
    if not d.is_dir(): continue
    label=map_names.get(d.name)
    if not label: continue
    fs=sorted(d.glob('*'))
    arr=np.stack([feat(f) for f in fs])
    # average normalized feature plus a robust median blend
    p=(0.65*arr.mean(0)+0.35*np.median(arr,0))
    p=p/(np.linalg.norm(p)+1e-8)
    protos.append(p.tolist()); counts.append(len(fs))
assert len(protos)==8, (len(protos),counts)
json.dump({'version':1,'size':32,'labels':labels,'prototypes':protos,'counts':counts},open(out/'prototypes.json','w'),separators=(',',':'))
print('created',out/'prototypes.json','bytes',(out/'prototypes.json').stat().st_size,'counts',counts)
