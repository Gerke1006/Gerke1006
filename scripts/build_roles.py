from pathlib import Path
from portrait_motion import filters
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
.lids,.spark{opacity:0}
@keyframes closeEyes{0%,41%,46%,100%{opacity:0}42%,45%{opacity:1}}
@keyframes shine{0%,100%{opacity:0}50%{opacity:.88}}
@keyframes blink{50%{opacity:0}}
@media(prefers-reduced-motion:no-preference){
.rig0{filter:url(#rig0)}.rig1{filter:url(#rig1)}.rig2{filter:url(#rig2)}
.scene{animation:show 15s infinite linear}
.char{animation:type 15s infinite}
.lids{animation:closeEyes 3.75s linear infinite}
.spark{animation:shine 3s ease-in-out infinite}
.cursor{animation:blink .9s steps(1) infinite}
}
</style>
<clipPath id="art"><path d="M632 0H1400V536H554Z"/></clipPath>
"""
svg+='<defs>'+filters()+'</defs>'
for n in ['cover','night']:
    svg+=f'<image id="{n}" class="{n if n=="cover" else "dark"}" width="1400" height="536" href="{data(n)}"/>'
for i,(name,label) in enumerate([('cover','C++ 开发'),('game','游戏开发'),('agent','Agent 开发')]):
    delay=i*5-15
    svg+=f'<g class="scene {"first" if not i else ""}" style="animation-delay:{delay}s">'
    svg+=f'<g clip-path="url(#art)"><g class="rig{i}">'
    if not i:
        svg+='<use href="#cover"/><use href="#night"/>'
    if i:
        svg+=f'<image clip-path="url(#art)" x="554" width="846" height="536" preserveAspectRatio="xMidYMin slice" href="{data(name)}"/>'
    # Eyelids are drawn in each source illustration's pixel coordinates.
    if i==0:
        svg+="""<g class="lids" transform="translate(900 0)">
        <path fill="#dec2bb" d="M158 170Q167 167 176 174L179 185L165 184Z M201 164Q221 152 237 158L231 175L211 175Z"/>
        <path fill="none" stroke="#494154" stroke-width="2.4" d="M161 176Q170 182 177 181 M205 168Q221 175 235 163"/></g>"""
    elif i==1:
        svg+="""<g transform="translate(554 0) scale(.55078125)">
        <g class="lids"><path fill="#d7b5b3" d="M691 269Q725 246 758 259L764 271L712 284Z M825 253Q853 229 900 245L880 266L835 265Z"/>
        <path fill="#433c51" d="M691 268Q719 281 759 266Q722 289 691 268 M830 255Q862 266 899 245Q869 273 830 255"/></g>
        <path class="spark" fill="#fff" d="M1178 89L1182 110L1196 115L1182 119L1178 140L1174 119L1160 115L1174 110Z"/>
        <circle class="spark" style="animation-delay:-1s" cx="1290" cy="75" r="5" fill="#fff"/></g>"""
    else:
        for j,(x,y) in enumerate([(905,228),(1002,194),(1085,270),(1008,288)]):
            svg+=f'<circle class="spark" style="animation-delay:{-j*.55}s" cx="{554+x*846/1536}" cy="{y*846/1536}" r="4" fill="#fff"/>'
    svg+='</g></g>'
    svg+='<text x="60" y="420">'
    for j,c in enumerate(label):
        svg+=f'<tspan class="char" style="animation-delay:{delay+j*.14:.2f}s">{c}</tspan>'
    svg+=f'<tspan class="char" style="animation-delay:{delay+len(label)*.14:.2f}s"><tspan class="cursor">_</tspan></tspan></text>'
    for k in range(3):
        svg+=f'<rect x="{60+k*54}" y="470" width="42" height="7" rx="3" fill="#8974e6" opacity="{1 if k==i else .3}"/>'
    svg+='</g>'
(root/'roles.svg').write_text(svg+'</svg>',encoding='utf8')

