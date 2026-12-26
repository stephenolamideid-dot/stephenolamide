# Fuller articles (applied once) and pictures for the blog. Run by build.sh from tools/.
import json,re,html,os,glob
A={
'Editing or proofreading: which does your book need?':"""You type the last line, save the file and breathe out. Then the question arrives: does this book need an editor or a proofreader? Many authors use the two words as if they mean the same thing. They do not, and choosing the wrong one can cost you time and money.
## What editing does
Editing looks at how your book works. It asks whether chapters are in the right order, whether an idea is explained clearly and whether a scene drags. An editor may suggest cutting, moving or rewriting whole sections.
## What proofreading does
Proofreading comes at the end. The writing is finished, and someone reads closely for the mistakes that are left: spelling, punctuation, missing words, doubled words and inconsistent names.
## How to decide
- If you are still changing sentences and chapters, you are not ready for proofreading.
- If readers tell you parts are confusing, look at editing first.
- If you have revised and you are happy with the story, choose proofreading.
## The mistake to avoid
Do not proofread first and rewrite afterwards. Every new paragraph can bring new errors with it. Finish the big changes, then polish.""",
'How do I format a book for Amazon KDP?':"""Your manuscript looks fine on your computer. Then you upload it, open the previewer and find blank pages, wandering headings and text hugging the edge. Formatting is what turns a typed document into pages that behave.
## Start with the book size
The trim size is the finished width and height of your paperback. Choose it first, because margins, page count and cover size all depend on it.
## Set up the pages
Use mirrored margins and leave extra room on the inside, where the binding takes some of the page. Use heading styles for chapter titles instead of making each one by hand. It keeps them consistent and helps build your contents page.
## Check the small things
- Page numbers begin where your story begins.
- Chapters start on a new page.
- There are no rows of empty lines used as spacing.
- Fonts are embedded in your final PDF.
## Do not forget the eBook
An eBook is different. Its text moves to fit each screen, so it needs its own file.
Before you publish, go through every page in the KDP previewer. Slow checking now is easier than fixing a live book.""",
'What makes a book interior look professional?':"""Open two books side by side. Within seconds, one feels comfortable and the other feels tiring, even before you read a word. That difference is the interior.
## Readable type
A clear body font at a comfortable size matters more than a decorative one. Keep special fonts for titles and headings, and use them sparingly.
## A steady pattern
Readers learn how your book works in the first chapter. Every chapter should open the same way, with headings in the same place and the same spacing around them. When the pattern holds, the story takes over.
## Room to breathe
Crowded margins make a page feel heavy. Give the text space, especially near the binding.
## Details worth checking
- No single line stranded at the top or bottom of a page.
- Contents entries that match the real page numbers.
- No running header on chapter openings.
## Print a sample
A screen can mislead you. Print a few pages at actual size and read for ten minutes. If your eyes feel comfortable, you are close.""",
'What should a book cover do?':"""A reader is scrolling through a page of tiny book covers. Yours is one of them, about the size of a thumb. In that moment the cover is not being admired. It is being judged: is this the kind of book I want?
## Say what kind of book it is
Colours, lettering and pictures all send signals. A thriller, a devotional and a children's story should not look alike. Study books similar to yours and notice what they share.
## Be readable when small
Shrink your cover on screen. If the title disappears, make it larger or simplify the background behind it.
## Keep one focus
One strong image usually works better than five small ones competing for attention.
## Think beyond the front
- The spine needs to match your final page count.
- The back cover should give a short, clear reason to read.
- Leave space for the barcode.
A good cover does not tell the whole story. It makes the right reader curious enough to look inside."""}
f='../content/posts.json';d=json.load(open(f,encoding='utf-8'))
for p in d['posts']:
    p.setdefault('image','')
    if p['title'] in A and not p.get('long'):
        p['body']=A[p['title']];p['summary']=p['body'].split('\n')[0];p['long']=True
json.dump(d,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
exec(open('blog.py').read())
# Own picture first, then assets/blog/<service>.jpg, then any photo in assets/blog. Never portfolio work.
def img(p,cls):
    found=glob.glob(f"../assets/blog/{p.get('service')}.*") or sorted(glob.glob('../assets/blog/*.*'))
    src=p.get('image') or (found[0][2:] if found else '')
    if not src: return f'<div class="art"></div>' if cls=='art' else ''
    return f'<img class="{cls}" src="{html.escape(src)}" alt="" loading="lazy">'
STYLE='<style>header{background:#EFE7D8;color:#231C1A}header h1{color:#4A161C}.grid{grid-template-columns:repeat(auto-fill,minmax(310px,1fr))}.card:first-child{grid-column:auto}.art,.card:first-child .art{display:block;width:100%;height:auto;aspect-ratio:8/5;padding:0;object-fit:cover}.card>div{padding:18px}.card p{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}.card h2{font-size:24px;margin:.2em 0}.card div::after{content:"Read article →";display:block;color:#95532E;font-weight:700;margin-top:10px}.lead{width:100%;aspect-ratio:8/5;object-fit:cover;border-radius:16px}article p{margin:0 0 1.2em}article h2{margin-top:1.6em}.toc{background:#fff;border:1px solid #E2DBC9;border-radius:12px;padding:8px 24px}.toc a{display:block;color:#95532E}</style></head>'
by={slug(p):p for p in posts}
for path in ['../blog/index.html']+[f'../blog/{k}/index.html' for k in by]:
    h=open(path,encoding='utf-8').read()
    h=re.sub(r'(href="/blog/([a-z0-9-]+)">)<div class="art">.*?</div>',lambda m:m[1]+img(by[m[2]],'art'),h)
    k=path.split('/')[-2]
    if k in by:
        heads=re.findall(r'<h2>(.*?)</h2>',h.split('<div class="cta">')[0].split('<article>')[1])
        for i,t in enumerate(heads): h=h.replace(f'<h2>{t}</h2>',f'<h2 id="s{i}">{t}</h2>',1)
        if heads: h=h.replace('<article>','<article><div class="toc"><p><b>In this article</b></p><p>'+''.join(f'<a href="#s{i}">{t}</a>' for i,t in enumerate(heads))+'</p></div>',1)
    if k in by: h=h.replace('<article>','<article>'+img(by[k],'lead'),1)
    open(path,'w',encoding='utf-8').write(h.replace('</head>',STYLE,1))

# ---- Search visibility: a real HTML page, title and facts for every address ----
S=site;U=S['settings']['site_url'].rstrip('/');E=html.escape
base=open('../index.html',encoding='utf-8').read().replace('https://stephen-olamide2.vercel.app',U)
person={"@context":"https://schema.org","@type":"ProfessionalService","name":"Stephen Olamide Book Services","url":U,"image":U+"/assets/portrait.jpg","email":S['settings']['email'],"telephone":"+"+S['settings']['whatsapp'],"areaServed":"Worldwide","founder":{"@type":"Person","name":"Stephen Olamide"},"sameAs":[v for v in [S['settings'].get('x')] if v],"makesOffer":[{"@type":"Offer","itemOffered":{"@type":"Service","name":v['title'],"url":U+v['href']}} for v in S['services']]}
def ld(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False).replace('</','<\\/')+'</script>'
def ul(a): return '<ul>'+''.join(f'<li>{x}</li>' for x in a)+'</ul>' if a else ''
def qa(f): return ''.join(f'<h3>{E(q["question"])}</h3><p>{E(q["answer"])}</p>' for q in f)
links=ul([f'<a href="{E(v["href"])}">{E(v["title"])}</a>' for v in S['services']]+['<a href="/portfolio">Portfolio</a>','<a href="/blog">Blog</a>','<a href="/about">About</a>','<a href="/contact">Contact</a>'])
def make(path,title,desc,h1,body,faqs=()):
    data=ld(person)
    if faqs: data+=ld({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q['question'],"acceptedAnswer":{"@type":"Answer","text":q['answer']}} for q in faqs]})
    h=base
    for pat,new in [(r'<title>.*?</title>',f'<title>{E(title)}</title>'),(r'<meta name="description"[^>]*>',f'<meta name="description" content="{E(desc[:160])}">'),(r'<meta property="og:title"[^>]*>',f'<meta property="og:title" content="{E(title)}">'),(r'<meta property="og:description"[^>]*>',f'<meta property="og:description" content="{E(desc[:160])}">')]:
        h=re.sub(pat,lambda m:new,h,count=1)
    h=h.replace('</head>',f'<link rel="canonical" href="{U}{path}">{data}</head>',1)
    h=re.sub(r'(<main id="main"[^>]*>)',lambda m:m[1]+f'<div style="max-width:720px;margin:auto;padding:120px 24px"><h1>{E(h1)}</h1>{body}{qa(faqs)}{links}</div>',h,count=1)
    os.makedirs('..'+path,exist_ok=True);open(f'..{path.rstrip("/")}/index.html','w',encoding='utf-8').write(h)
intro=S['hero']['intro']
make('/services','Book services for authors | Stephen Olamide','Proofreading, formatting, design, illustration, publishing and Amazon listing services for authors.','Book services','')
for v in S['services']:
    am=v['id']=='amazon';extra=S.get('amazon',{}) if am else v
    make(v['href'],v['title']+' for authors | Stephen Olamide',v.get('lede',''),v['title'],f'<p>{E(v.get("lede",""))}</p>'+ul([E(x) for x in v.get('includes',[])]),extra.get('faqs',[]))
make('/portfolio','Book design portfolio | Stephen Olamide','Real book case studies, covers, illustrations and interiors.','Portfolio',ul([f'<a href="/portfolio/{p["id"]}">{E(p["title"])}</a>' for p in S['projects']]))
for p in S['projects']: make('/portfolio/'+p['id'],p['title']+' case study | Stephen Olamide',p.get('description') or p.get('specs',''),p['title'],f'<p>{E(p.get("description","") or p.get("specs",""))}</p>')
make('/about','About Stephen Olamide, book designer and proofreader',S['about']['paragraphs'][0],'About Stephen Olamide',''.join(f'<p>{E(x)}</p>' for x in S['about']['paragraphs']))
make('/contact','Contact Stephen Olamide about your book','Send your book details for a quote.','Contact',f'<p>Email {E(S["settings"]["email"])} or WhatsApp +{E(S["settings"]["whatsapp"])}.</p>')
make('/','Book Proofreading, Formatting & Cover Design | Stephen Olamide',intro,S['hero']['headline'],f'<p>{E(intro)}</p>',S.get('faqs',[]))
m=open('../sitemap.xml').read()
open('../sitemap.xml','w').write(m.replace('</urlset>',''.join(f'<url><loc>{U}/portfolio/{p["id"]}</loc></url>' for p in S['projects'])+'</urlset>'))
open('../llms.txt','w',encoding='utf-8').write(f"# Stephen Olamide: book services for authors\n\n{intro}\n\n## Services\n"+''.join(f"- [{v['title']}]({U}{v['href']}): {v.get('lede','')}\n" for v in S['services'])+f"\n## Contact\n{S['settings']['email']}, WhatsApp +{S['settings']['whatsapp']}\n")
