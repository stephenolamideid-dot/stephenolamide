# Run by build.sh from tools/. Writes a real HTML page for every post dated today or earlier.
import json,html,re,shutil,datetime,os
site=json.load(open('../content/site.json',encoding='utf-8'));url=site['settings']['site_url'].rstrip('/');E=html.escape
posts=sorted([p for p in json.load(open('../content/posts.json',encoding='utf-8'))['posts'] if p['title'] and p['date']<=str(datetime.date.today())],key=lambda p:p['date'],reverse=True)
slug=lambda p:re.sub(r'[^a-z0-9]+','-',p['title'].lower()).strip('-')
def page(path,title,desc,body):
    os.makedirs('..'+path,exist_ok=True)
    open(f'..{path}/index.html','w',encoding='utf-8').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}{path}"><style>@font-face{{font-family:C;src:url(/assets/fonts/libre-caslon-display-latin-400-normal.woff2)}}@font-face{{font-family:F;src:url(/assets/fonts/figtree-latin-wght-normal.woff2)}}body{{margin:0;background:#F5EFE4;color:#231C1A;font:18px/1.7 F,sans-serif}}main,nav{{max-width:720px;margin:auto;padding:24px}}h1,h2{{font-family:C,serif;font-weight:400;color:#4A161C;line-height:1.2}}h1{{font-size:2.4rem}}a{{color:#95532E}}</style></head><body><nav><a href="/">{E("Stephen Olamide")}</a> · <a href="/blog">Blog</a> · <a href="/contact">Contact</a></nav><main>{body}</main></body></html>')
def md(t):
    o=''
    for l in t.split('\n'):
        o+=f'<h2>{E(l[3:])}</h2>' if l.startswith('## ') else f'<ul><li>{E(l[2:])}</li></ul>' if l.startswith('- ') else f'<p>{E(l)}</p>' if l.strip() else ''
    return o.replace('</ul><ul>','')
shutil.rmtree('../blog',ignore_errors=True)
page('/blog','Book publishing blog | Stephen Olamide','Answers to authors’ questions on editing, formatting, design and Amazon.','<h1>Blog</h1>'+''.join(f'<h2><a href="/blog/{slug(p)}">{E(p["title"])}</a></h2><p>{E(p["summary"])}</p>' for p in posts))
svc={s['id']:s for s in site['services']}
for p in posts:
    s=svc.get(p.get('service'))
    more=f'<p><a href="{E(s["href"])}">See my {E(s["title"])} service</a></p>' if s else ''
    page('/blog/'+slug(p),p['title'],p['summary'],f'<h1>{E(p["title"])}</h1><p>{p["date"]}</p>{md(p["body"])}{more}<p><a href="/contact">Ask about your book</a></p>')
paths=['/','/services','/portfolio','/about','/contact','/blog']+[s['href'] for s in site['services']]+['/blog/'+slug(p) for p in posts]
open('../sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{url}{x}</loc></url>' for x in paths)+'</urlset>')
open('../robots.txt','w').write(f'User-agent: *\nDisallow: /admin\nSitemap: {url}/sitemap.xml\n')
