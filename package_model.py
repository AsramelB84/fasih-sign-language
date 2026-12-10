from pathlib import Path
import json, struct, shutil
root=Path(__file__).resolve().parent
source=root/'fasih_android/app/src/main/assets/model/prototypes.json'
out=root/'docs/model'; out.mkdir(parents=True,exist_ok=True)
if not source.exists():
    raise SystemExit('missing source: %s - export prototypes.json from Teachable Machine into fasih_android/app/src/main/assets/model/ first' % source)
data=json.loads(source.read_text())
labels=data['labels']; protos=data['prototypes']; size=data['size']
# Store prototypes as a deterministic binary weight tensor [classes, pixels].
with open(out/'weights.bin','wb') as f:
    for row in protos:
        for x in row: f.write(struct.pack('<f',float(x)))
model={
 'format':'fasih-prototype-model', 'version':1, 'modelName':'Faseeh VDzSL Prototype',
 'input':{'width':size,'height':size,'channels':1,'preprocessing':'grayscale z-score, center square crop'},
 'output':{'labels':labels,'method':'cosine similarity against class prototypes','confidence':'margin-based'},
 'weightsManifest':[{'paths':['weights.bin'],'weights':[{'name':'class_prototypes','shape':[len(labels),size*size],'dtype':'float32'}]}]
}
(out/'model.json').write_text(json.dumps(model,ensure_ascii=False,indent=2)+'\n')
meta={'modelName':'Faseeh VDzSL Prototype','version':'1.0','source':'164-image VDzSL sample','labels':labels,'language':['ar','fr'],'imageSize':size,'format':'fasih-prototype-model','note':'This is a local prototype classifier package, not an unmodified Teachable Machine export.'}
(out/'metadata.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
print('created',[(p.name,p.stat().st_size) for p in (out/'model.json',out/'metadata.json',out/'weights.bin')])
