import random
random.seed(5)
LEAF="M0 0 C 8 -12, 28 -15, 42 -4 C 30 5, 12 7, 0 0 Z"
MARK='<circle cx="100" cy="100" r="88" fill="none" stroke="#E8B44A" stroke-width="7"/><path d="M100 160C100 120 100 90 100 52" stroke="#E8B44A" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M100 118C78 112 64 96 62 72C84 76 98 92 100 118Z" fill="#E8B44A"/><path d="M100 96C122 90 136 74 138 50C116 54 102 70 100 96Z" fill="#F4EFE3"/><path d="M100 140C80 136 70 124 68 106C86 108 98 120 100 140Z" fill="#F4EFE3" opacity=".9"/>'
def stars(n, top=70, avoid=()):
    pts=[]
    while len(pts)<n:
        x,y=random.uniform(1,99),random.uniform(1,top)
        if any(a<=x<=c and b<=y<=d for a,b,c,d in avoid): continue
        pts.append((x,y))
    return '<div class="stars" aria-hidden="true">'+''.join(f'<i style="left:{x:.1f}%;top:{y:.1f}%;animation-delay:{random.uniform(0,4.5):.1f}s;transform:scale({random.choice([.6,.8,1,1.3])})"></i>' for x,y in pts)+'</div>'
def flower(x,y,s,delay):
    pet=''.join(f'<ellipse rx="6" ry="12" cy="-11" transform="rotate({a})" fill="#F6E7C3"/>' for a in (0,72,144,216,288))
    return f'<g transform="translate({x} {y}) scale({s})"><g class="bloom" style="animation-delay:{delay}s">{pet}<circle r="6" fill="#E9B24C"/></g></g>'
def leaf(x,y,flip,rot,sc,col,delay):
    f=' scale(-1 1)' if flip else ''
    return f'<g transform="translate({x} {y}){f} rotate({rot}) scale({sc})"><path class="leaf" style="animation-delay:{delay}s" d="{LEAF}" fill="{col}"/></g>'
hero_plant=f'''<svg viewBox="0 0 340 380" role="img" aria-label="A plant growing from a seed: roots from food, leaves from movement, flowers from focus, a warm glow from rest">
<defs><radialGradient id="halo"><stop offset="0" stop-color="#E9C77E" stop-opacity=".55"/><stop offset="1" stop-color="#E9C77E" stop-opacity="0"/></radialGradient></defs>
<circle class="halo" cx="170" cy="100" r="120" fill="url(#halo)"/>
<ellipse cx="170" cy="303" rx="150" ry="13" fill="rgba(0,0,0,.38)"/>
<g stroke="#D69A52" stroke-width="1.6" fill="none" stroke-linecap="round" opacity=".8">
<path class="grow-root" d="M170 302 C 168 318, 152 328, 132 338"/><path class="grow-root" style="animation-delay:.35s" d="M170 302 C 173 320, 190 330, 212 334"/><path class="grow-root" style="animation-delay:.55s" d="M156 324 C 150 332, 146 344, 144 354"/><path class="grow-root" style="animation-delay:.6s" d="M186 324 C 194 334, 198 344, 204 354"/><path class="grow-root" style="animation-delay:.4s" d="M170 304 L 170 346"/></g>
<g class="sway">
<path class="grow-stem" d="M170 300 C 165 255, 178 222, 170 182 C 163 150, 175 120, 170 92" stroke="#7FC79A" stroke-width="3.6" fill="none" stroke-linecap="round"/>
{leaf(171,268,False,-28,1.15,"#D4A64A",1.0)}{leaf(168,240,True,-24,1.1,"#3E9A63",1.3)}{leaf(171,208,False,-30,1,"#2F7A4E",1.6)}{leaf(168,176,True,-26,.9,"#CFE0C9",1.9)}{leaf(171,146,False,-34,.7,"#3E9A63",2.2)}{leaf(168,124,True,-30,.5,"#D4A64A",2.4)}
<path class="grow-stem" style="stroke-dasharray:40;stroke-dashoffset:40;animation-delay:2.4s;animation-duration:.6s" d="M171 146 C 182 142, 190 138, 196 132" stroke="#7FC79A" stroke-width="2" fill="none"/>
{flower(170,90,1,2.6)}{flower(196,132,.6,3.0)}
</g>
<g fill="#F6D88E"><circle class="mote" cx="130" cy="280" r="1.8" style="animation-delay:3.2s"/><circle class="mote" cx="214" cy="260" r="1.4" style="animation-delay:4.6s"/><circle class="mote" cx="180" cy="290" r="1.6" style="animation-delay:6s"/><circle class="mote" cx="150" cy="250" r="1.2" style="animation-delay:7.2s"/></g>
<g stroke="rgba(241,238,229,.35)" stroke-width="1" fill="none"><path d="M200 84 L 262 64"/><path d="M190 214 L 262 200"/><path d="M150 334 L 80 334"/><path d="M220 40 L 262 22"/></g>
</svg>'''
def mini(avg, grown, dark=True):
    if grown: h=36; leaves=4
    elif avg>0.05: h=8+avg*22; leaves=round(avg*3)
    else: h=0; leaves=0
    stem="#7FC79A"; cols=["#3E9A63","#D4A64A","#7FC79A","#CFE0C9"]
    s='<svg viewBox="0 0 60 60" aria-hidden="true"><ellipse cx="30" cy="51" rx="18" ry="3" fill="rgba(0,0,0,.4)"/>'
    if h==0:
        s+='<ellipse cx="30" cy="49" rx="3.5" ry="2.5" fill="#6B5640"/>'
    else:
        s+=f'<path d="M30 50 C 28 {50-h*.4:.1f}, 33 {50-h*.7:.1f}, 30 {50-h:.1f}" stroke="{stem}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
        for j,f in enumerate([.3,.52,.72,.88][:leaves]):
            fl=' scale(-1 1)' if j%2 else ''
            s+=f'<g transform="translate(30 {50-h*f:.1f}){fl} rotate(-29) scale(.32)"><path d="{LEAF}" fill="{cols[j]}"/></g>'
        if grown:
            pet=''.join(f'<ellipse rx="6" ry="12" cy="-11" transform="rotate({a})" fill="#F6E7C3"/>' for a in (0,72,144,216,288))
            s+=f'<g transform="translate(30 {50-h:.1f}) scale(.36)"><circle r="24" fill="rgba(233,199,126,.35)"/>{pet}<circle r="6" fill="#E9B24C"/></g>'
    return s+'</svg>'
# 35 days: a realistic month, a 12-day streak ending yesterday, today in progress
pattern=[]
for i in range(35):
    if i==34: pattern.append((0.62,False))
    elif i>=22: pattern.append((1,True))
    elif i in (21,14,8): pattern.append((random.choice([0.35,0.5,0.7]),False))
    elif i in (3,4): pattern.append((0,False))
    else: pattern.append((1,True) if random.random()<.72 else (random.uniform(.25,.8),False))
field=''.join(f'<div{" class=\"today\"" if i==34 else ""} title="{"Today, still growing" if i==34 else ("Full plant" if g else ("Partly done" if a>0 else "Rest day"))}"><svg style="display:none"></svg>{mini(a,g).replace("<svg ", f"<svg style=\"transition-delay:{i*0.04:.2f}s\" ",1)}</div>' for i,(a,g) in enumerate(pattern))
field=field.replace('<svg style="display:none"></svg>','')
ICON={
 'nourish':'<path d="M4 12h16a8 8 0 0 1-16 0Z"/><path d="M12 12V6"/><path d="M12 8c1.2-2.2 3.2-3 5.2-2.6-.6 2.2-2.6 3.3-5.2 2.6Z"/>',
 'move':'<circle cx="14.5" cy="4.5" r="1.8"/><path d="M9 21l2.6-5.4 2.9 2.4V22"/><path d="M6.5 11.5 10 8.8l3.6.7 2.4 3"/><path d="M11.6 15.6l1.6-6.2"/>',
 'mind':'<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/><path d="M12 1.5v3M12 19.5v3M1.5 12h3M19.5 12h3"/>',
 'rest':'<path d="M20 14.5A8.2 8.2 0 1 1 9.5 4a6.6 6.6 0 0 0 10.5 10.5Z"/>',
 'book':'<path d="M3 6.5c3-1.5 6-1.5 9 0v13c-3-1.5-6-1.5-9 0Z"/><path d="M21 6.5c-3-1.5-6-1.5-9 0v13c3-1.5 6-1.5 9 0Z"/>',
 'desk':'<rect x="5" y="5" width="14" height="10" rx="1.5"/><path d="M3 19h18"/>',
 'shift':'<circle cx="12" cy="12" r="8.5"/><path d="M12 3.5a8.5 8.5 0 0 0 0 17Z" fill="currentColor"/>',
 'feet':'<path d="M8 3c1.7 0 2.6 2 2.4 4.6-.2 2.2-1 3.4-2.4 3.4S5.8 9.8 5.6 7.6C5.4 5 6.3 3 8 3Z"/><path d="M6 13.5h4"/><path d="M16 9c1.7 0 2.6 2 2.4 4.6-.2 2.2-1 3.4-2.4 3.4s-2.2-1.2-2.4-3.4C13.4 11 14.3 9 16 9Z"/><path d="M14 19.5h4"/>',
 'home':'<path d="M4 11 12 4l8 7"/><path d="M6 10v10h12V10"/><path d="M10 20v-5h4v5"/>',
 'biz':'<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5h6v2M3 12.5h18"/>',
 'sun':'<path d="M3 18h18"/><path d="M7 18a5 5 0 0 1 10 0"/><path d="M12 8.5V5.5M5.6 11.6 4.2 10.2M18.4 11.6l1.4-1.4"/>',
 'gym':'<path d="M6.5 7.5v9M17.5 7.5v9M3.5 10v4M20.5 10v4M6.5 12h11"/>',
}
def ic(name, color, size=24): return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>'
tpl=open('index.tpl.html').read()
out=(tpl.replace('{{HERO_STARS}}',stars(40,75,[(0,12,52,80)])).replace('{{GARDEN_STARS}}',stars(30,90,[(0,10,50,90)])).replace('{{CONTACT_STARS}}',stars(26,90,[(12,15,88,95)]))
   .replace('{{HERO_PLANT}}',hero_plant).replace('{{FIELD}}',field).replace('{{MARK}}',MARK))
import re
out=re.sub(r'\{\{IC:(\w+):([^}:]+)(?::(\d+))?\}\}', lambda m: ic(m.group(1), m.group(2), int(m.group(3) or 24)), out)
open('index.html','w').write(out)
# assets
open('assets/logo.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101C35"/><stop offset=".5" stop-color="#2B3560"/><stop offset="1" stop-color="#6E5A6A"/></linearGradient><radialGradient id="h"><stop offset="0" stop-color="#E9C77E" stop-opacity=".32"/><stop offset="1" stop-color="#E9C77E" stop-opacity="0"/></radialGradient></defs><rect width="200" height="200" rx="44" fill="url(#g)"/><circle cx="100" cy="100" r="80" fill="url(#h)"/><g transform="translate(22 22) scale(.78)">{MARK}</g></svg>')
open('assets/favicon.svg','w').write(open('assets/logo.svg').read())
print('built', len(out))
