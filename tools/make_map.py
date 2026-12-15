# Makes media/map-freedom.jpg (Contact page header) from OpenStreetMap tiles, centered on the church.
# Usage: python3 tools/make_map.py 15 2000 900 map.png   (then soften colors and save as media/map-freedom.jpg)
# Map data © OpenStreetMap contributors (ODbL); the credit must stay visible on the page.
import math, sys, os, time, urllib.request
from PIL import Image
lat, lon = 42.4845890, -78.3341746
def tile_xy(lat, lon, z):
    n = 2 ** z; x = (lon + 180) / 360 * n
    y = (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
    return x, y
def make(z, W, H, out):
    cx, cy = tile_xy(lat, lon, z); px, py = cx * 256, cy * 256
    x0, y0 = px - W / 2, py - H / 2
    img = Image.new('RGB', (W, H))
    for tx in range(int(x0 // 256), int((x0 + W) // 256) + 1):
        for ty in range(int(y0 // 256), int((y0 + H) // 256) + 1):
            fn = f'tiles/{z}_{tx}_{ty}.png'
            if not os.path.exists(fn):
                os.makedirs('tiles', exist_ok=True)
                req = urllib.request.Request(f'https://tile.openstreetmap.org/{z}/{tx}/{ty}.png', headers={'User-Agent': 'church-website-static-map/1.0 (one-time render)'})
                open(fn, 'wb').write(urllib.request.urlopen(req).read()); time.sleep(0.3)
            img.paste(Image.open(fn).convert('RGB'), (int(tx * 256 - x0), int(ty * 256 - y0)))
    img.save(out); print(out, img.size)
make(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
