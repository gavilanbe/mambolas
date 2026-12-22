import json,glob,base64,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));gen={}
for f in sorted(glob.glob('build/gen_*.json')): gen.update(json.load(open(f)))
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
D={'gen':gen,'img':{os.path.basename(p)[:-4]:b(p) for p in glob.glob('build/img/*.png')},'mus':{os.path.basename(p)[:-4]:{'b':b(p),'d':float(open(p[:-3]+'txt').read())} for p in glob.glob('build/mus/*.mp3')}}
js='\n'.join(open(f).read() for f in sorted(glob.glob('src/0*.js')))
H='''<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Mámbolas · La moneda de canto</title><style>html,body{margin:0;height:100%;background:#08060f;overflow:hidden}body{display:grid;place-items:center}canvas{image-rendering:pixelated;display:block}</style><canvas id="p" width="240" height="160"></canvas><script>const DATOS='''+json.dumps(D,separators=(',',':'),ensure_ascii=False)+';</script><script>\n'+js+'\n</script></html>'
os.makedirs('dist',exist_ok=True);open('dist/mambolas.html','w').write(H);print('dist/mambolas.html',round(len(H)/1e6,1),'MB')
