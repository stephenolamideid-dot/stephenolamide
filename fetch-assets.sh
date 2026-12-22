#!/bin/sh
# Run once: downloads your portrait from Base44 into /assets and points the site at it.
set -e
B=https://media.base44.com/images/public/6aaa75d04f54c5cf115da112
mkdir -p assets
curl -fL "$B/90bb96d89_1e8b64f0-f09e-4ab4-b264-56fc75fca842_removalai_preview.png" -o assets/portrait.png
for f in index.html content/site.json; do
  sed -i.bak "s#$B/[^\"]*removalai_preview.png#/assets/portrait.png#g" "$f"; rm -f "$f.bak"
done
echo "Done. Commit assets/portrait.png, index.html and content/site.json."
