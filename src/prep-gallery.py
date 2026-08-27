from PIL import Image
import os, pathlib
D=os.path.expanduser('~/Downloads')
OUT=pathlib.Path('img2'); OUT.mkdir(exist_ok=True)
SRC={
 'court':'pexels-gera-cejas-3616330-38503161.jpg',
 'receive':'pexels-rdne-8224468.jpg',
 'basket':'pexels-cottonbro-5739125.jpg',
 'net':'pexels-rdne-8224652.jpg',
 'rest':'pexels-julia-kuzenkov-442028-2996254.jpg',
 'balls':'pexels-ridwan-nugraha-692540814-35214651.jpg',
 'coach':'pexels-ridwan-nugraha-692540814-35214654.jpg',
 'drive':'pexels-edwardeyer-10612276.jpg',
}
def crop(name,src,ratio,w,fy=.5,fx=.5,q=72):
    im=Image.open(os.path.join(D,SRC[src])).convert('RGB')
    W,H=im.size; r=W/H
    if r>ratio: nw,nh=int(H*ratio),H
    else: nw,nh=W,int(W/ratio)
    x=int((W-nw)*fx); y=int((H-nh)*fy)
    im=im.crop((x,y,x+nw,y+nh)).resize((w,int(w/ratio)),Image.LANCZOS)
    p=OUT/(name+'.webp'); im.save(p,quality=q,method=6)
    return name, im.size, p.stat().st_size//1024

# mosaic: 4 wide-ish, 4 portrait — full frames, and thumbs for the lightbox strip
jobs=[
 ('gal1','court',  3/2,   1000,.55),
 ('gal2','rest',   3/4,    720,.42),
 ('gal3','coach',  3/4,    720,.50),
 ('gal4','net',    3/2,   1000,.40),
 ('gal5','drive',  3/4,    720,.20),
 ('gal6','basket', 3/2,   1000,.50),
 ('gal7','receive',3/4,    720,.32),
 ('gal8','balls',  1/1,    820,.50),
]
tot=0
for j in jobs:
    n,s,k=crop(*j); tot+=k; print('%-6s %-11s %4d KB'%(n,'%dx%d'%s,k))
print('gallery total %d KB'%tot)
