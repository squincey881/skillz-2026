# -*- coding: utf-8 -*-
"""Adds the Week 16 block to the season archive and clears the last stale copy."""
import io, re, sys, os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
ROOT=os.path.dirname(HERE)
from data17 import *

WK16_BLOCK = """  <h3 style="margin:0 0 10px">Week 16 &mdash; the semi&ndash;finals</h3>
  <p class="sub">The number&ndash;one seed went out with the winning lineup on his bench.</p>
  <div class="tw"><table><thead><tr><th>Result</th><th class="n">Score</th><th class="n">Margin</th></tr></thead><tbody><tr><td style='font-size:13px'><strong>Counihan</strong> def. Powell<br><span class='sub'>semi&ndash;final</span></td><td class='n mono'>122.3&ndash;84.6</td><td class='n mono'>37.7</td></tr><tr><td style='font-size:13px'><strong>Haas</strong> def. K. Clemens<br><span class='sub'>semi&ndash;final</span></td><td class='n mono'>126.5&ndash;82.9</td><td class='n mono'>43.6</td></tr><tr><td style='font-size:13px'><strong>Flanagan</strong> def. B. Clemens<br><span class='sub'>fifth place</span></td><td class='n mono'>88.9&ndash;79.8</td><td class='n mono'>9.1</td></tr><tr><td style='font-size:13px'><strong>Quincey</strong> def. Tinkham<br><span class='sub'>consolation</span></td><td class='n mono'>105.0&ndash;71.4</td><td class='n mono'>33.6</td></tr><tr><td style='font-size:13px'><strong>Hanna</strong> def. Walker<br><span class='sub'>consolation</span></td><td class='n mono'>96.1&ndash;73.0</td><td class='n mono'>23.1</td></tr><tr><td style='font-size:13px'><strong>Nairn</strong> def. Lombardi<br><span class='sub'>consolation</span></td><td class='n mono'>95.7&ndash;89.0</td><td class='n mono'>6.7</td></tr></tbody></table></div>
  <p><strong>Powell had the winning lineup and played a different one.</strong> He scored 84.6; his best available eight was <strong>129.9</strong>, against Counihan's 122.3. <strong>Samaje Perine scored 33.1 on the bench</strong> while Christian McCaffrey started for 7.2; Amon&ndash;Ra St. Brown (15.9) and Jakobi Meyers (13.6) also sat, and Parker Washington started for 0.9. <strong>45.3 points unplayed &mdash; the most of any team in the week.</strong> Counihan was on 69.4 at the end of Sunday and finished on 122.3: Gibbs 22.4, Goff 17.5, Jameson Williams 13.0, all on Monday night.</p><p><strong>Haas scored 126.5, the highest of the week, without anybody reaching 30.</strong> Smith&ndash;Njigba 25.7, Pat Bryant 25.1, Mayfield 18.1, Pollard 18.0, Chiefs 14.0. Kevin Clemens got 26.5 from Bo Nix and 19.7 from McMillan and still finished on 82.9, with <strong>Garrett Wilson's 25.1 on the bench</strong> and 1.0 from his defence. Haas benched Justin Herbert (23.9) for a fourth straight week.</p><p>Below the bracket: <strong>Josh Allen threw 37.0 for Quincey</strong>, the highest individual score in the league that week, in a lineup that left <strong>43.1 points unplayed</strong> &mdash; Caleb Douglas 25.0 and Sean Tucker 23.4 both watching. <strong>Lombardi wasted 3.9</strong>, the cleanest card in the league, a fortnight after wasting 82.2, and lost by 6.7 to the wooden spoon.</p>
  <hr style="border:none;border-top:1px solid var(--rule);margin:22px 0">
"""

def run():
    p=os.path.join(ROOT,'index.html'); s=io.open(p,encoding='utf-8').read()
    # heading
    s2,c=re.subn(r'<h2>Fifteen weeks, and four teams left</h2>',
                 '<h2>16 weeks, and two teams left</h2>', s, count=1); print('03 head:',c); s=s2
    # insert the Week 16 block above Week 15
    anchor='  <h3 style="margin:0 0 10px">Week 15 &mdash; the quarter&ndash;finals</h3>'
    if 'Week 16 &mdash; the semi&ndash;finals</h3>' in s:
        print('week16 block: already present')
    else:
        s=s.replace(anchor, WK16_BLOCK+anchor, 1); print('week16 block: inserted')
    # record-book coda
    old='Fifteen weeks gone, four teams left, two to play. The two rosters built to stop him are already out, and the man chasing the'
    i=s.find(old)
    if i>=0:
        j=s.index('</p>', i)
        s=s[:i]+('16 weeks gone, two teams left, one to play &mdash; and it is not him. <strong>Darryl Powell '
                 'is out</strong>, beaten 122.3&ndash;84.6 by a 7&ndash;7 fourth seed with 45.3 points on his '
                 'own bench. The repeat is gone and so is the clean sweep; what is left for him is the '
                 'third&ndash;place game and $100. The line below will read <strong>Counihan</strong> or '
                 '<strong>Haas</strong>, and neither man has ever written his name on it.')+s[j:]
        print('record coda: rewritten')
    # predictions board, Powell's row
    old2='The champion half is into the semi&ndash;finals at 42.7% , two wins from a clean sweep of his own board.'
    old2b='The champion half is into the semi&ndash;finals at <strong>42.7%</strong>, two wins from a clean sweep of his own board.'
    for cand in (old2b, old2):
        if cand in s:
            s=s.replace(cand,'The champion half went out in the semi&ndash;final, so the clean sweep is gone: '
                             'he took Survivor and the top seed and will not add the title.',1)
            print('predictions row: rewritten'); break
    else:
        print('predictions row: NOT MATCHED')
    io.open(p,'w',encoding='utf-8').write(s); print('written')

if __name__=='__main__': run()
