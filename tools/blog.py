# Run by build.sh from tools/. Writes a real HTML page for every post dated today or earlier.
import json,html,re,shutil,datetime,os
site=json.load(open('../content/site.json',encoding='utf-8'));url=site['settings']['site_url'].rstrip('/');E=html.escape
posts=sorted([p for p in json.load(open('../content/posts.json',encoding='utf-8'))['posts'] if p['title'] and p['date']<=str(datetime.date.today())],key=lambda p:p['date'],reverse=True)
slug=lambda p:re.sub(r'[^a-z0-9]+','-',p['title'].lower()).strip('-')
CSS='@font-face{font-family:C;src:url(/assets/fonts/libre-caslon-display-latin-400-normal.woff2)}@font-face{font-family:F;src:url(/assets/fonts/figtree-latin-wght-normal.woff2)}body{margin:0;background:#FBF8F2;color:#231C1A;font:17px/1.7 F,sans-serif}nav,main,header div,footer{max-width:1080px;margin:auto;padding:20px 24px}nav{display:flex;gap:20px}nav a:first-child{margin-right:auto;font:22px C}a{color:inherit;text-decoration:none}h1,h2,h3{font-family:C,serif;font-weight:400;line-height:1.2;color:#4A161C}header{background:#4A161C;color:#F5EFE4}header div{padding-block:56px}header h1{color:#F5EFE4;font-size:clamp(2.2rem,5vw,3.4rem);margin:8px 0}.chip{display:inline-block;border:1px solid #C67B4E;border-radius:99px;padding:3px 14px;font-size:14px;background:none;cursor:pointer;font-family:F}.chip.on{background:#4A161C;color:#fff}.grid{display:grid;gap:24px;grid-template-columns:repeat(auto-fill,minmax(290px,1fr))}.card{background:#fff;border:1px solid #E2DBC9;border-radius:16px;overflow:hidden;transition:.3s}.card:hover{transform:translateY(-5px);box-shadow:0 20px 40px -22px #0006}.art{height:130px;background:linear-gradient(135deg,#4A161C,#C67B4E);display:flex;align-items:flex-end;padding:16px;color:#fff;font:24px C}.card div+div{padding:18px}.card:first-child{grid-column:1/-1}.card:first-child .art{height:230px;font-size:40px}article{max-width:720px;margin:auto;font-size:19px}.cta{background:#F5EFE4;border-radius:16px;padding:28px;margin:32px 0}.btn{display:inline-block;background:#C67B4E;border-radius:99px;padding:10px 22px;font-weight:700}[hidden]{display:none!important}'
def page(path,title,desc,body):
    os.makedirs('..'+path,exist_ok=True)
    open(f'..{path}/index.html','w',encoding='utf-8').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}{path}"><style>{CSS}</style></head><body><nav><a href="/">Stephen Olamide</a><a href="/services">Services</a><a href="/blog">Blog</a><a href="/contact">Contact</a></nav>{body}<footer><a href="/">Home</a> · <a href="/privacy">Privacy</a></footer></body></html>')
def md(t):
    o=''
    for l in t.split('\n'):
        o+=f'<h2>{E(l[3:])}</h2>' if l.startswith('## ') else f'<ul><li>{E(l[2:])}</li></ul>' if l.startswith('- ') else f'<p>{E(l)}</p>' if l.strip() else ''
    return o.replace('</ul><ul>','')
shutil.rmtree('../blog',ignore_errors=True)
svc={s['id']:s for s in site['services']}
cat=lambda p:svc.get(p.get('service'),{}).get('title','Publishing')
mins=lambda p:max(1,round(len(p['body'].split())/200))
card=lambda p:f'<a class="card" data-c="{E(cat(p))}" href="/blog/{slug(p)}"><div class="art">{E(cat(p))}</div><div><h2>{E(p["title"])}</h2><p>{E(p["summary"])}</p><small>{p["date"]} · {mins(p)} min read</small></div></a>'
hero=lambda k,h,t:f'<header><div><small>{k}</small><h1>{E(h)}</h1><p>{E(t)}</p></div></header>'
chips=''.join(f'<button class="chip" data-k="{E(c)}">{E(c)}</button> ' for c in sorted({cat(p) for p in posts}))
page('/blog','Self-publishing blog | Stephen Olamide','Plain answers for authors on editing, formatting, covers and Amazon.',hero('<a href="/">Home</a> / Blog','Self-publishing tips for authors.','Plain answers on editing, formatting, covers and getting your book onto Amazon.')+f'<main><p><button class="chip on" data-k="">All</button> {chips}</p><div class="grid">{"".join(map(card,posts))}</div></main><script>document.querySelectorAll("[data-k]").forEach(b=>b.onclick=()=>{{document.querySelectorAll("[data-k]").forEach(x=>x.classList.toggle("on",x===b));document.querySelectorAll(".card").forEach(c=>c.hidden=b.dataset.k&&c.dataset.c!==b.dataset.k)}})</script>')
for p in posts:
    s=svc.get(p.get('service'));rel=''.join(map(card,[x for x in posts if x is not p][:3]))
    link=s['href'] if s else '/services'
    page('/blog/'+slug(p),p['title'],p['summary'],hero(f'<a href="/blog">Blog</a> / {E(cat(p))}',p['title'],f'{p["date"]} · {mins(p)} min read')+f'<main><article>{md(p["body"])}<div class="cta"><h3>Need help with your book?</h3><a class="btn" href="{E(link)}">See the service</a> <a href="/contact">Ask a question</a></div></article><h2>Keep reading</h2><div class="grid">{rel}</div></main>')
paths=['/','/services','/portfolio','/about','/contact','/blog']+[s['href'] for s in site['services']]+['/blog/'+slug(p) for p in posts]
open('../sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{url}{x}</loc></url>' for x in paths)+'</urlset>')
open('../robots.txt','w').write(f'User-agent: *\nDisallow: /admin\nSitemap: {url}/sitemap.xml\n')
