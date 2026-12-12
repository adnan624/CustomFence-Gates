from PIL import Image
import os
def row(paths, cell=(220,200), bg=(243,239,230)):
    imgs=[Image.open(p).convert("RGBA") for p in paths]
    canvas=Image.new("RGBA",(cell[0]*len(imgs), cell[1]),bg+(255,))
    for i,im in enumerate(imgs):
        im.thumbnail((cell[0]-10,cell[1]-10))
        x=i*cell[0]+(cell[0]-im.width)//2; y=(cell[1]-im.height)//2
        canvas.alpha_composite(im,(x,y))
    return canvas
P="public/"
fences=row([P+"chain-fence-galv.png",P+"chain-fence-coated.png",P+"chain-fence-privacy.png"],cell=(360,220))
fences.convert("RGB").save("scripts/chain_work/m_fences.png")
caps=row([P+f"chain-fit-{n}-silver.png" for n in ["dome","loop","railend"]]+[P+f"chain-fit-{n}-black.png" for n in ["dome","loop","railend"]],cell=(180,150))
caps.convert("RGB").save("scripts/chain_work/m_caps.png")
mesh=row([P+f"chain-mesh-{i}.png" for i in range(1,8)],cell=(200,180))
mesh.convert("RGB").save("scripts/chain_work/m_mesh.png")
gauge=row([P+f"chain-gauge-{i}.png" for i in range(1,5)],cell=(320,90))
gauge.convert("RGB").save("scripts/chain_work/m_gauge.png")
print("ok")
