import json,os,html
ROOT='/home/user/neueWebseite'; OUT=ROOT+'/social'; SM='/tmp/claude-0/s/038072444037/scratchpad/sm'
qr=open(SM+'/qr.svg').read()
P=[
 dict(id='01-rauhnaechte',img='manifestationsrituale-inka-nitsch-vollmond.webp',pos='50% 30%',theme='night',
  eyebrow='Nur 12 magische Nächte im Jahr',badge='25.12. – 6.1.',
  h='Rauhnächte: Deine persönliche Jahreskarte 2027',
  t='Starte mit Klarheit ins neue Jahr. In Worms, am Telefon oder online.',
  cta='Schreib mir und sichere dir deinen Termin'),
 dict(id='02-kartenlegen',img='karten-fuer-kartenlegen.webp',pos='50% 45%',theme='light',
  eyebrow='Kartenlegen & mediale Lebensberatung',
  h='Klarheit für deinen Weg',
  t='Liebe, Beruf oder eine wichtige Entscheidung: Die Karten schenken dir neue Impulse. Persönlich in Worms oder am Telefon.',
  cta='Schreib mir und erfahre mehr'),
 dict(id='03-erstgespraech',img='inka-nitsch-schamanische-wegbegleiterin-worms.webp',pos='50% 4%',theme='light',
  eyebrow='Inka Nitsch · Schamanische Wegbegleiterin',
  h='Wieder Klarheit finden, wenn das Leben sich schwer anfühlt.',
  t='Die ersten 15 Minuten am Telefon sind kostenlos und unverbindlich.',
  cta='Schreib mir und erfahre mehr'),
 dict(id='04-wolfsreise',img='wolfsreise-schamanisches-trommel-coaching-wolfstrommel.webp',pos='62% 30%',theme='light',
  eyebrow='Neu · Die Wolfsreise',
  h='Was hört deine Seele, wenn alles still wird?',
  t='Eine geführte Trommelreise mit der Wolfstrommel: 90 Minuten in Worms oder 60 Minuten online.',
  cta='Schreib mir und erfahre mehr'),
 dict(id='05-kundenstimme',img='inka-nitsch-baerlauchwald-natur-kraft-tanken.webp',pos='50% 38%',theme='light',
  eyebrow='Was Kundinnen erleben',quote=True,
  h='„Deine Legungen waren immer stimmig für mich … Du bist ein liebevoller Mensch.“',
  t='Steffanie',
  cta='Schreib mir und erfahre mehr'),
]
CSS='''@font-face{font-family:Lora;font-weight:500 600;src:url(file://ROOT/fonts/lora-latin.woff2) format("woff2")}
*{box-sizing:border-box;margin:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:Verdana,"DejaVu Sans",sans-serif;color:#4A3222;background:#FFFDF9}
.ph{position:absolute;left:0;top:0;width:1080px;height:760px;overflow:hidden}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.ph::after{content:"";position:absolute;inset:auto 0 0 0;height:90px;background:linear-gradient(transparent,rgba(255,253,249,.0))}
.badge{position:absolute;right:48px;top:48px;background:#FFFDF9;color:#3E2A1C;font:600 40px/1 Lora,serif;padding:20px 30px;border-radius:999px;box-shadow:0 10px 30px rgba(0,0,0,.25);border:3px solid #C9A24A}
.pn{position:absolute;left:0;right:0;top:730px;bottom:0;background:#FFFDF9;border-radius:44px 44px 0 0;padding:54px 64px 0;border-top:6px solid #C9A24A}
.ey{font-size:24px;font-weight:700;color:#A85E38;letter-spacing:.02em;margin-bottom:16px}
h1{font:600 60px/1.08 Lora,Georgia,serif;color:#3E2A1C;margin-bottom:18px}
.q h1{font-weight:500;font-style:italic;font-size:54px;line-height:1.15}
p.t{font-size:27px;line-height:1.5;color:#5A4232;max-width:900px}
.q p.t{font-weight:700;color:#A85E38}
.ft{position:absolute;left:64px;right:64px;bottom:52px;display:flex;align-items:center;gap:30px}
.qr{width:164px;height:164px;padding:12px;background:#fff;border-radius:18px;border:2px solid #EADBC2;flex:none}
.qr svg{width:100%;height:100%;display:block}
.ct b{display:block;font:600 34px/1.15 Lora,serif;color:#3E2A1C;margin-bottom:10px}
.ct span{display:block;font-size:24px;line-height:1.45;color:#5A4232}
.ct .wa{display:inline-block;margin-top:8px;background:#C7794F;color:#fff;font-weight:700;font-size:25px;padding:10px 22px;border-radius:999px}
.br{position:absolute;left:64px;top:690px;z-index:3;background:#FFFDF9;color:#8B5E3C;font:600 22px/1 Lora,serif;padding:12px 22px;border-radius:999px;box-shadow:0 6px 18px rgba(74,50,34,.18)}
.night .pn{background:linear-gradient(180deg,#FBF1DD,#F6E3B4)}
.night .br{background:#FBF1DD}
'''.replace('ROOT',ROOT)
for x in P:
    e=html.escape
    body=f'''<div class="ph"><img src="file://{ROOT}/img/{x['img']}" style="object-position:{x['pos']}"></div>
{f'<div class="badge">{e(x["badge"])}</div>' if x.get('badge') else ''}
<div class="br">Inkas Casa del Lobo · Inka Nitsch</div>
<div class="pn"><div class="ey">{e(x['eyebrow'])}</div><h1>{e(x['h'])}</h1><p class="t">{e(x['t'])}</p></div>
<div class="ft"><div class="qr">{qr}</div><div class="ct"><b>{e(x['cta'])}</b><span>Scan den Code und schau dich um</span><span class="wa">WhatsApp 0176 75957349</span></div></div>'''
    cls=' '.join(c for c in [x['theme'],'q' if x.get('quote') else ''] if c)
    open(f"{SM}/{x['id']}.html",'w',encoding='utf-8').write(f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{cls}">{body}</body></html>')
json.dump([x['id'] for x in P],open(SM+'/ids.json','w'))
