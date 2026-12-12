import pymupdf, numpy as np
doc = pymupdf.open("/Users/adnan/Downloads/CFG_Chain_Link_Catalog_Isolated_Fence_Images.pdf")
def page_arr(i):
    pix = doc[i].get_pixmap(matrix=pymupdf.Matrix(3,3))
    a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)
    return a[:,:,:3]
p3=page_arr(2)
def hexat(a,x,y):
    r,g,b=a[y,x]; return f"#{r:02x}{g:02x}{b:02x}"
xs=[835,1020,1225,1420]
for x,l in zip(xs,["Tan","Forest green","Midnight black","Sierra brown"]): print(l,hexat(p3,x,282))
for x,l in zip(xs,["Snow white","Cape Cod gray","Redwood","Sky blue"]): print(l,hexat(p3,x,390))
