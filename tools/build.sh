#!/bin/sh
# Rebuilds index.html from src/index.src.html: compiles Tailwind (only the classes used) and inlines it.
set -e
cd "$(dirname "$0")"
[ -d node_modules ] || npm install
npx tailwindcss -c tailwind.config.js -i input.css -o /tmp/site.css --minify
python3 - <<'PY'
css=open('/tmp/site.css').read()
src=open('../src/index.src.html',encoding='utf-8').read()
import json
data=json.dumps(json.load(open('../content/site.json',encoding='utf-8')),ensure_ascii=False).replace('</','<\\/')
open('../index.html','w',encoding='utf-8').write(src.replace('/*INLINE_CSS*/',css).replace('/*SITE_DATA*/',data))
exec(open('blog.py').read())
print('built index.html', round(len(src)/1024+len(css)/1024),'KB')
PY
