# -*- coding: utf-8 -*-
"""Week 17 edition build. Splices the regenerated regions into index.html,
regenerates ROSVAL from the fresh model, and renumbers narration in document order.

Run from the repo root:  python3 -I gen/build17.py
"""
import io, json, re, sys, os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
ROOT=os.path.dirname(HERE)
import front17, story17, fic17
from data17 import *

IDX=os.path.join(ROOT,'index.html')
s=io.open(IDX,encoding='utf-8').read()
orig_len=len(s)

def region(tag):
    a=s.index('<!--%s:START-->'%tag); b=s.index('<!--%s:END-->'%tag)
    return a,b

def splice(src, tag, new):
    """Replace START..END exclusive of the END marker itself."""
    a=src.index('<!--%s:START-->'%tag); b=src.index('<!--%s:END-->'%tag)
    return src[:a]+new+src[b:]

# ---- 1. carry the existing figures forward, with rewritten captions -------------
a,b=region('FRONT')
front=s[a:b]
m=re.search(r'<figure class="illo"><img src="data:image/jpeg;base64,[A-Za-z0-9+/=]+"[^>]*>'
            r'<figcaption>.*?</figcaption></figure>', front, re.S)
lead=m.group(0)
lead=re.sub(r'<figcaption>.*?</figcaption>',
  '<figcaption>The semi&ndash;finals, as this paper drew them a week ago &middot; two of these four are '
  'still standing &middot; illustration, not a photograph</figcaption>', lead, flags=re.S)
lead=re.sub(r'alt="[^"]*"',
  'alt="Illustration: a long hall split by a shaft of light, with two pairs of men on either side, '
  'each pair gripping one another by the forearms and straining against each other"', lead)

# Both interviews now carry their own portrait, generated 29 Dec and banked in art/.
# Markup lives in gen/art.py so the generator and any hand-patch cannot drift apart.
# (The old path carried Powell's portrait forward into interview 1 with a dated
#  look-back caption, because delivery failed that run. It no longer applies.)
import art as artmod
lead=artmod.lead()   # new lead art, 29 Dec
fig1=artmod.counihan()
fig2=artmod.haas()

# ---- 2. rebuild the three editorial regions -------------------------------------
s=splice(s,'FRONT', front17.build(lead))
s=splice(s,'STORY', story17.build())
ficnew, nfic = fic17.build(fig1, fig2)
s=splice(s,'FICTION', ficnew)

# ---- 3. regenerate ROSVAL from the fresh model ----------------------------------
mod=json.load(open('/home/claude/w17/model_w17.json'))
rosval={}
for shortname, pl in mod['teams'].items():
    rosval[FULL[shortname]]=[{'n':p['n'],'v':p['v'],'pos':p['pos'],'rk':p['rk'],'ppw':p['ppw']} for p in pl]
new_rosval='var ROSVAL = '+json.dumps(rosval, ensure_ascii=False)+';'
s=re.sub(r'var ROSVAL = \{.*?\};', lambda _: new_rosval, s, count=1, flags=re.S)

# ---- 4. renumber narration in document order ------------------------------------
for attr in ('data-dispatch','data-story','data-fiction'):
    n=[0]
    def rn(m):
        n[0]+=1; return '%s="%d"'%(attr,n[0])
    s=re.sub(r'%s="\d+"'%attr, rn, s)
    print('%-14s renumbered 1..%d'%(attr,n[0]))

io.open(IDX,'w',encoding='utf-8').write(s)
print('index.html %d -> %d bytes'%(orig_len,len(s)))
