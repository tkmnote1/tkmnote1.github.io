from pathlib import Path
import json, re, shutil, html, email.utils, datetime
import mistune
from xml.etree.ElementTree import Element, SubElement, ElementTree
ROOT=Path(__file__).resolve().parents[1]; CONTENT=ROOT/'content'; OUT=ROOT/'docs'; OUT.mkdir(exist_ok=True)
s=json.loads((CONTENT/'site.json').read_text()); e=html.escape
nav=[('home','Home'),('research','Research'),('projects','Projects'),('publications','Publications'),('notes','Notes'),('reading','Reading'),('journal','Journal'),('cv','CV')]
status=json.loads((CONTENT/'research-status.json').read_text())['focus']
def href(slug):return 'index.html' if slug=='home' else slug+'.html'
md=mistune.create_markdown(escape=True,plugins=['table','strikethrough'])
# Protect TeX before Markdown parsing, then restore escaped delimiters for MathJax.
def render(raw):
    maths=[]
    def keep(m):
        maths.append(m.group(0));return f'MATHPLACEHOLDER{len(maths)-1}END'
    raw=re.sub(r'\$\$[\s\S]+?\$\$|(?<!\$)\$[^\n$]+?\$(?!\$)',keep,raw)
    result=md(raw)
    for i,t in enumerate(maths):
        display=t.startswith('$$'); inner=t[2:-2] if display else t[1:-1]
        result=result.replace(f'MATHPLACEHOLDER{i}END', ('<span class="math-block">\\['+e(inner)+'\\]</span>') if display else '\\('+e(inner)+'\\)')
    return result
pages={p.stem:p.read_text() for p in sorted(CONTENT.glob('*.md'))}
def title(k):return pages[k].splitlines()[0].removeprefix('# ')
def parent(k):
    if k.startswith('note-') or k=='library':return 'notes'
    if k in ('current-research','roadmap','timeline','open-questions'):return 'research'
    if k.startswith('journal-'):return 'journal'
    if k not in dict(nav):return 'projects'
    return k

def layout(k,body):
    name=e(s['name']); current=parent(k); label=title(k) if k!='home' else s['tagline']; desc=s['bio'] if k=='home' else re.sub(r'\*','',next(iter(pages[k].split('\n\n')[1:]),title(k)))[:155]
    links=''.join(f'<a href="{href(a)}"'+(' aria-current="page"' if a==current else '')+f'>{b}</a>' for a,b in nav)
    canonical=s['url'].rstrip('/')+('/' if k=='home' else '/'+href(k))
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(label)} | {name}</title><meta name="description" content="{e(desc,quote=True)}"><link rel="canonical" href="{e(canonical)}"><link rel="alternate" type="application/rss+xml" title="Research journal" href="feed.xml"><link rel="stylesheet" href="assets/style.css?v=2.0"><link rel="icon" href="assets/icon.svg" type="image/svg+xml"><script>window.MathJax={{tex:{{inlineMath:[['\\\\(','\\\\)']],displayMath:[['\\\\[','\\\\]']]}}}};</script><script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script><script defer src="assets/search-index.js?v=2.0"></script><script defer src="assets/site.js?v=2.0"></script></head><body><a class="skip" href="#main">Skip to content</a><header><div class="wrap header-inner"><a class="brand" href="index.html">{name}<span style="color:var(--accent)">.</span></a><nav class="nav" aria-label="Main navigation">{links}</nav><button type="button" class="theme" id="theme" aria-label="Toggle dark mode">Dark mode</button></div></header><main class="wrap" id="main">{body}</main><footer><div class="wrap foot"><span>© {s['updated'][:4]} {name} · Updated {s['updated']} · Living academic portfolio v{e(s.get('version','2.0'))}</span><span><a href="https://github.com/{e(s['github'])}">GitHub</a><a href="feed.xml">RSS</a><a href="cv.html">CV</a></span></div></footer></body></html>'''

def card(n,st,k,desc):return f'<article class="research-card"><span class="num">{n}</span><h3>{e(title(k))}</h3><p>{e(desc)}</p><span class="status">{st}</span><a href="{href(k)}">Explore project →</a></article>'
def entry(k,date):return f'<div class="entry"><time>{e(date)}</time><a href="{href(k)}">{e(title(k))}</a></div>'
journals=sorted([k for k in pages if re.fullmatch(r'journal-\d{4}-\d{2}-\d{2}',k)],reverse=True)
notes=[k for k in pages if k.startswith('note-')]
def optional_links():
    links=[]
    for field,label in [('email','Email'),('orcid','ORCID'),('scholar','Google Scholar')]:
        value=s.get(field,'').strip()
        if value:
            target='mailto:'+value if field=='email' else value
            if target.startswith(('https://','mailto:')):links.append(f'<a href="{e(target,quote=True)}">{label} ↗</a>')
    return '<div class="profile-links">'+' · '.join(links)+'</div>' if links else ''
def profile_identity():
    portrait=s.get('portrait','').strip()
    if portrait:
        if portrait.startswith('assets/') and (ROOT/portrait).is_file():
            return f'<div class="identity"><img src="{e(portrait,quote=True)}" alt="{e(s["name"])} portrait"></div>'
        raise ValueError('Portrait must be an existing local asset under assets/')
    return f'<div class="identity" aria-label="{e(s["name"],quote=True)} monogram">KV</div>'
def focus_panel():
    steps=''.join(f'<li class="milestone {e(m["state"].replace(" ","-"))}"><span class="step-dot" aria-hidden="true"></span><strong>{e(m["name"])}</strong><small>{e(m["state"].title())}</small></li>' for m in status['milestones'])
    return f'''<section class="focus-section"><div class="section-head"><h2>Current research</h2><a href="current-research.html">Full overview →</a></div><div class="focus-panel"><div><div class="eyebrow">Active research · {e(status['status'])}</div><h3>{e(status['title'])}</h3><p>{e(status['summary'])}</p><div class="actions"><a class="btn primary" href="current-research.html">Research question</a><a class="btn" href="roadmap.html">View roadmap</a></div></div><div class="milestone-panel"><div class="eyebrow">Research lifecycle</div><ol class="milestones">{steps}</ol><small class="muted">Planning status, not measured experimental progress.</small></div></div></section>'''
def workspace():
    return '''<section><div class="section-head"><h2>Research workspace</h2></div><div class="workspace-grid"><a href="roadmap.html"><strong>Roadmap</strong><span>Milestones and exit criteria</span><b>↗</b></a><a href="timeline.html"><strong>Timeline</strong><span>Documented research decisions</span><b>↗</b></a><a href="open-questions.html"><strong>Open questions</strong><span>Candidate research problems</span><b>↗</b></a><a href="library.html"><strong>Mathematical library</strong><span>Notes and editable Typst sources</span><b>↗</b></a></div></section>'''
affiliation='<p class="affiliation">'+e(s.get('affiliation',''))+'</p>' if s.get('affiliation') else ''
home=f'''<section class="hero"><div><div class="eyebrow">Living academic portfolio / v{e(s.get("version","2.0"))}</div><h1>{e(s['name'])}</h1><div class="kicker">{e(s['tagline'])}</div><p>{e(s['bio'])}</p>{affiliation}{optional_links()}<div class="actions"><a class="btn primary" href="research.html">Explore research</a><a class="btn" href="cv.html">Academic CV</a><a class="btn" href="https://github.com/{e(s['github'])}">GitHub ↗</a></div></div>{profile_identity()}</section>{focus_panel()}<section><div class="section-head"><h2>Research directions</h2><a href="research.html">Research overview →</a></div><div class="cards">{card('01','Active research','weight-space','Permutation symmetry, representation sensitivity and probabilistic reasoning.')}{card('02','Developing direction','inverse-problems','Identifiability, statistical limits and minimax risk.')}{card('03','Exploratory','inverse-games','Recovering preferences and reasoning about strategic agents.')}</div></section>{workspace()}<section class="split"><div><div class="section-head"><h2>Research journal</h2><a href="journal.html">All updates →</a></div>{''.join(entry(k,k.removeprefix('journal-')) for k in journals[:3])}</div><div><div class="section-head"><h2>Mathematical notes</h2><a href="library.html">Browse library →</a></div>{''.join(entry(k,'Study note') for k in ['note-symmetry','note-minimax','note-brier'])}</div></section><section class="about">{render(pages['home'])}</section><section class="site-search"><label for="search">Search this portfolio</label><input type="search" id="search" placeholder="Try minimax, symmetry, or probability" autocomplete="off"><ul class="search-results" id="search-results" aria-live="polite"></ul></section>'''
for k,raw in pages.items():
    if k=='home': body=home
    else:
        if k=='journal': raw=raw.replace('<!-- JOURNAL_INDEX -->','\n'.join(f'- [{j.removeprefix("journal-")} — {title(j)}]({href(j)})' for j in journals))
        if k=='notes': raw=raw.replace('<!-- NOTE_INDEX -->','\n'.join(f'- [{title(n)}]({href(n)})' for n in notes))
        par=parent(k); crumb='<a href="index.html">Home</a> / '+(f'<a href="{href(par)}">{dict(nav)[par]}</a> / ' if par!=k else '')+e(title(k)); button='<button type="button" class="btn print" id="print">Print / save PDF</button>' if k=='cv' else ''
        if k=='cv':
            details=s.get("education_details","").strip()
            raw=raw+("\n## Additional verified education details\n\n"+details+"\n" if details else "")
        body=f'<article class="article {e(k)}"><div class="crumb">{crumb}</div>{button}{render(raw)}</article>'
    (OUT/href(k)).write_text(layout(k,body),encoding='utf8')
shutil.copytree(ROOT/'assets',OUT/'assets',dirs_exist_ok=True)
(OUT/'assets/search-index.js').write_text('window.PORTFOLIO_INDEX='+json.dumps([{'title':title(k),'href':href(k),'text':raw[:16000]} for k,raw in pages.items()],ensure_ascii=False).replace('</','<\\/')+';',encoding='utf8')
(OUT/'.nojekyll').touch(); (OUT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+s['url']+'/sitemap.xml\n')
root=Element('urlset',xmlns='http://www.sitemaps.org/schemas/sitemap/0.9');
for k in pages:SubElement(SubElement(root,'url'),'loc').text=s['url']+('/' if k=='home' else '/'+href(k))
ElementTree(root).write(OUT/'sitemap.xml',encoding='utf-8',xml_declaration=True)
r=Element('rss',version='2.0'); c=SubElement(r,'channel');SubElement(c,'title').text=s['name']+' — Research journal';SubElement(c,'link').text=s['url']+'/journal.html';SubElement(c,'description').text='Curated academic research updates'
for k in journals:
    item=SubElement(c,'item'); link=s['url']+'/'+href(k);SubElement(item,'title').text=title(k);SubElement(item,'link').text=link;SubElement(item,'guid').text=link;SubElement(item,'pubDate').text=email.utils.format_datetime(datetime.datetime.fromisoformat(k.removeprefix('journal-')).replace(tzinfo=datetime.timezone.utc));SubElement(item,'description').text=render(pages[k])
ElementTree(r).write(OUT/'feed.xml',encoding='utf-8',xml_declaration=True)
print(f'Built {len(pages)} pages in {OUT}')
