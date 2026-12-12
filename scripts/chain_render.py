import pymupdf
doc = pymupdf.open("/Users/adnan/Downloads/CFG_Chain_Link_Catalog_Isolated_Fence_Images.pdf")
for i, page in enumerate(doc):
    pix = page.get_pixmap(matrix=pymupdf.Matrix(3,3))
    pix.save(f"scripts/chain_work/page{i+1}.png")
    print(i+1, pix.width, pix.height)
