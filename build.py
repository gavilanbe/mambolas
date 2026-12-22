import json,glob,base64,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));gen={}
for f in sorted(glob.glob('build/gen_*.json')): gen.update(json.load(open(f)))
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
D={'gen':gen,'img':{os.path.basename(p)[:-4]:b(p) for p in glob.glob('build/img/*.png')},'mus':{os.path.basename(p)[:-4]:{'b':b(p),'d':float(open(p[:-3]+'txt').read())} for p in glob.glob('build/mus/*.mp3')}}
js='\n'.join(open(f).read() for f in sorted(glob.glob('src/0*.js')))
H='''<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="Mámbolas"><meta name="theme-color" content="#08060f"><title>Mámbolas · La moneda de canto</title><style>html,body{margin:0;height:100%;background:#08060f;overflow:hidden}body{display:grid;place-items:center}canvas{image-rendering:pixelated;display:block}
#tac{display:none}
.tactil{position:fixed;inset:0;touch-action:none;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;-webkit-tap-highlight-color:transparent;padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left)}
.tactil #tac{display:block;position:fixed;inset:0;--u:min(1vw,.52vh)}
.tactil.vert{background:radial-gradient(#231a44 1.5px,transparent 2px) 0 0/14px 14px,linear-gradient(#08060f 38%,#1a1236)}
#tac *{position:absolute;box-sizing:border-box}
#cruz{width:var(--d);height:var(--d);left:var(--dx);bottom:var(--dy)}
#cruz i{background:#2c2154;border:2px solid #0a0716;box-shadow:inset 0 3px #4a3a80,inset 0 -4px #1c1438}
#cruz i::after{content:"";position:absolute;left:50%;top:50%;width:0;height:0;border:calc(var(--d)*.055) solid transparent;border-bottom-color:#d8b050;transform:translate(-50%,-75%)}
#cruz .ar,#cruz .ab{width:34%;height:36%;left:33%}#cruz .iz,#cruz .de{width:36%;height:34%;top:33%}
#cruz .ar{top:0;border-radius:9px 9px 0 0}#cruz .ab{bottom:0;border-radius:0 0 9px 9px}#cruz .iz{left:0;border-radius:9px 0 0 9px}#cruz .de{right:0;border-radius:0 9px 9px 0}
#cruz .ab::after{transform:translate(-50%,-25%) rotate(180deg)}#cruz .iz::after{transform:translate(-75%,-50%) rotate(-90deg)}#cruz .de::after{transform:translate(-25%,-50%) rotate(90deg)}
#cruz b{left:33%;top:33%;width:34%;height:34%;background:#2c2154}
#cruz.par .ar,#cruz.pab .ab,#cruz.piz .iz,#cruz.pde .de{background:#6a50b0;box-shadow:none}
.bt{border-radius:50%;width:var(--b);height:var(--b);display:grid;place-items:center;font:700 calc(var(--b)*.4)/1 ui-monospace,Menlo,monospace;color:#fff4d0;background:#8a3550;border:2px solid #0a0716;box-shadow:inset 0 4px #c06078,inset 0 -5px #5c2038}
.bt[data-k=a]{right:var(--ax);bottom:var(--ay);background:#c08a30;box-shadow:inset 0 4px #f0c868,inset 0 -5px #805018;color:#2c1808}
.bt[data-k=b]{right:var(--bx);bottom:var(--by)}
.bt[data-k=c]{right:var(--cx);bottom:var(--cy);background:#2f7078;box-shadow:inset 0 4px #58a8a8,inset 0 -5px #1c4850}
.bt[data-k=st]{width:calc(var(--b)*.9);height:calc(var(--b)*.52);border-radius:99px;right:var(--sx);bottom:var(--sy);background:#2c2154;box-shadow:inset 0 3px #4a3a80,inset 0 -3px #1c1438}
.bt s{left:34%;width:32%;height:2px;background:#d8b050}.bt s:nth-child(1){top:32%}.bt s:nth-child(2){top:48%}.bt s:nth-child(3){top:64%}
.bt.on{transform:translateY(3px);filter:brightness(1.35);box-shadow:none}
.vert #tac{--sb:env(safe-area-inset-bottom);--d:min(45vw,27vh,270px);--b:min(20vw,11.5vh,116px);--dx:4vw;--dy:calc(var(--sb) + 11vh);--ax:4vw;--ay:calc(var(--sb) + 19vh);--bx:calc(6vw + var(--b));--by:calc(var(--sb) + 11.5vh);--cx:calc(5vw + var(--b)*.75);--cy:calc(var(--sb) + 15.5vh + var(--b)*1.12);--sx:calc(50vw - var(--b)*.45);--sy:calc(var(--sb) + 2.5vh)}
.tactil:not(.vert) #tac{--l:env(safe-area-inset-left);--r:env(safe-area-inset-right);--d:min(38vh,20vw);--b:min(17vh,9vw);--dx:max(8px,var(--l));--dy:9vh;--ax:max(8px,var(--r));--ay:24vh;--bx:calc(max(8px,var(--r)) + var(--b)*1.02);--by:9vh;--cx:max(8px,var(--r));--cy:calc(27vh + var(--b));--sx:max(8px,var(--r));--sy:calc(100vh - 6vh - var(--b)*.52)}
.tactil:not(.vert) #tac>*{opacity:.78}</style><canvas id="p" width="240" height="160"></canvas><script>const DATOS='''+json.dumps(D,separators=(',',':'),ensure_ascii=False)+';</script><script>\n'+js+'\n</script></html>'
os.makedirs('dist',exist_ok=True);open('dist/mambolas.html','w').write(H);print('dist/mambolas.html',round(len(H)/1e6,1),'MB')
