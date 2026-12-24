# Writes today's post with Google's free Gemini tier when nothing is queued for today.
import os,json,datetime,urllib.request
key=os.environ.get('GEMINI_API_KEY');f='content/posts.json';d=json.load(open(f,encoding='utf-8'));today=str(datetime.date.today())
if key and not any(p['date']==today for p in d['posts']):
    ids=['proofreading','formatting','design','cover','workbook','illustration','publishing','amazon'];sv=ids[datetime.date.today().toordinal()%8]
    ask=f"Write a blog post answering one common question authors ask about book {sv}. Plain simple English, 400-500 words, '## ' subheadings and '- ' bullets. No invented facts, statistics, clients, prices or promises. Do not repeat these titles: {[p['title'] for p in d['posts'][-90:]]}. Reply as JSON with keys title, summary, body."
    for model in ['gemini-flash-latest','gemini-3.5-flash-lite']:
        try:
            r=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',data=json.dumps({'contents':[{'parts':[{'text':ask}]}],'generationConfig':{'responseMimeType':'application/json'}}).encode(),headers={'x-goog-api-key':key,'content-type':'application/json'})
            p=json.loads(json.load(urllib.request.urlopen(r,timeout=120))['candidates'][0]['content']['parts'][0]['text'])
            d['posts'].append({'title':p['title'],'date':today,'service':sv,'summary':p['summary'],'body':p['body']})
            json.dump(d,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=2);break
        except Exception as e: print(model,e)
    else: raise SystemExit('No post written')
