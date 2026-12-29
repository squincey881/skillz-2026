# -*- coding: utf-8 -*-
"""Refreshes the twelve owner cards, the ticker, the rest-of-season intro,
the method figures and the fiction teaser for the Week 17 edition."""
import io, re, sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
ROOT=os.path.dirname(HERE)
from data17 import *

PROJ_RANK={o:i+1 for i,o in enumerate(sorted(PROJ,key=lambda x:-PROJ[x]))}
PHP_RANK={o:i+1 for i,o in enumerate(sorted(PHP_BANKED,key=lambda x:-PHP_BANKED[x]))}
ORD={1:'1st',2:'2nd',3:'3rd'}
def ordn(n): return ORD.get(n,'%dth'%n)

STANDS = {
'Powell': "<strong>Out &mdash; beaten in the semi&ndash;final.</strong> Plays <strong>K. Clemens</strong> for third place and $100 &mdash; 118.8 projected points a week against 100.2, and the model gives him <strong>72.0%</strong>. He still owns the strongest roster in the league. Also <strong>0.1%</strong> for the $50 Playoff High Points, which is open to all twelve; he banked 90.9 and 84.6 and that is what ended it.",
'Counihan': "<strong>In the final.</strong> Plays <strong>Haas</strong> for $600 &mdash; 109.9 projected points a week against 103.4 &mdash; and wins the title <strong>57.9%</strong> of the time. Also <strong>90.4%</strong> for the $50 Playoff High Points, which he leads on <strong>271.7</strong> by 48.6 points with one week left.",
'Haas': "<strong>In the final.</strong> Plays <strong>Counihan</strong> for $600 &mdash; 103.4 projected points a week against 109.9 &mdash; and wins the title <strong>42.1%</strong> of the time, on the weaker roster and the cleaner injury sheet. Also <strong>2.5%</strong> for the $50 Playoff High Points, where he is second on 220.3 but 51.4 behind.",
'K.Clemens': "<strong>Out &mdash; beaten in the semi&ndash;final.</strong> Plays <strong>Powell</strong> for third place and $100 &mdash; 100.2 projected points a week against 118.8, and the model gives him <strong>28.0%</strong>. He went into the bracket at 5.6% and won a round. Also <strong>1.2%</strong> for the $50, fourth on 215.3.",
'Flanagan': "<strong>Out &mdash; beaten in the quarter&ndash;final.</strong> Plays <strong>B. Clemens</strong> for fifth &mdash; 110.5 projected points a week against 108.3, and the model gives him <strong>52.8%</strong>. Second&ndash;strongest roster in the league and no longer playing for anything but pride. Also <strong>0.5%</strong> for the $50.",
'B.Clemens': "<strong>Out &mdash; beaten in the quarter&ndash;final.</strong> Plays <strong>Flanagan</strong> for fifth &mdash; 108.3 projected points a week against 110.5, and the model gives him <strong>47.2%</strong>. Also <strong>0.0%</strong> for the $50, on 178.3 with one week to play.",
'Quincey': "<strong>Missed the playoffs by 52.0 points of season scoring.</strong> Plays <strong>Hanna</strong> in the consolation ladder &mdash; 102.0 projected points a week against 105.6, and the model gives him <strong>45.6%</strong>. The live interest is the <strong>$50</strong>: he is fifth on <strong>213.2</strong> and <strong>1.2%</strong>, and he left 43.1 points on his bench last week doing it.",
'Hanna': "<strong>Missed the playoffs.</strong> Plays <strong>Quincey</strong> in the consolation ladder &mdash; 105.6 projected points a week against 102.0, and the model gives him <strong>54.4%</strong>. He is <strong>second in Playoff High Points on 223.1</strong> and <strong>4.0%</strong> to take the $50, needing to beat Counihan by 48.6 in a single week.",
'Walker': "<strong>Missed the playoffs.</strong> Plays <strong>Nairn</strong> in the consolation ladder &mdash; 100.7 projected points a week against 89.3, and the model gives him <strong>64.0%</strong>. Last in Playoff High Points on 155.6 and <strong>0.0%</strong> for the $50.",
'Nairn': "<strong>Took the wooden spoon, then beat Lombardi by 6.7.</strong> Plays <strong>Walker</strong> in the consolation ladder &mdash; 89.3 projected points a week against 100.7, and the model gives him <strong>36.0%</strong>. <strong>0.0%</strong> for the $50. Week 17 is his last roster move of the fantasy year.",
'Lombardi': "<strong>Missed the playoffs.</strong> Plays <strong>Tinkham</strong> in the consolation ladder &mdash; 97.5 projected points a week against 94.6, and the model gives him <strong>53.7%</strong>. He wasted 3.9 points last week, the cleanest lineup card in the league, a fortnight after wasting 82.2. <strong>0.0%</strong> for the $50.",
'Tinkham': "<strong>Missed the playoffs.</strong> Plays <strong>Lombardi</strong> in the consolation ladder &mdash; 94.6 projected points a week against 97.5, and the model gives him <strong>46.3%</strong>. <strong>0.0%</strong> for the $50, on 167.8.",
}

def run():
    p=os.path.join(ROOT,'index.html')
    s=io.open(p,encoding='utf-8').read()
    n_cards=0
    for o,full in FULL.items():
        i=s.find('<div class="own">%s</div>'%full)
        if i<0: raise SystemExit('owner card not found: '+full)
        j=s.find('<div class="own">', i+10)
        seg=s[i: j if j>0 else len(s)]
        before=seg
        seg=seg.replace('<h4 style="margin:12px 0 4px">Fifteen weeks in</h4>',
                        '<h4 style="margin:12px 0 4px">Sixteen weeks in</h4>')
        # append Week 16 to the week-by-week list and relabel it
        seg=re.sub(r'fifteen weeks played \(([^)]*?)\)\.',
                   lambda m:'16 weeks played (%s then %.1f).'%(m.group(1), WK16[o][0]), seg, count=1)
        # projection + league rank
        seg=re.sub(r'Projects <strong>[\d.]+ points a week</strong> from here, \w+ in the league\.',
                   'Projects <strong>%.1f points a week</strong> from here, %s in the league.'
                   %(PROJ[o], ordn(PROJ_RANK[o])), seg, count=1)
        # the whole Where-he-stands paragraph
        newp=('<p style="margin:0 0 8px;font-size:14px">%s <strong>Fitness:</strong> %s '
              '<span class="sub">(designations as of Tue 29 Dec)</span></p>'%(STANDS[o],FITNESS[o]))
        seg2,cnt=re.subn(r'(<h4 style="margin:12px 0 4px">Where he stands</h4>\s*)<p[^>]*>.*?</p>',
                         lambda m: m.group(1)+newp, seg, count=1, flags=re.S)
        if cnt!=1: raise SystemExit('Where-he-stands not matched for '+full)
        seg=seg2
        s=s[:i]+seg+s[i+len(before):]
        n_cards+=1
    print('owner cards refreshed:',n_cards)

    # ---- ticker strapline -------------------------------------------------------
    old_t='4 teams left two weeks to go 42.7% Powell to repeat up, on a bye 52.0 on Flanagan&rsquo;s bench he lost by 26.4 Week 17'
    s2,c=re.subn(r'4 teams left', '2 teams left', s, count=1)
    s=s2
    for a,b in [('two weeks to go','one week to go'),
                ('42.7% Powell to repeat','57.9% Counihan for the title'),
                ('up, on a bye','7&ndash;7, and in the final'),
                ('52.0 on Flanagan&rsquo;s bench','45.3 on Powell&rsquo;s bench'),
                ('he lost by 26.4','he lost by 37.7')]:
        if a in s: s=s.replace(a,b,1); print('ticker:',a,'->',b)

    # ---- rest-of-season intro ---------------------------------------------------
    old=('What remains is Powell at 119.4 projected points a week and three teams from 100.6 to 110.4 '
         'on the same measure &mdash; Counihan 110.4, Haas 103.9, K. Clemens 100.6.')
    new=('What remains is a two&ndash;man final: <strong>Counihan at 109.9 projected points a week '
         'against Haas at 103.4</strong>. Powell, still the strongest roster in the league at 118.8, '
         'plays K. Clemens for third place.')
    if old in s: s=s.replace(old,new); print('ros intro: rewritten')

    # ---- method figures ---------------------------------------------------------
    s=s.replace('average what the twelve teams have actually averaged through fifteen weeks, 104.1 a game',
                'average what the twelve teams have actually averaged through 16 weeks, 103.4 a game')
    s=s.replace('Week&ndash;to&ndash;week variation is set at 22.7 points',
                'Week&ndash;to&ndash;week variation is set at 22.5 points')
    s=s.replace('with fifteen weeks of results carried in and the two&ndash;week bracket run forward twenty thousand',
                'with 16 weeks of results carried in and the one&ndash;game final run forward two hundred thousand')
    # ---- fiction teaser in the coda ---------------------------------------------
    old=('the champion who improved without playing and is two wins from something this league has '
         'never produced, and the sixth seed who went in at 5.6%, put the second favourite out, and '
         'is one win from the final.')
    new=('the 7&ndash;7 fourth seed who outscored the whole league and put the champion out, and the '
         '10&ndash;game winner who has not been favourite for a single week of these playoffs.')
    if old in s: s=s.replace(old,new); print('coda teaser: rewritten')

    io.open(p,'w',encoding='utf-8').write(s)
    print('written')

if __name__=='__main__': run()
