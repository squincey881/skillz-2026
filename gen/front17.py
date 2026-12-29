# -*- coding: utf-8 -*-
"""Builds the FRONT region for the Week 17 edition. Run build17.py, not this."""
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from data17 import *

def row(cells): return '<tr>'+''.join(cells)+'</tr>'
def td(x,cls=''): return "<td%s>%s</td>"%(" class='%s'"%cls if cls else '',x)

def model_table():
    b=''
    for o in ['Counihan','Haas']:
        b+=row([td(TEAMNAME[o],'')  .replace("<td>","<td style='font-size:13px'>"),
                td('%.1f'%PROJ[o],'n mono'), td('%.1f%%'%TITLE[o],'n mono')])
    return ("<div class=\"tw\"><table><thead><tr><th>Finalist</th><th class=\"n\">Proj. pts/wk</th>"
            "<th class=\"n\">Title</th></tr></thead><tbody>%s</tbody></table></div>"%b)

def php_table():
    b=''
    for o in sorted(PHP_BANKED,key=lambda x:-PHP_BANKED[x]):
        tag=' <span class="sub">(in the final)</span>' if o in ('Counihan','Haas') else ''
        b+=row([("<td style='font-size:13px'>%s%s</td>"%(TEAMNAME[o],tag)),
                td('%.1f'%PHP_BANKED[o],'n mono'), td('%.1f'%PROJ[o],'n mono'),
                td('%.1f%%'%PHP_ODDS[o],'n mono')])
    return ("<div class=\"tw\"><table><thead><tr><th>Team</th><th class=\"n\">Wks 15&ndash;16</th>"
            "<th class=\"n\">Proj. pts/wk</th><th class=\"n\">Wins $50</th></tr></thead>"
            "<tbody>%s</tbody></table></div>"%b)

RECAPS = [
("""<strong>The number&ndash;one seed is out.</strong> Darryl Powell won 11 of 14, scored more than anybody in the regular season and took a bye into the semi&ndash;final. He went out on <strong>84.6</strong> &mdash; the second&ndash;lowest score of his own 16 weeks. Eric Counihan was sitting on 69.4 when the Monday night game kicked off and finished on <strong>122.3</strong>: Jahmyr Gibbs 22.4, Jared Goff 17.5, Jameson Williams 13.0 &mdash; 52.9 from three Detroit Lions in one evening. The hard part for Powell is that the points were already his. <strong>Samaje Perine scored 33.1 on his bench</strong> while Christian McCaffrey started and gave him 7.2; Amon&ndash;Ra St. Brown added 15.9 and Jakobi Meyers 13.6, both sitting down. His best available eight was <strong>129.9</strong>. Counihan scored 122.3. <strong>The lineup that wins this game was in Powell's possession the whole time.</strong>"""),
("""<strong>Haas did it the dull way, which is the way that works.</strong> 126.5 &mdash; the highest score of the week &mdash; and never in any danger. Jaxon Smith&ndash;Njigba 25.7, Pat Bryant 25.1, Baker Mayfield 18.1, Tony Pollard 18.0, the Chiefs defence 14.0: five men in double figures and no single heroic number anywhere. Kevin Clemens got <strong>26.5 from Bo Nix</strong> and 19.7 from Tetairoa McMillan and still only reached 82.9, because <strong>Garrett Wilson scored 25.1 from his bench</strong> and his defence returned 1.0. The sixth seed's run ends one game short of the final. Haas has now left his better quarterback on the bench <strong>four weeks running</strong> &mdash; Justin Herbert threw 23.9 sitting down &mdash; and it has not cost him a game yet."""),
("""<strong>Flanagan 88.9, B. Clemens 79.8</strong> &mdash; the two beaten quarter&ndash;finalists, playing for the right to play for fifth. At 168.7 points between them it was the lowest&ndash;scoring game of the week, and decided by just 9.1. Isaiah Likely went for 21.1 and Kenneth Walker III for 15.6; B. Clemens got <strong>26.3 from George Pickens</strong>, 17.0 from the Browns defence and almost nothing from anyone else &mdash; Bijan Robinson, Carnell Tate, Ryan Flournoy and Adonai Mitchell scored <strong>0.0 between them</strong>. They meet again in Week 17."""),
("""<strong>Hanna 96.1, Walker 73.0.</strong> Ashton Jeanty's 25.7 and Chuba Hubbard's 19.7 did most of it, and the Panthers defence put up 19.0 from Hanna's bench, which is the sort of thing that only happens when it cannot matter. Justice Hill scored 19.8 and Sam Darnold 14.8, both watching. Walker's 73.0 was the fourth&ndash;lowest of his 16 weeks. The result keeps Hanna <strong>second in Playoff High Points on 223.1</strong>, which is the only place either man has anything left to win."""),
("""<strong>Quincey 105.0, Tinkham 71.4.</strong> <strong>Josh Allen threw 37.0</strong> &mdash; the highest individual score in the league in Week 16 &mdash; and Tyler Warren added 17.8. It should have been far more: <strong>Caleb Douglas scored 25.0 and Sean Tucker 23.4 from the bench</strong> while Harrison Wallace III (7.0) and Elic Ayomanor (5.7) started. Quincey's best available eight was <strong>148.1</strong>, and he left <strong>43.1</strong> of it unplayed &mdash; second only to Powell. Tinkham got nothing from Saquon Barkley, who is now on injured reserve, and finished on 71.4 &mdash; the fourth&ndash;lowest of his 16 weeks."""),
("""<strong>Nairn 95.7, Lombardi 89.0</strong> &mdash; the wooden spoon beating the tenth&ndash;placed team by 6.7, the closest game of the week. Jacory Croskey&ndash;Merritt went for 23.7 and Anthony Richardson for 20.3, and <strong>Antonio Williams added 21.8 from the bench</strong>. It was Nairn's seventh&ndash;best week of the season and his best since Week 13, arriving in the last fortnight of a 4&ndash;10 year. Lombardi, who wasted 82.2 points in Week 15, this time wasted <strong>3.9</strong> &mdash; the cleanest lineup card in the league &mdash; and lost anyway.""")]

def build(lead_figure_html):
    g=[]
    for i,(kind,wo,ws,lo,ls) in enumerate(WK16_GAMES):
        lab={'semi':'Semi&ndash;final','fifth':'Fifth place','cons':'Consolation'}[kind]
        g.append("""<article class="recap" data-dispatch="%d">
<h4><span class="rteam"><span>%s</span><b>%.1f</b></span><span class="rteam lose"><span>%s</span><b>%.1f</b></span></h4>
<p class="rline"><strong>%s</strong> def. <strong>%s</strong> by %.1f &middot; <span class="sub">%s</span></p>
<p>%s</p>
</article>"""%(4+i,TEAMNAME[wo],ws,TEAMNAME[lo],ls,wo,lo,round(ws-ls,1),lab,RECAPS[i]))
    recaps='\n'.join(g)
    return """<!--FRONT:START-->
<section id="front" class="front">
  <div class="masthead">
    <span class="mhleft">Week 17 &middot; the final</span><span class="mhmid">THE SKILLZ DISPATCH</span><span class="mhright">Tuesday 29 December</span>
  </div>
  <h2 class="bigline" data-dispatch="1" data-dispatch-pre="The Skillz Dispatch. Week sixteen, final. The semi-finals are over.">Powell Had the Winning Lineup. He Never Played It.</h2>
  <p class="subline" data-dispatch="2" style="font-family:'Archivo',sans-serif;font-weight:600;font-size:clamp(16px,2.6vw,21px);line-height:1.25;letter-spacing:-.01em;margin:14px 0 16px;color:var(--ink2);max-width:58ch;text-wrap:balance"><strong>Darryl Powell won 11 games, scored more than anyone in the regular season, won Survivor and took a bye into the semi&ndash;final. He is out.</strong> Eric Counihan beat him 122.3 to 84.6 on the back of three Detroit Lions on Monday night, and plays Brian Haas on Sunday for $600. Powell's best available lineup that day was <strong>129.9</strong>.</p>
  %s
  <p class="standfirst" data-dispatch="3"><strong>The man who beat the champion was 7&ndash;7.</strong> Eric Counihan lost as many regular&ndash;season games as he won, qualified fourth, and has now scored <strong>1945.4 points across the 16 weeks &mdash; more than any other team in the league</strong>, Powell included. The model makes him the favourite in the final: <strong>109.9 projected points a week against Brian Haas's 103.4</strong>, and <strong>57.9%% to win the title</strong>. He is also <strong>90.4%% to take the $50 for Playoff High Points</strong>, which he leads by 48.6 points with one week to play. <strong>A team that finished the regular season 7&ndash;7 can win both prizes in the same week.</strong> <strong>Haas is the healthier side.</strong> He carries <strong>no injury designation against any of his eight starters</strong>; Counihan carries exactly one, and it is <strong>Jahmyr Gibbs, questionable</strong> &mdash; 20.3 projected points a week on his own, and the man whose Monday night put Powell out. The other thing worth knowing before Sunday: Counihan starts <strong>three Detroit Lions in the same game</strong> again. It won him the semi&ndash;final. It can lose him a final just as fast.</p>
<div class="listenrow"><button id="dispatchBtn" class="dbtn">&#9654;&#160; Listen to the Dispatch</button>
    <select id="storyVoice" style="display:none;font-family:'JetBrains Mono',monospace;font-size:10.5px;background:var(--card);border:1px solid var(--rule);color:var(--ink2);padding:7px 8px;margin:0 0 0 8px;border-radius:2px"></select>
  </div>
  <div class="note g" style="margin:18px 0 0">
  <h4>Week 17 &middot; the last week of the fantasy year</h4>
  <p>Six games, all twelve teams, no byes &mdash; confirmed against ESPN. The final is worth $600, the third&ndash;place game $100, and the $50 for Playoff High Points is settled on Monday night.</p>
  <div class="tw"><table><thead><tr><th>Game</th><th>Tie</th><th>Model</th></tr></thead><tbody><tr><td style='font-size:12px'><strong>Final</strong></td><td style='font-size:13px'><strong>4 Counihan</strong> v <strong>2 Haas</strong></td><td style='font-size:12px'>109.9 v 103.4 a week &middot; 57.9%% / 42.1%%</td></tr><tr><td style='font-size:12px'>Third &middot; $100</td><td style='font-size:13px'><strong>1 Powell</strong> v <strong>6 K. Clemens</strong></td><td style='font-size:12px'>118.8 v 100.2 &middot; 72.0%% / 28.0%%</td></tr><tr><td style='font-size:12px'>Fifth</td><td style='font-size:13px'>3 Flanagan v 5 B. Clemens</td><td style='font-size:12px'>110.5 v 108.3 &middot; 52.8%% / 47.2%%</td></tr><tr><td style='font-size:12px'>Consolation</td><td style='font-size:13px'>Hanna v Quincey</td><td style='font-size:12px'>105.6 v 102.0</td></tr><tr><td style='font-size:12px'>Consolation</td><td style='font-size:13px'>Walker v Nairn</td><td style='font-size:12px'>100.7 v 89.3</td></tr><tr><td style='font-size:12px'>Consolation</td><td style='font-size:13px'>Lombardi v Tinkham</td><td style='font-size:12px'>97.5 v 94.6</td></tr></tbody></table></div>
  <p style="margin-top:10px"><strong>The figure in the last column is projected points a week</strong> &mdash; what the model expects each roster to score, before any adjustment for who is fit. Counihan is rated 6.5 a week above Haas. Over one game that is a small edge: the model turns it into 57.9%%, not a formality. <strong>Powell is still the strongest roster in the league at 118.8</strong>, which is now worth $100 to him rather than $600.</p>
</div>
  <div class="frontgrid" style="margin-top:22px">
    <div class="fcol">
      <h3 class="fhead">Week 16, game by game</h3>
%s
    </div>
    <div class="fcol">
      <h3 class="fhead">The final</h3>
      %s
      <p class="fnote">200,000 simulations of a single game, each roster's score drawn at its
      projected rate with a pooled sigma of 22.5 &mdash; recalibrated this week on 192 team&ndash;games at a
      mean of 103.4. <strong>Counihan 57.9%%</strong> on the better roster and the worse injury sheet;
      <strong>Haas 42.1%%</strong> with eight fit starters and the highest score of Week 16 behind him.
      A one&ndash;game final is close to a coin toss whatever the projections say: the gap between these two
      is a quarter of a standard deviation.</p>

      <h3 class="fhead">Playoff High Points &mdash; $50</h3>
      <p class="sub" style="margin:0 0 10px">Most points across weeks 15&ndash;17, <strong>open to all twelve &mdash; not just the teams that missed the playoffs</strong>. Everybody plays in Week 17. Two weeks banked, one to play.</p>
      %s
      <p class="fnote"><strong>Counihan leads on 271.7 and is 90.4%% to take it.</strong> He has banked 149.4 and 122.3 in consecutive weeks and holds a 48.6&ndash;point cushion with one week left; to catch him, Hanna must outscore him by 48.6 in a single week. Hanna is <strong>4.0%%</strong>, Haas 2.5%%, and Quincey &mdash; who has won this twice before &mdash; is <strong>1.2%%</strong> on 213.2. <strong>Powell, the strongest roster in the league, is 0.1%%</strong>: the bye cost him 90.9 in Week 15 and the semi&ndash;final cost him 84.6, and the $50 does not care which weeks you lose.</p>

      <h3 class="fhead">Survivor &mdash; settled in Week 11</h3>
      <p class="sline"><strong>Darryl Powell won Survivor and the number&ndash;one seed.</strong> He will not add
      the title to either. The double he was two wins from is gone, and no owner in the history of
      this league has managed it yet.</p>
    </div>
  </div>

  <p class="fmore" style="border:2px dashed var(--stamp);padding:12px;margin:18px 0 14px;font-size:14px">
    <strong style="font-family:'JetBrains Mono',monospace;font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--stamp)">The fiction desk &middot; entirely made up</strong><br>
    Two conversations from the day after the semi&ndash;finals &mdash; <strong>The Monday Man</strong>, who was 7&ndash;7 and put the champion out, and <strong>The Afterthought</strong>, who won 10 games and has not been the favourite for a single week of these playoffs. <a href="#" onclick="goTo('fiction');return false;" style="color:var(--stamp)">Read them &rarr;</a>
    <em>Nobody said any of it.</em></p>
  <div class="ftools">
    <span class="ftlab">One week left</span>
    <a href="#" onclick="goTo('teams');return false;">Your lineup &amp; the waiver board &rarr;</a>
    <a href="#" onclick="goTo('evaluator');return false;">Price a 2027 pick &rarr;</a>
    <a href="#" onclick="goTo('draft26');return false;">Draft grades &rarr;</a>
  </div>
  <p class="fmore">The full season &mdash; 16 weeks of games, 12 rosters repriced, every trade logged, the
    waiver board and the whole history of this league &mdash; runs below.</p>
</section>
"""%(lead_figure_html, recaps, model_table(), php_table())
