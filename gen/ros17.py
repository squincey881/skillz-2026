# -*- coding: utf-8 -*-
"""Rebuilds the clock row, the rest-of-season section and the fiction deck."""
import io, re, sys, os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
ROOT=os.path.dirname(HERE)
from data17 import *

W17GAME={'Counihan':'Final v Haas','Haas':'Final v Counihan','Powell':'3rd v K. Clemens',
 'K.Clemens':'3rd v Powell','Flanagan':'5th v B. Clemens','B.Clemens':'5th v Flanagan',
 'Hanna':'v Quincey','Quincey':'v Hanna','Walker':'v Nairn','Nairn':'v Walker',
 'Lombardi':'v Tinkham','Tinkham':'v Lombardi'}

def table():
    b=''
    for o in sorted(PROJ,key=lambda x:-PROJ[x]):
        b+=("<tr><td style='font-size:13px'><strong>%s</strong><br><span class='sub'>%s</span></td>"
            "<td class='n mono'>%.1f</td><td class='n mono'>%.1f</td><td class='n mono'>%.1f</td>"
            "<td style='font-size:12px'>%s</td><td class='n mono'>%.1f%%</td></tr>"
            %(TEAMNAME[o],FULL[o],PROJ[o],WK16[o][0],PHP_BANKED[o],W17GAME[o],PHP_ODDS[o]))
    return ("<div class=\"tw\"><table><thead><tr><th>Team</th><th class=\"n\">Proj. pts/wk</th>"
            "<th class=\"n\">Wk 16</th><th class=\"n\">Wks 15&ndash;16</th><th>Week 17</th>"
            "<th class=\"n\">Wins $50</th></tr></thead><tbody>%s</tbody></table></div>"%b)

CLOCKROW = """<div class="clockrow">
  <div class="clock alt"><b>2</b><span>teams left<br><i>one week to go</i></span></div>
  <div class="clock"><b>57.9%</b><span>Counihan for the title<br><i>7&ndash;7 in the regular season</i></span></div>
  <div class="clock alt"><b>45.3</b><span>on Powell&rsquo;s bench<br><i>he lost by 37.7</i></span></div></div>"""

ROS_BODY = """  <p class="sub">Every roster repriced on the most recent rest&ndash;of&ndash;season rankings, dropped into its owner&rsquo;s
    best lineup &mdash; one quarterback, one back, two receivers, a tight end, a back&ndash;or&ndash;receiver flex, a
    kicker and a defense &mdash; with 16 weeks of results carried in and the final run forward two hundred
    thousand times.</p>
  <p><strong>The bracket has removed three of the four best rosters in the league.</strong> Kevin Flanagan (110.5 projected points a week) went out in the quarter&ndash;final, Brian Clemens (108.3) with him, and Darryl Powell (118.8) in the semi&ndash;final. What is left is a final between the <strong>third&ndash;strongest roster and the sixth</strong>: <strong>Counihan at 109.9 projected points a week against Haas at 103.4</strong>.</p>
<p><strong>Powell lost a game his roster had already won.</strong> He scored 84.6 against Counihan's 122.3, and his best available eight that afternoon was <strong>129.9</strong> &mdash; enough to win by 7.6. Samaje Perine put up 33.1 from the bench while Christian McCaffrey started for 7.2. He leaves the title race with the strongest roster in the league and <strong>45.3 points unplayed</strong>, the largest waste of Week 16.</p>
<p><strong>Counihan is the first finalist in this paper's records to arrive with a losing record.</strong> He was 7&ndash;7, qualified fourth, and has scored <strong>1945.4 points across the 16 weeks &mdash; more than any other team</strong>. The model gives him <strong>57.9%</strong> in the final. The qualification is Jahmyr Gibbs, questionable: 20.3 projected points a week, the most valuable single asset in the league, and the player whose Monday night ended Powell.</p>
<p><strong>Haas is the quietest 10&ndash;game winner this league has had.</strong> 103.4 projected points a week is sixth of 12 and he has not led the title odds for a single week of the playoffs, yet he posted the highest score of Week 16 (126.5) with nobody on his roster scoring 30. He is <strong>42.1%</strong>, and he is the only finalist with no injury designation against a starter.</p>
"""

def run():
    p=os.path.join(ROOT,'index.html')
    s=io.open(p,encoding='utf-8').read()
    # clock row
    s2,c=re.subn(r'<div class="clockrow">.*?</div></div>', lambda _: CLOCKROW, s, count=1, flags=re.S)
    print('clockrow:',c); s=s2
    # ros heading + deck
    s2,c=re.subn(r'(<div class="snum g-decide">02 / The rest of the season</div>\s*)<h2>.*?</p></summary>',
        lambda m: m.group(1)+'<h2>Two left, one week</h2><p class="deck">16 weeks in: every roster '
        'repriced, the final as it actually stands, and what the bracket took out on the way.</p></summary>',
        s, count=1, flags=re.S)
    print('ros head:',c); s=s2
    # ros body: from the opening <p class="sub"> to just before the table
    a=s.index('<p class="sub">Every roster repriced')
    b=s.index('<div class="tw"><table><thead><tr><th>Team</th><th class="n">Proj. pts/wk</th><th class="n">Proj. W</th>', a)
    e=s.index('</table></div>', b)+len('</table></div>')
    s=s[:a]+ROS_BODY+table()+s[e:]
    print('ros body + table: replaced')
    # fiction deck
    s2,c=re.subn(r'(<div class="snum g-decide">01 / The fiction desk</div>\s*<h2>Things that did not happen</h2>\s*)<p class="deck">.*?</p>',
        lambda m: m.group(1)+'<p class="deck">Two conversations from the day after the semi&ndash;finals '
        '&mdash; <strong>the 7&ndash;7 fourth seed</strong> who outscored the whole league and put the '
        'champion out, and <strong>the 10&ndash;game winner</strong> who has not been favourite for a '
        'single week of these playoffs. <strong>Both are invented. Nobody said any of this.</strong></p>',
        s, count=1, flags=re.S)
    print('fiction deck:',c); s=s2
    io.open(p,'w',encoding='utf-8').write(s)
    print('written')

if __name__=='__main__': run()
