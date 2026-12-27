#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""blog.html (Nav + JSON-LD), Apps-Katalog (index.html, apps.json, State) für WUMMS!"""
import json, re

SLUG = 'wumms-fussballmanager'
posts = json.load(open('/tmp/blog.json', encoding='utf-8'))
post = posts[0]
assert post['slug'] == SLUG
DESC = 'Comic-Fußballmanager im Browser: zwei Ligen, Pokal, Training, Transfermarkt, Sponsoren – 14 Sprachen.'
print('desc len', len(DESC))

# ── blog.html ─────────────────────────────────────────────────────────────
h = open('/tmp/blog.html', encoding='utf-8').read()
assert 'href="/wumms/"' not in h

d_alt = '<a href="/Cellring/">Cellring</a>'
assert h.count(d_alt) == 1
h = h.replace(d_alt, d_alt + '\n        <a href="/wumms/">WUMMS</a>', 1)

m_alt = '<a href="/Cellring/" onclick="closeMobile()">Cellring</a>'
assert h.count(m_alt) == 1
h = h.replace(m_alt, m_alt + '\n        <a href="/wumms/" onclick="closeMobile()">WUMMS</a>', 1)

mm = re.search(r'(<script type="application/ld\+json" id="ldjson">)(.*?)(</script>)', h, re.S)
d = json.loads(mm.group(2))
URL = 'https://cstrsk.de/blog.html#'
eintrag = dict(d['@graph'][0])
eintrag.update({
    '@type': 'BlogPosting',
    'headline': post['title'],
    'description': post['excerpt'],
    'datePublished': '2026-12-25',
    'dateModified': '2026-12-25',
    'url': URL + post['slug'],
    'keywords': ', '.join(post['tags']),
    'articleSection': post['cat'],
})
if '@id' in eintrag:
    eintrag['@id'] = URL + post['slug']
if 'mainEntityOfPage' in eintrag:
    eintrag['mainEntityOfPage'] = URL + post['slug']
d['@graph'].insert(0, eintrag)
neu = json.dumps(d, ensure_ascii=False, indent=2)
json.loads(neu)
h = h[:mm.start(2)] + neu + h[mm.end(2):]
open('/tmp/blog.html', 'w', encoding='utf-8').write(h)
print('blog.html: Nav 2x, @graph', len(d['@graph']), 'Einträge, erster:', d['@graph'][0]['headline'][:40])

# ── Apps-Katalog (HTML-Array) ─────────────────────────────────────────────
a = open('/tmp/apps-index.html', encoding='utf-8').read()
assert 'wumms' not in a
marker = 'var apps = ['
i = a.find(marker) + len(marker)
entry_js = ('\n  {slug:"%s",name:"WUMMS! Fußballmanager",icon:"⚽",desc:"%s",'
            'tags:["Spiel","Fußball","Manager","Browser","Mehrsprachig"],'
            'cat:"Spiele",url:"https://cstrsk.de/wumms/"},' % (SLUG, DESC))
a = a[:i] + entry_js + a[i:]
open('/tmp/apps-index.html', 'w', encoding='utf-8').write(a)

# ── apps.json + State ─────────────────────────────────────────────────────
eintrag_app = {'slug': SLUG, 'name': 'WUMMS! Fußballmanager', 'icon': '⚽', 'desc': DESC,
               'tags': ['Spiel', 'Fußball', 'Manager', 'Browser', 'Mehrsprachig'],
               'cat': 'Spiele', 'url': 'https://cstrsk.de/wumms/', 'active': True}

for pfad in ('/tmp/apps.json', '/root/.hermes/state/cstrsk-apps.json'):
    liste = json.load(open(pfad, encoding='utf-8'))
    if not any(x.get('slug') == SLUG for x in liste):
        liste.insert(0, dict(eintrag_app))
        json.dump(liste, open(pfad, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(pfad, '->', len(liste), 'Einträge')
