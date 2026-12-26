# Fuller articles (applied once) and pictures for the blog. Run by build.sh from tools/.
import json,re,html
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
I={'proofreading':'cases/doon-po-sa-amin-1','formatting':'work/pulse-preface','design':'work/pulse-poems','cover':'work/starting-again','workbook':'hero-thrive','illustration':'work/little-star-spread','publishing':'work/little-star-paperback','amazon':'work/little-star-ebook'}
f='../content/posts.json';d=json.load(open(f,encoding='utf-8'))
for p in d['posts']:
    p.setdefault('image','')
    if p['title'] in A and not p.get('long'):
        p['body']=A[p['title']];p['summary']=p['body'].split('\n')[0];p['long']=True
json.dump(d,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
exec(open('blog.py').read())
def img(p,cls):
    src=p.get('image') or '/assets/'+I.get(p.get('service'),'work/pulse-title')+'.webp'
    return f'<img class="{cls}" src="{html.escape(src)}" alt="{html.escape(p["title"])}" loading="lazy">'
STYLE='<style>.art{display:block;width:100%;height:190px;padding:0;object-fit:contain;background:#EFE7D8}.card:first-child .art{height:340px}.lead{width:100%;max-height:440px;object-fit:contain;background:#EFE7D8;border-radius:16px}article p{margin:0 0 1.2em}article h2{margin-top:1.6em}</style></head>'
by={slug(p):p for p in posts}
for path in ['../blog/index.html']+[f'../blog/{k}/index.html' for k in by]:
    h=open(path,encoding='utf-8').read()
    h=re.sub(r'(href="/blog/([a-z0-9-]+)">)<div class="art">.*?</div>',lambda m:m[1]+img(by[m[2]],'art'),h)
    k=path.split('/')[-2]
    if k in by: h=h.replace('<article>','<article>'+img(by[k],'lead'),1)
    open(path,'w',encoding='utf-8').write(h.replace('</head>',STYLE,1))
