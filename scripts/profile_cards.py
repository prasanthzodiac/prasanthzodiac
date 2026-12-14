"""Build local SVGs from the profile workflow's contributions and public repo languages."""
import json
from collections import Counter
from datetime import date
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen
import os

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'art'
PINK = '#ffb2ce'
PEACH = '#ffbc96'
LILAC = '#cbb1ff'
WHITE = '#faf0fc'
MUTED = '#c3bdd5'
ACCENTS = [PINK, LILAC, PEACH, '#8fd8d7', '#9eb8ff', '#9995ad']


def api(endpoint):
    headers = {'User-Agent': 'prasanthzodiac-profile'}
    token = os.environ.get('GITHUB_TOKEN')
    if token:
        headers['Authorization'] = f'Bearer {token}'
    with urlopen(Request('https://api.github.com/' + endpoint, headers=headers), timeout=20) as r:
        return json.load(r)


def txt(x,y,text,fill=WHITE,size=16,bold=False,anchor='start'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{fill}" font-weight="{700 if bold else 400}">{escape(str(text))}</text>'


def card(name,height,description,content):
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 {height}" width="620" height="{height}">
<title>{escape(description)}</title>
<rect x="1" y="1" width="618" height="{height-2}" rx="14" fill="#151622" stroke="#54435e"/>
<g font-family="DejaVu Sans,Arial,sans-serif">{content}</g>
</svg>"""
    (OUT / (name + '.svg')).write_text(svg, encoding='utf8')


def activity(data):
    days=data['days']
    if len(days)<84 or not any(d['count'] for d in days):
        raise ValueError("Contribution data unavailable, keeping previous cards")
    counts=[sum(d['count'] for d in days[i:i+7]) for i in range(len(days)-84,len(days),7)]
    end=date.fromisoformat(days[-1]['date'])
    year=f"{len(days)} days to {end:%d %b %Y}"
    s=txt(26,35,'GitHub activity',PINK,20,True) + txt(593,35,year,MUTED,15,False,'end')
    for x,n,label in [(26,data['total_contributions'],'contributions'),(236,data['active_days'],'active days'),(425,data['longest_streak']['length'],'best streak (days)')]:
        s+=txt(x,86,n,WHITE,35,True)+txt(x,110,label,MUTED)
    s+='<path d="M26 132H594" stroke="#393349"/>'
    s+=txt(26,160,'Last 12 weeks',WHITE,17,True)
    s+=txt(594,160,f"{sum(counts)} contributions",MUTED,15,False,'end')
    for i,n in enumerate(counts):
        h=round(55*n/max(max(counts),1))
        color=PINK if n==max(counts) else '#ac8bda'
        s+=f'<rect x="{26+48*i}" y="{239-h}" rx="3" width="39" height="{h+3}" fill="{color if n else "#484059"}"/>'
        if n:s+=txt(45+48*i,232-h,n,MUTED,13,False,'middle')
    card('activity',264,'GitHub contributions and activity over time',s)


def languages():
    repos=[]
    for page in range(1,101):
        batch=api(f'users/prasanthzodiac/repos?type=owner&per_page=100&page={page}')
        repos.extend(r for r in batch if not r['fork'] and not r['private'])
        if len(batch)<100:break
    counts=Counter(r['language'] for r in repos if r['language'])
    total=sum(counts.values())
    if not total:raise ValueError('Missing language data')
    pairs=counts.most_common()
    if len(pairs)>6:pairs=pairs[:5]+[('Other',sum(n for _,n in pairs[5:]))]
    s=txt(26,36,'Primary languages',PINK,20,True)+txt(594,36,f'Across {total} public repositories',MUTED,15,False,'end')
    x=26
    for i,(lang,count) in enumerate(pairs):
        width=568*count/total
        color=ACCENTS[i]
        s+=f'<rect x="{x:.2f}" y="57" width="{width:.2f}" height="13" fill="{color}"/>'
        x+=width
        xx=32+292*(i%2)
        yy=103+32*(i//2)
        s+=f'<circle cx="{xx}" cy="{yy-6}" r="6" fill="{color}"/>'
        s+=txt(xx+17,yy,lang)+txt(xx+235,yy,f'{count} · {count/total:.0%}',MUTED,16,False,'end')
    card('languages',194,'Primary languages of public repositories, excluding forks',s)


if __name__ == '__main__':
    activity(json.loads((ROOT/'data'/'contributions.json').read_text(encoding='utf8')))
    languages()
