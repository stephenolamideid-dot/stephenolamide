# Fuller articles (applied once) and pictures for the blog. Run by build.sh from tools/.
import json,re,html,os,glob,urllib.request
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
A.update({
'How do I design a workbook people actually use?':"""Many workbooks are bought with good intentions and abandoned on page six. Often the questions are fine. The page simply makes writing feel like hard work.
## Start with the person holding the pen
Picture your reader at a kitchen table. Do they have room to answer? Are the instructions clear without you there to explain them? Design for that moment.
## Give handwriting enough space
Lines that look neat on screen can be too tight in print. Leave generous space, and make bigger boxes for questions that need thought.
## Repeat a pattern
When reflection questions, checklists and notes always look the same, the reader stops working out the page and starts using it.
## Mind the binding
Keep writing areas away from the inside edge, where the page curves and is hard to write on.
## Test before you publish
Print a few pages and ask someone to complete them without help. Watch where they pause. Those pauses show you what to fix.""",
'What does an illustrator need for a children’s book?':"""You can see your main character clearly. You know the colour of her shoes and how she frowns. Your illustrator cannot see any of it until you share it.
## Send the finished story
Changing the text after drawing has started can mean changing pictures too. Settle the words first, then split them by page.
## Describe the reader
A book for a two-year-old needs different pictures from one for a child of eight. Say who the book is for.
## Introduce your characters
- Age and personality.
- Clothes and special features.
- How they stand beside one another.
## Show the style you like
Share a few pictures and say what you like about them: the colours, the mood or the amount of detail. Use them as guidance, not as something to copy.
## Agree the look early
Approve character sketches before the full pages. A small change at this stage is far easier than one after twenty pictures.""",
'Why was my KDP paperback file rejected?':"""You press upload, expecting to celebrate, and a warning appears instead. It feels personal, but it is usually a page setup problem that can be fixed.
## The page size does not match
The size of your PDF must suit the trim size and bleed setting you chose.
## Something is too close to the edge
Printed pages are trimmed. Keep text inside the margins, and allow more room near the binding for thicker books.
## Bleed is missing
If a picture should reach the edge of the paper, it must extend past the trim line, usually by 0.125 inches.
## The cover no longer fits
Spine width changes with page count. If you added pages after designing the cover, resize it.
## What to do next
Read the message carefully and note the page it mentions. Fix the source file, export again and check every page in the previewer before you resubmit.""",
'How do I choose Amazon keywords for my book?':"""A reader rarely types your title if they have never heard of it. They type what they want: help with a problem, a kind of story or a gift for someone.
## Think like that reader
Write down the words they might use to describe their need. Plain phrases are often more useful than clever ones.
## Use the search box
Start typing a phrase into Amazon's book search and notice the suggestions. They give you ideas about how people search.
## Check the results
Look at the books that appear. If they are very different from yours, the phrase may attract the wrong people.
## Avoid wasted or risky words
- Do not simply repeat your title.
- Do not use other authors' names.
- Do not add claims such as bestseller.
## Review later
Keywords can be changed. Note what you used and when, so you can judge any change fairly.""",
'How should I prepare my book for proofreading?':"""Sending your book to a proofreader can feel like handing over something fragile. A little preparation helps them look after it.
## Finish your own changes
Read through once more and make any rewrites now. Proofreading works best on text that has stopped moving.
## Put it in one file
Combine your chapters, front matter and author note, so nothing is missed.
## Explain your choices
Tell the proofreader whether you use British or American English. List unusual names, invented words and any style you chose on purpose.
## Turn off the guesswork
Say what the book is, who it is for and when you need it back.
## Plan time to review
When the file returns, go through the changes and questions calmly. You know your meaning better than anyone, and your answers complete the work.""",
'What is a trim size and which should I choose?':"""Pick up three books near you. Their sizes probably differ, and each size changes how the book feels in your hand. That finished size is called the trim size.
## Common choices
- 5 x 8 or 5.5 x 8.5 inches for many novels and memoirs.
- 6 x 9 inches for much nonfiction.
- Larger pages for workbooks and picture books.
## Why it matters
A smaller page usually means more pages, which affects spine width and can affect printing cost.
## How to decide
Look at printed books in your genre. Think about how your reader will use yours: in bed, in a bag or open on a desk.
## Choose early
Interior layout and cover design both depend on the size. Changing it later means redoing work, so settle it before design begins.""",
'Why does my eBook look different on every phone?':"""You send your eBook to a friend, and the page they see is nothing like yours. Do not worry. Most eBooks are meant to adjust.
## Text that flows
Readers can change the font size and screen direction, so there are no fixed pages in a reflowable eBook.
## What causes messy layouts
- Spaces or repeated Enter used to position text.
- Chapter titles formatted by hand.
- Large tables and text boxes.
## Build a clean file
Use heading styles, page breaks between chapters and a clickable contents list. Keep the design simple.
## Preview on several screens
Check a small phone and a tablet. Enlarge the text and look at chapter openings and pictures. Your aim is comfortable reading on each screen, not identical pages.""",
'What goes in the front of a book?':"""Before your first chapter, a reader turns a few quiet pages. Those pages should welcome them in without keeping them waiting.
## The title page
It shows the title, any subtitle and the author name.
## The copyright page
It usually holds the copyright notice, rights statement, edition details and ISBN if you have one.
## Optional pages
- A dedication.
- A contents page.
- A foreword or preface.
## Put thanks in the right place
Long acknowledgements often sit comfortably at the back, so the story starts sooner.
## Check the online sample
Readers may preview the opening pages before buying. Flip through them as a stranger would, and remove anything that does not help the reader begin."""})
# Free photos from unsplash.com (Unsplash License), saved once; the drawing is used if a download fails.
PH={'proofreading':'4OPb72stApI','formatting':'wcLnkIPm-Yc','design':'z48gj4ZFbrc','cover':'EKy2OTRPXdw','workbook':'3qiuE65ky0c','illustration':'IThpmszqH7Y','publishing':'TCQCcL_rpwQ','amazon':'_ctUUa5T92I'}
os.makedirs('../assets/blog/photos',exist_ok=True)
for k,i in PH.items():
    t=f'../assets/blog/photos/{k}.jpg'
    if os.path.exists(t): continue
    try:
        q=urllib.request.Request(f'https://unsplash.com/photos/{i}/download?force=true&w=1200',headers={'User-Agent':'Mozilla/5.0'})
        b=urllib.request.urlopen(q,timeout=30).read()
        if b[:2]!=b'\xff\xd8': raise ValueError('not a picture')
        open(t,'wb').write(b)
    except Exception as e: print('photo',k,e)
f='../content/posts.json';d=json.load(open(f,encoding='utf-8'))
for p in d['posts']:
    p.setdefault('image','')
    if p['title'] in A and not p.get('long'):
        p['body']=A[p['title']];p['summary']=p['body'].split('\n')[0];p['long']=True
json.dump(d,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
exec(open('blog.py').read())
# Own picture first, then assets/blog/<service>.jpg, then any photo in assets/blog. Never portfolio work.
def img(p,cls):
    found=glob.glob(f"../assets/blog/photos/{p.get('service')}.jpg") or glob.glob(f"../assets/blog/{p.get('service')}.*") or sorted(glob.glob('../assets/blog/*.*'))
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
