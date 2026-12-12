from pathlib import Path
from base64 import b64encode
root=Path(__file__).resolve().parents[1]/'assets/hero'
def data(name):
    return 'data:image/webp;base64,'+b64encode((root/(name+'.webp')).read_bytes()).decode()
svg="""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 536" width="1400" height="536">
<title>Gerke · C++ 开发 / 游戏开发 / Agent 开发</title>
<style>
text{font: bold 55px Consolas,'Microsoft YaHei',sans-serif;fill:#514496}
.dark,.scene{opacity:0}.first{opacity:1}
@media(prefers-color-scheme:dark){.dark{opacity:1}text{fill:#cbbaff}}
@keyframes show{0%,33.33%{opacity:1}36%,97.32%{opacity:0}100%{opacity:1}}
@keyframes type{0%,3%{opacity:0}3.1%,100%{opacity:1}}
@keyframes blink{50%{opacity:0}}
@media(prefers-reduced-motion:no-preference){
.scene{animation:show 15s infinite linear}
.char{animation:type 15s infinite}
.cursor{animation:blink .9s steps(1) infinite}
}
</style>
<clipPath id="art"><path d="M632 0H1400V536H554Z"/></clipPath>
"""
for n in ['cover','night']:
    svg+=f'<image class="{n if n=="cover" else "dark"}" width="1400" height="536" href="{data(n)}"/>'
for i,(name,label) in enumerate([('cover','C++ 开发'),('game','游戏开发'),('agent','Agent 开发')]):
    delay=i*5-15
    svg+=f'<g class="scene {"first" if not i else ""}" style="animation-delay:{delay}s">'
    if i:
        svg+=f'<image clip-path="url(#art)" x="554" width="846" height="536" preserveAspectRatio="xMidYMin slice" href="{data(name)}"/>'
    svg+='<text x="60" y="420">'
    for j,c in enumerate(label):
        svg+=f'<tspan class="char" style="animation-delay:{delay+j*.14:.2f}s">{c}</tspan>'
    svg+=f'<tspan class="char" style="animation-delay:{delay+len(label)*.14:.2f}s"><tspan class="cursor">_</tspan></tspan></text>'
    for k in range(3):
        svg+=f'<rect x="{60+k*54}" y="470" width="42" height="7" rx="3" fill="#8974e6" opacity="{1 if k==i else .3}"/>'
    svg+='</g>'
(root/'roles.svg').write_text(svg+'</svg>',encoding='utf8')
