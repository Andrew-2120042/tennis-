from PIL import Image
import os, pathlib
D = os.path.expanduser('~/Downloads')
OUT = pathlib.Path('img2'); OUT.mkdir(exist_ok=True)

def make(name, src, target_ratio, out_w, focus_y=0.5, focus_x=0.5, q=74):
    im = Image.open(os.path.join(D, src)).convert('RGB')
    W, H = im.size
    r = W / H
    if r > target_ratio:                     # too wide -> trim width
        nw = int(H * target_ratio); nh = H
    else:                                    # too tall -> trim height
        nw = W; nh = int(W / target_ratio)
    x = int((W - nw) * focus_x); y = int((H - nh) * focus_y)
    im = im.crop((x, y, x + nw, y + nh))
    im = im.resize((out_w, int(out_w / target_ratio)), Image.LANCZOS)
    p = OUT / (name + '.webp')
    im.save(p, quality=q, method=6)
    return name, im.size, p.stat().st_size // 1024

jobs = [
  # slot          source                                          ratio        width  focusY
  ('hero',  'pexels-gera-cejas-3616330-38503161.jpg',            1204/785,     1800, .55),
  ('c1',    'pexels-rdne-8224468.jpg',                            401/229,      900, .38),
  ('c2',    'pexels-cottonbro-5739125.jpg',                       401/229,      900, .50),
  ('c3',    'pexels-rdne-8224652.jpg',                            401/229,      900, .42),
  ('g1',    'pexels-julia-kuzenkov-442028-2996254.jpg',           314/471,      700, .50),
  ('g2',    'pexels-ridwan-nugraha-692540814-35214651.jpg',       315/471,      700, .50),
  ('g3',    'pexels-ridwan-nugraha-692540814-35214654.jpg',       507/759,     1000, .50),
  ('trust', 'pexels-edwardeyer-10612276.jpg',                     547/613,     1100, .30),
  # small crops reused for the hero stat thumbs
  ('s1',    'pexels-rdne-8224468.jpg',                            132/92,       260, .35),
  ('s2',    'pexels-cottonbro-5739125.jpg',                       132/92,       260, .50),
  ('s3',    'pexels-rdne-8224652.jpg',                            132/92,       260, .40),
]
tot = 0
for j in jobs:
    n, sz, kb = make(*j); tot += kb
    print('%-6s %-12s %4d KB' % (n, '%dx%d' % sz, kb))
print('total %d KB' % tot)
