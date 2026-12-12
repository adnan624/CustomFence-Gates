import pymupdf, numpy as np
from PIL import Image

doc = pymupdf.open("/Users/adnan/Downloads/CFG_Chain_Link_Catalog_Isolated_Fence_Images.pdf")
M = 3
def page_arr(i):
    pix = doc[i].get_pixmap(matrix=pymupdf.Matrix(M,M))
    a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)
    return a[:,:,:3].copy()

def cutout(arr, box, lo=228, hi=249, pad=6, inset=0):
    x0,y0,x1,y1 = box
    x0+=inset; y0+=inset; x1-=inset; y1-=inset
    sub = arr[y0:y1, x0:x1].astype(np.float32)
    mn = sub.min(axis=2)                      # low only where ALL channels high => white
    alpha = np.clip((hi - mn)/(hi-lo), 0, 1)*255
    alpha = alpha.astype(np.uint8)
    rgba = np.dstack([sub.astype(np.uint8), alpha])
    ys, xs = np.where(alpha > 10)
    if len(xs)==0:
        return Image.fromarray(rgba,"RGBA")
    bx0,bx1 = max(xs.min()-pad,0), min(xs.max()+pad+1, rgba.shape[1])
    by0,by1 = max(ys.min()-pad,0), min(ys.max()+pad+1, rgba.shape[0])
    return Image.fromarray(rgba[by0:by1, bx0:bx1], "RGBA")

OUT="public"
jobs = []
# ---- fence images (transparent mesh gaps) ----
p1 = page_arr(0); p2 = page_arr(1); p3 = page_arr(2)
cutout(p1,(10,245,760,592)).save(f"{OUT}/chain-fence-galv.png")
cutout(p2,(10,245,760,592)).save(f"{OUT}/chain-fence-coated.png")
cutout(p3,(10,240,760,592)).save(f"{OUT}/chain-fence-privacy.png")

# ---- fittings: silver(p1) and black(p2) ----
capboxes = {"dome":(780,705,955,850),"loop":(1000,705,1170,850),"railend":(1225,705,1445,850)}
for name,b in capboxes.items():
    cutout(p1,b).save(f"{OUT}/chain-fit-{name}-silver.png")
    cutout(p2,b).save(f"{OUT}/chain-fit-{name}-black.png")

# ---- mesh tiles (page5), inset to drop border frame ----
p5 = page_arr(4)
mesh_x = [45,258,473,688,903,1118,1333]
for i,x in enumerate(mesh_x):
    cutout(p5,(x,305,x+190,492), lo=200, hi=245, inset=10, pad=2).save(f"{OUT}/chain-mesh-{i+1}.png")

# ---- gauge rods (page5) ----
rod_x = [80,460,840,1220]
for i,x in enumerate(rod_x):
    cutout(p5,(x,760,x+300,838), lo=205, hi=246, pad=3).save(f"{OUT}/chain-gauge-{i+1}.png")

# ---- sample swatch hexes ----
def hexat(arr,x,y):
    r,g,b = arr[y,x]; return f"#{r:02x}{g:02x}{b:02x}"
print("galv silver:", hexat(p1,835,288))
print("p2 black:", hexat(p2,835,288), "green:", hexat(p2,1050,288), "brown:", hexat(p2,1285,288))
# page3 two rows of 4
xs3=[835,1050,1265,1480]
y_top=280; y_bot=388
labels_top=["Tan","Forest green","Midnight black","Sierra brown"]
labels_bot=["Snow white","Cape Cod gray","Redwood","Sky blue"]
for x,l in zip(xs3,labels_top): print("p3",l,hexat(p3,x,y_top))
for x,l in zip(xs3,labels_bot): print("p3",l,hexat(p3,x,y_bot))
print("done")
