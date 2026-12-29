# -*- coding: utf-8 -*-
"""Section #keep27: every roster's 2027 keepers, plus the searchable board.

Rules encoded (league rulebook):
  - picks 1-24 of the 2026 draft cannot be kept by ANYONE
  - the owner who kept a man in 2026 cannot keep him again, but another owner can
    trade for him and keep him at the same round  -> "has to be moved"
  - a player who ever touched the waiver wire costs ESPN ADP, so he saves nothing
"""
import json, math, os, html
HERE=os.path.dirname(os.path.abspath(__file__))
D=json.load(open(os.path.join(HERE,'keep27_data.json'),encoding='utf-8'))
R=lambda n: math.ceil(n/12) if n else None
BOARD={r['player']:r for r in D['board']}
WIRE=set(D['wire'])
OWNER={n:o for o,ps in D['rosters'].items() for n,_ in ps}
def ordn(n): return '%d%s'%(n,'th' if 10<=n%100<=20 else {1:'st',2:'nd',3:'rd'}.get(n%10,'th'))
def esc(s): return html.escape(s,quote=False).replace("'",'&rsquo;')

def compute():
    out=[]
    for o,ps in D['rosters'].items():
        d=dict(owner=o,team=D['team'][o],keep=[],move=[],gone=[],par=[],avoid=[],best=None)
        for n,pos in ps:
            if pos in ('K','DST'): continue
            dr=D['draft'].get(n); b=BOARD.get(n) or {}; e=b.get('ecr')
            x=dict(player=n,pos=pos,ecr=e,rank=b.get('rank'),cost=None,saved=None)
            blocked=bool(dr and dr['pick']<=24); own=D['kept_by'].get(n)==o
            if e and (d['best'] is None or e<d['best'][0]): d['best']=(e,n,blocked or own)
            if blocked: d['gone'].append(x); continue
            wired=n in WIRE or not dr
            if not wired:
                x['cost']=D['contract_round'].get(n,dr['round'])
                if e: x['saved']=x['cost']-R(e)
            if own: d['move'].append(x)
            elif wired:
                if e: d['par'].append(x)
            elif x['saved'] is None: pass
            elif x['saved']>0: d['keep'].append(x)
            elif x['saved']<=-3: d['avoid'].append(x)
        key=lambda x:(-(x['saved'] if x['saved'] is not None else -99),x['ecr'] or 999)
        d['keep'].sort(key=key); d['move'].sort(key=key); d['avoid'].sort(key=lambda x:x['saved'])
        d['par'].sort(key=lambda x:x['ecr']); d['gone'].sort(key=lambda x:(x['ecr'] or 900,x['rank'] or 999))
        d['pair']=sum(x['saved'] for x in d['keep'][:2]); out.append(d)
    out.sort(key=lambda d:(-d['pair'],-len(d['keep']),d['owner']))
    return out

def rnds(n): return '%d round%s'%(n,'' if n==1 else 's')
def item(x,tail=''):
    r='ranked %d'%x['ecr'] if x['ecr'] else 'not in the consensus'
    c='%s&ndash;round cost, '%ordn(x['cost']) if x['cost'] else ''
    return '<li><strong>%s</strong> <span class="k27m">%s</span> &mdash; %s%s%s</li>'%(esc(x['player']),x['pos'],c,r,tail)
def group(label,note,items):
    return '<p class="k27h">%s <span>%s</span></p><ul class="k27u">%s</ul>'%(label,note,''.join(items)) if items else ''

def owner_blocks():
    out=[]
    for d in compute():
        if d['keep']:
            head=' + '.join(esc(x['player']) for x in d['keep'][:2])
        else: head='nobody at a discount'
        body=group('Keep','the best value on the roster',[item(x,', <strong>saves %s</strong>'%rnds(x['saved'])) for x in d['keep'][:3]])
        if not d['keep']:
            body='<p class="k27h">Keep <span>nobody here costs less than he is worth</span></p>'
            if d['par']: body+='<ul class="k27u">'+''.join(item(x,', at market price') for x in d['par'][:2])+'</ul>'
        body+=group('Has to be moved','already kept once by this owner; whoever trades for him can keep him at this price',
            [item(x,', <strong>saves the buyer %s</strong>'%rnds(x['saved']) if (x['saved'] or 0)>0 else ', no discount for a buyer') for x in d['move']])
        body+=group('Goes back in the pool','2026 first or second round, so nobody can keep him',
            [item(x) for x in d['gone']])
        body+=group('Let go','costs more than he is worth',
            [item(x,', overpays by %s'%rnds(-x['saved'])) for x in d['avoid'][:2]])
        out.append('<details class="k27o"><summary><b>%s</b> <span class="k27m">%s</span><br><span class="k27s">%s</span></summary>%s</details>'
                   %(esc(d['owner']),esc(d['team']),head,body))
    return '\n'.join(out)

def movers(n=6):
    m=[(x['saved'],x['ecr'],x,d['owner']) for d in compute() for x in d['move'] if (x['saved'] or 0)>0]
    m.sort(key=lambda t:(-t[0],t[1])); return m[:n]
def wire_board(n=10):
    f=[r for r in D['board'] if r['ecr'] and r['pos'] not in('K','DST') and r['player'] not in OWNER
       and not (r['player'] in D['draft'] and D['draft'][r['player']]['pick']<=24)]
    return sorted(f,key=lambda r:r['ecr'])[:n]

def browser():
    rows=[]
    for r in sorted(D['board'],key=lambda r:(r['ecr'] is None,r['ecr'] or r['rank'])):
        o=OWNER.get(r['player'],'')
        if r['pos'] in('K','DST'): o='-'
        rows.append([r['ecr'] or 0,r['player'],'D/ST' if r['pos']=='DST' else r['pos'],r['team'],o])
    data=json.dumps(rows,separators=(',',':'),ensure_ascii=False).replace('</','<\\/')
    return """<div class="k27b">
<label for="k27q" class="k27h">Find a player or an owner</label>
<input id="k27q" type="search" placeholder="Corum, Hanna, free agent&hellip;" autocomplete="off">
<div id="k27chips" role="group" aria-label="Filter by position"><button type="button" class="on" data-p="">All</button><button type="button" data-p="QB">QB</button><button type="button" data-p="RB">RB</button><button type="button" data-p="WR">WR</button><button type="button" data-p="TE">TE</button></div>
<p id="k27n" class="sub" aria-live="polite"></p>
<ol id="k27l"></ol>
<button type="button" id="k27more">Show more</button>
</div>
<style>
.k27b input{width:100%;box-sizing:border-box;padding:11px 12px;font:inherit;font-size:16px;border:1px solid var(--rule);background:var(--card);color:inherit;border-radius:2px}
#k27chips{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}
#k27chips button,#k27more{font:inherit;font-size:14px;min-height:40px;min-width:48px;padding:6px 13px;border:1px solid var(--rule);background:var(--card);color:inherit;border-radius:2px;cursor:pointer}
#k27chips button.on{background:var(--ink);color:var(--card);border-color:var(--ink)}
#k27more{width:100%;margin-top:8px}
#k27l{list-style:none;margin:0;padding:0;border-top:1px solid var(--rule)}
#k27l li{display:flex;gap:10px;align-items:baseline;padding:9px 2px;border-bottom:1px solid var(--rule)}
#k27l .r{font-family:'JetBrains Mono',monospace;font-size:13px;min-width:30px;text-align:right;color:var(--ink3)}
#k27l .p{flex:1;min-width:0;font-size:15px}
#k27l .p small{display:block;font-size:12.5px;color:var(--ink3)}
#k27l .d{font-family:'JetBrains Mono',monospace;font-size:12.5px;color:var(--ink3);white-space:nowrap}
.k27o{border-bottom:1px solid var(--rule)}
.k27o>summary{cursor:pointer;padding:11px 0;font-size:15px;line-height:1.4}
.k27m{font-family:'JetBrains Mono',monospace;font-size:12px;color:var(--ink3)}
.k27s{font-size:14px;color:var(--ink2)}
.k27h{font-weight:700;font-size:14px;margin:12px 0 2px}
.k27h span{font-weight:400;color:var(--ink3);font-size:13px}
.k27u{margin:0 0 10px;padding-left:18px;font-size:14.5px;line-height:1.5}
</style>
<script>(function(){
var D=__DATA__,q=document.getElementById('k27q'),L=document.getElementById('k27l'),N=document.getElementById('k27n'),M=document.getElementById('k27more'),pos='',n=25;
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x)e.textContent=x;return e;}
function norm(s){return s.toLowerCase().replace(/[\\u2019'.]/g,'');}
function who(r){return r[4]==='-'?'':(r[4]||'Free agent');}
function draw(){var s=norm(q.value.trim());
var h=D.filter(function(r){return(!pos||r[2]===pos)&&(!s||norm(r[1]+' '+who(r)).indexOf(s)>=0);});
N.textContent=h.length+(h.length===1?' player':' players');L.textContent='';
h.slice(0,n).forEach(function(r){var li=el('li'),p=el('span','p',r[1]),w=who(r);p.appendChild(el('small','',r[2]+' '+r[3]+(w?' \\u00b7 '+w:'')));
li.appendChild(el('span','r',r[0]?String(r[0]):'\\u2013'));li.appendChild(p);li.appendChild(el('span','d',r[0]?'Rd '+Math.ceil(r[0]/12):'no consensus'));L.appendChild(li);});
M.style.display=h.length>n?'':'none';}
q.addEventListener('input',function(){n=25;draw();});M.addEventListener('click',function(){n+=50;draw();});
document.getElementById('k27chips').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;pos=b.dataset.p;n=25;
[].forEach.call(this.children,function(c){c.classList.toggle('on',c===b);});draw();});draw();})();</script>""".replace('__DATA__',data)

def build():
    mv=''.join('<li><strong>%s</strong> <span class="k27m">%s</span> &mdash; %s. %s&ndash;round cost, ranked %d: saves a buyer %s</li>'
        %(esc(x['player']),x['pos'],esc(o),ordn(x['cost']),e,rnds(s)) for s,e,x,o in movers())
    wb=''.join('<li><strong>%s</strong> <span class="k27m">%s %s</span> &mdash; ranked %d, about a %s&ndash;round cost</li>'
        %(esc(r['player']),r['pos'],r['team'],r['ecr'],ordn(R(r['ecr']))) for r in wire_board())
    return """<details class="drop" id="keep27"><summary><span class="dropcap">An early look at 2027 keepers</span><span class="dropmore">Every roster: who to keep, who has to be moved, who goes back in the pool</span></summary><div style="padding:12px 4px 4px">
<p>Every owner can keep two. The trick is price: a man costs the round he was drafted in this year, so the best keepers are the ones who have since outgrown it. We set all twelve rosters against a very early 2027 ranking and counted the rounds saved.</p>
<p><strong>Three rules do the sorting.</strong> Nobody can keep a player taken in the first or second round of the 2026 draft. An owner cannot keep the same man twice, though a new owner can. And anybody who has touched the waiver wire costs his average draft position next July, which is what he is worth, so there is no discount left in him.</p>
<h4>Roster by roster</h4>
<p class="sub">Tap a name. Best pair of contracts first.</p>
%s
<h4 style="margin-top:22px">The ones to go shopping for</h4>
<p>These owners have used up their one year. They cannot keep the player again, but anybody who trades for him before the August keeper deadline can, at the same price.</p>
<ul class="k27u">%s</ul>
<h4>On the waiver wire</h4>
<p>This is the last week to add anybody. The wire closes after the championship game and stays closed until after the 2027 draft. None of these comes at a discount, but they are the best names available. Leave De&rsquo;Von Achane, A.J. Brown and Jalen Hurts alone if it is next year you are thinking about: all three were first&ndash; or second&ndash;round picks and cannot be kept.</p>
<ul class="k27u">%s</ul>
<h4 id="k27board">The too&ndash;early 2027 rankings</h4>
<p>All %d players, with who has each one now. &ldquo;Rd&rdquo; is the round that ranking works out to in a 12&ndash;team draft.</p>
%s
<p class="sub" style="margin-top:14px">Rankings: FantasyPros expert consensus, downloaded 29 December. Rosters and waiver history: ESPN, same day. The price that counts for waiver pickups is ESPN&rsquo;s average draft position on 31 July 2027, and these ranks will move a long way before then.</p>
</div></details>"""%(owner_blocks(),mv,wb,len(D['board']),browser())
