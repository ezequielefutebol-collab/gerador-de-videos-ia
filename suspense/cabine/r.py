import sys,base64,subprocess
from playwright.sync_api import sync_playwright as P
from PIL import Image
import io
m=sys.argv[1]
with P() as p:
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+__import__("os").path.abspath("a.html")+'')
    g.evaluate("Promise.all(['900 60px Montserrat','700 60px \"Comic Relief\"'].map(x=>document.fonts.load(x)))")
    f=lambda t:base64.b64decode(g.evaluate(f"(draw({t}),C.toDataURL('image/jpeg',.93).split(',')[1])"))
    if m=='s':
        T=[float(x) for x in sys.argv[3:]];W=Image.new('RGB',(6*330,((len(T)+5)//6)*587))
        for i,t in enumerate(T):W.paste(Image.open(io.BytesIO(f(t))).resize((330,587)),(i%6*330,i//6*587))
        W.save(sys.argv[2])
    else:
        a,z=int(sys.argv[3]),int(sys.argv[4])
        q=subprocess.Popen(f'ffmpeg -y -loglevel error -f image2pipe -c:v mjpeg -r 30 -i - -c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p {sys.argv[2]}'.split(),stdin=subprocess.PIPE)
        for i in range(a,z):q.stdin.write(f(i/30))
        q.stdin.close();q.wait()
