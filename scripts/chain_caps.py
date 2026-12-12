import pymupdf, numpy as np
from PIL import Image
doc = pymupdf.open("/Users/adnan/Downloads/CFG_Chain_Link_Catalog_Isolated_Fence_Images.pdf")
def page_arr(i):
    pix=doc[i].get_pixmap(matrix=pymupdf.Matrix(3,3))
    a=np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width,pix.n)
    return a[:,:,:3].copy()
def cutout(arr,box,lo=228,hi=249,pad=6):
    x0,y0,x1,y1=box
    sub=arr[y0:y1,x0:x1].astype(np.float32)
    mn=sub.min(axis=2)
    alpha=np.clip((hi-mn)/(hi-lo),0,1)*255
    alpha=alpha.astype(np.uint8)
    rgba=np.dstack([sub.astype(np.uint8),alpha])
    ys,xs=np.where(alpha>10)
    bx0,bx1=max(xs.min()-pad,0),min(xs.max()+pad+1,rgba.shape[1])
    by0,by1=max(ys.min()-pad,0),min(ys.max()+pad+1,rgba.shape[0])
    return Image.fromarray(rgba[by0:by1,bx0:bx1],"RGBA")
p1=page_arr(0);p2=page_arr(1)
boxes={"dome":(780,720,955,850),"loop":(1000,720,1170,850),"railend":(1225,720,1445,850)}
for n,b in boxes.items():
    cutout(p1,b).save(f"public/chain-fit-{n}-silver.png")
    cutout(p2,b).save(f"public/chain-fit-{n}-black.png")
print("caps redone")
