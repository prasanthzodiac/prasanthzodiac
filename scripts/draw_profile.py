# Original pixel artwork for Prasanth's profile. Run from the repo root.
from pathlib import Path
from html import escape
from random import Random
from itertools import groupby

OUT = Path(__file__).resolve().parents[1]/'art'
OUT.mkdir(exist_ok=True)

def render(name,w,h,desc,body):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img"><title>{escape(desc)}</title>\n{body}\n</svg>\n'
    (OUT/f'{name}.svg').write_text(svg,encoding='utf8')

def star(x,y,c,r):
    return f'<path transform="translate({x} {y}) scale({r})" fill="{c}" d="M-1-4h2v3h3v2h-3v3h-2v-3h-3v-2h3z"/>'

def scene(bottom=False):
    rng=Random(127)
    s="""<defs>
<linearGradient id="dusk" x1="0" x2=".94" y1="0" y2=".24">
<stop stop-color="#16182d"/><stop offset=".39" stop-color="#493665"/>
<stop offset=".73" stop-color="#a95d92"/><stop offset="1" stop-color="#ffab92"/></linearGradient>
</defs>
<style>@keyframes glint{0%,100%{opacity:.22}55%{opacity:1}}@media(prefers-reduced-motion:no-preference){.lights{animation:glint 3.5s ease infinite alternate}}</style>"""
    if not bottom:s+='<g transform="translate(0 98) scale(1 -1)">'
    s+='<path fill="url(#dusk)" d="M0 41 Q160 88 371 47 T900 17V100H0Z"/>'
    s+='<path fill="#fa98bb" opacity=".3" d="M0 65 Q280 17 496 56 T900 38V100H0Z"/>'
    s+='<path fill="#4d305c" opacity=".57" d="M0 64 Q190 36 414 72 T900 35V100H0Z"/>'
    s+='<path fill="#251e41" d="M0 70 Q210 108 489 65 T900 72 V100H0Z"/>'
    s+='<path fill="#121526" d="M0 87 Q230 59 432 85 T900 70V100H0Z"/>'
    if bottom:
        s+='<g fill="#121526">'
        for start,end in [(0,236),(675,900)]:
            for x in range(start,end,12):
                y=rng.randrange(54,82)
                s+=f'<rect x="{x}" y="{y}" width="12" height="{100-y}"/>'
                if rng.random()<.22:s+=f'<path d="M{x+4} {y}v-9h2v9z"/>'
                for i in range(2):
                    if rng.random()<.7:s+=f'<path fill="{rng.choice(["#ffc29c","#9e82c5","#fa8eb3"])}" d="M{x+3+5*i} {y+5}h2v3h-2z"/>'
        s+='</g>'
    else:s+='</g>'
    s+='<g class="lights">'
    for i in range(39):
        x=rng.randrange(6,893)
        y=rng.randrange(9,30 if x<410 else 48)
        if bottom:y=100-y
        s+=star(x,y,'#ffecdb',rng.choice([.22,.26,.3,.48,.84]))
    s+='</g>'
    render('nightfall' if bottom else 'daybreak',900,98,'Coimbatore at dusk' if bottom else 'Dusk above the hills',s)

scene()
scene(True)
palette=dict(k='161323',b='302338',h='45304a',a='65445d',p='bf6c4e',s='ea936a',l='ffc28d',w='fff1d9',r='e86868',v='885cac',d='493770',m='c18fe2',c='83dddc',t='58668e',n='343956',g='929cbe',f='ffb6ca',o='ff8c82')
def pix(rows,x=0,y=0):
    chunks={}
    for i,row in enumerate(rows.strip('\n').splitlines()):
        j=0
        for ch,run in groupby(row):
            n=len(list(run))
            if ch!='.':chunks.setdefault(ch,[]).append(f'M{x+j} {y+i}h{n}v1h-{n}z')
            j+=n
    return ''.join(f'<path fill="#{palette[ch]}" d="{"".join(ds)}"/>' for ch,ds in chunks.items())
head=pix("""
.........kkkkk...kk..........
......kkkbhhhbkkkhbkk........
....kkbhhhbhhhbhbhhhbk.......
...kbhhaahhhhhhhhhhhhbkk.....
..kbhahhhbbhhhbhhhhaahbbk....
...kbhhbbbhbhhhhhbhhhhbkk....
..kbhbbhhbbbhhbbhbhbbbbbhk...
.kbhbbbhbbbhbbbhhbbhhbbbk....
.kkhbbhbbbhbbbkbhhbbhbbbkk...
.kbhbhbbbkbbkskkbbkbbhbbbk...
.kbbbkbbkbbksssskbbkkbbbbk...
..kbbkbksbkssllsskksskbbk....
..kbbkksssslllllsssssskbk....
..kkbkspppsllllllspppskbk....
...kkssssssllllllsssssskk....
...kpssssllllllllllsssspk....
...kpssssllllllllllsssspk....
...kpssssllllssllllsssspk....
...kkssslllllsslllllssskk....
....kprrssssllllsssssrrk.....
.....kpssssksllsksssspk......
......kkpssskkkkssspkk.......
........kkppssssppkk.........
..........kkppppkk...........
""",7,2)
eyes=pix("""
kkk.....kkk
kwk.....kwk
kkk.....kkk
""",15,17)
band=pix("""
..........kkkkkkkk..........
.......kkkmmmmmmmmkkk.......
.....kkmmvvkkkkkkvvmmkk.....
....kmvvkk........kkvvmk....
...kmvkk............kkvmk...
..kmvk................kvmk..
.kmvk..................kvmk.
.kmvk..................kvmk.
kmvk....................kvmk
kmvk....................kvmk
kmvk....................kvmk
""",7,1)
cup=pix("""
.kkkk.
kmvvdk
kmvddk
kmvddk
kmvddk
kvvddk
.kvdk.
..kk..
""",6,14)
body=pix("""
.........kkkkkkkk.........
......kkkmvppppvmkkk......
....kkmmvvvksskvvvmmkk....
...kmvvvvvvvkkvvvvvvvmk...
..kmvvvvdvvvddvvvdvvvvmk..
..kmvvvddvwvvvvwvddvvvmk..
.kmvvvvddvwvvvvwvddvvvvmk.
.kmvvvvddvwvvvvwvddvvvvmk.
.kmvvvdddvfvvvvfvddvvvvmk.
.kmvddddddddvvvddddddvvdk.
.kvdddddddddddddddddddddk.
.kddddddddddddddddddddddk.
.kkkkkkkkkkkkkkkkkkkkkkkk.
""",8,24)
hand=pix("""
....kk..kk......
...klskklsk.kk..
.kkklskklskklsk.
klsklskklskklsk.
klsklssssssslsk.
klsssssllllsssk.
.ksssllllllsssk.
.kpsslllllssssk.
..kpssssssssspk.
...kppsssssspk..
....kkpppppkk...
.....kmmmmmkk...
.....kmvvvvmk...
.....kvvvvvmk...
.....kdvvvvmk...
.....kddvvmk....
.....kdddddk....
......kkkkk.....
""",27,17)
laptop=pix("""
kkkkkkkkkkkkkkkkkkk....
kgggggggggggggggggtk...
.kttttttttttttttttnk...
.kttttttttttttttttnk...
.ktttttttfftttttttnk...
.kttttttffffttttttnk...
..kttttttffttttttttnk..
..kttttttttttttttttnk..
..kttttttttttttttttnk..
..knnnnnnnnnnnnnnnnnk..
..kgggggggggggggggggggk
...kkkkkkkkkkkkkkkkkkkk
""",1,28)
mug=pix("""
.kkkkkkk..
.kfwwwfk..
.kfwwwfkkk
.kfrrrfk.k
.kfwwwfkkk
.kofffok..
..kkkkk...
""",30,33)

# Custom five-by-seven lettering
letters={'H':[17,17,17,31,17,17,17],'e':[0,0,14,17,31,16,14],'l':[6,2,2,2,2,2,7],'o':[0,0,14,17,17,17,14],',':[0,0,0,0,0,6,4,8],'W':[17,17,17,21,21,21,10],'r':[0,0,22,25,16,16,16],'d':[1,1,15,17,17,17,15],'!':[4,4,4,4,4,0,4]}
def lettering():
    x=0
    s=''
    for ch in 'Hello, World!':
        if ch==' ':x+=3;continue
        for i,value in enumerate(letters[ch]):
            for j in range(5):
                if value & (16 >> j): s+=f'M{x+j} {i}h1v1h-1z'
        x+=5 if ch=='l' else 4 if ch in ',!' else 7 if ch=='W' else 6
    return s
def hero():
    s="""<defs>
    <linearGradient id="sky"><stop stop-color="#242034"/><stop offset="1" stop-color="#121522"/></linearGradient>
    <linearGradient id="type"><stop stop-color="#fff4d7"/><stop offset=".5" stop-color="#ffd2bb"/><stop offset="1" stop-color="#ffc2e3"/></linearGradient>
    </defs>
    <style>
    @keyframes wave{0%,9%,43%,100%{transform:rotate(0)}15%,26%,37%{transform:rotate(13deg)}21%,32%{transform:rotate(-9deg)}}
    @keyframes blink{0%,46%,50%,100%{transform:scaleY(1)}48%{transform:scaleY(.12)}}
    @keyframes pop{0%,100%{opacity:1}50%{opacity:.2}}
    @keyframes type{from{transform:translateX(0)}to{transform:translateX(390px)}}
    @media(prefers-reduced-motion:no-preference){
    .hand{transform-origin:33px 31px;animation:wave 4.8s infinite}
    .eyes{transform-origin:20px 18px;animation:blink 3.9s infinite}
    .sparkle{animation:pop 1.9s ease-in-out infinite}
    .cursor{animation:pop .82s steps(2,end) infinite}
    .type{animation:type 1.65s steps(43,end) both}
    }
    </style>
    <rect x="1" y="1" width="678" height="188" rx="13" fill="url(#sky)" stroke="#594460"/>
    <g transform="translate(28 12) scale(4)" shape-rendering="crispEdges">"""
    s+=body+head+band+cup+f'<g transform="translate(42 0) scale(-1 1)">{cup}</g>'
    s+=f'<g class="eyes">{eyes}</g><g class="hand">{hand}</g>'+laptop+mug
    s+='</g><path stroke="#ac87bc" stroke-width="3" d="M22 172h185"/>'
    s+='<g class="sparkle">'+star(43,48,'#ffc88e',1.8)+star(186,28,'#f7bada',1.4)+star(635,158,'#ffe3ac',1.3)+'</g>'
    s+=star(26,85,'#c7a9f7',.8)+star(171,51,'#ffe3b0',.65)+star(648,41,'#d4a2f5',.84)
    s+='<path d="M218 32v126" stroke="#4c4059" stroke-dasharray="3 6"/>'
    s+=f'<g transform="translate(246 56) scale(5.60)"><path fill="#935779" transform="translate(0 .6)" d="{lettering()}"/><path d="{lettering()}" fill="url(#type)"/></g>'
    s+='<g font-family="Consolas,DejaVu Sans Mono,monospace" font-size="16" fill="#ddb6ff">'
    s+='<text x="247" y="136" fill="#ffb5a2" font-weight="bold">&gt;</text>'
    msg='I turn sketches into apps and AI tools.'
    s+='<clipPath id="line"><rect class="type" x="-120" y="120" width="390" height="22" transform="translate(390 0)"/></clipPath>'
    s+=f'<text clip-path="url(#line)" x="270" y="136" textLength="{9*(len(msg)+1)}" lengthAdjust="spacingAndGlyphs">{escape(msg)}<tspan class="cursor" fill="#ffc197">_</tspan></text>'
    s+='</g>'
    render('hello',680,190,'Hello, World! Prasanth waves from his laptop. '+msg,s)
hero()
