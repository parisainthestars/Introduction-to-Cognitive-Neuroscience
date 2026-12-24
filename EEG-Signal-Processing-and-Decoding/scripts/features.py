"""Recompute the cached model RDMs using the official legacy checkpoint."""
from pathlib import Path
import hashlib,torch,numpy as np
from PIL import Image
from scipy.spatial.distance import pdist
from cornet_s import CORnet_S
root=Path(__file__).resolve().parents[1]
def compute(folder,weights):
    assert hashlib.sha256(Path(weights).read_bytes()).hexdigest()=='1d3f7974a188f2c83c38a754af599133b21535421c96a542861c144f66e7e8b3'
    state=torch.load(weights,map_location='cpu',weights_only=False)['state_dict']
    model=CORnet_S()
    model.load_state_dict({k.removeprefix('module.'):v for k,v in state.items()})
    model.eval()
    files=sorted(Path(folder).glob('dollhouse_*.jpg'))+sorted(Path(folder).glob('face_*.jpg'))
    assert len(files)==20
    a=np.stack([np.asarray(Image.open(f).convert('RGB').resize((224,224),Image.Resampling.BILINEAR)) for f in files])/255.
    x=torch.tensor((a-[.485,.456,.406])/[.229,.224,.225],dtype=torch.float32).permute(0,3,1,2)
    result={}
    with torch.inference_mode():
        for name in ['V1','V2','V4','IT']:
            x=model.get_submodule(name)(x)
            z=x.flatten(1).numpy()
            result[name]=np.stack([pdist(z[np.r_[0:9,10:19]+shift],'correlation') for shift in (0,1)])
    np.savez(root/'data/model.npz',**result)
if __name__=='__main__':
    import sys
    compute(*sys.argv[1:])
