# -*- coding: utf-8 -*-
"""Fiction desk, Week 17 edition. Two interviews: the two finalists.
House rules: figures are numerals, never words, here too. Nobody said any of it."""
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))

F1 = [
 ('p','The kitchen table has a league printout on it, folded to the points column. He has not folded it to the standings.'),
 ('q','You were 7&ndash;7.'),
 ('a','&ldquo;I was 7&ndash;7.&rdquo;'),
 ('q','You have scored more points than anybody in this league. 1945.4 across the 16 weeks. More than Powell.'),
 ('a','&ldquo;I know what I scored. I have known all year. That is the part nobody wants to hear, so I stopped saying it around Week 9.&rdquo;'),
 ('q','Say it now.'),
 ('a','&ldquo;I lost seven games and I outscored the man who won 11. Both of those are facts about the same season. One of them got me a fourth seed and the other one got me nothing until a fortnight ago. You can call that bad luck or you can call it a schedule. I have called it both, depending on the week.&rdquo;'),
 ('q','You put the champion out with 122.3.'),
 ('a','&ldquo;I put the champion out with 69.4 and three Detroit Lions.&rdquo;'),
 ('p','He says this flatly, as a correction rather than a joke.'),
 ('a','&ldquo;At four o&rsquo;clock on Sunday I had 69.4 and he had 84.6 and it was over. Everybody watching had it over. Then Gibbs, Goff and Jameson Williams went out on Monday night and scored 52.9 between them and it was never close again.&rdquo;'),
 ('q','He left 45.3 points on his bench.'),
 ('a','&ldquo;Yes.&rdquo;'),
 ('q','His best available eight was 129.9. You scored 122.3.'),
 ('a','&ldquo;Then he beat me and did not notice. I am not going to pretend that is not what happened. Perine scored 33.1 in a shirt nobody was looking at. McCaffrey played and gave him 7.2. That is a 25.9&ndash;point decision made on a Sunday morning by a man who had already won his league twice.&rdquo;'),
 ('q','Does that take anything off it?'),
 ('a','&ldquo;Off what? I am in the final. He is playing for a hundred dollars. Nothing comes off it.&rdquo;'),
 ('p','He turns the printout over.'),
 ('a','&ldquo;What I would say is this. I have been on the other end of the exact same afternoon. Week 13 I scored 68.1 with 29.1 on the bench and nobody wrote a word about it, because I was 7&ndash;7 and it did not matter. It matters when it happens to the number&ndash;one seed. It happens to everybody.&rdquo;'),
 ('q','You are 57.9% in the final and 90.4% for the $50.'),
 ('a','&ldquo;Then I will probably win one of them and I am being told I will probably win both, which is a different sentence and a worse one to read on a Tuesday.&rdquo;'),
 ('q','Gibbs is questionable.'),
 ('a','&ldquo;Gibbs is questionable.&rdquo;'),
 ('p','The flatness goes out of it for the first time.'),
 ('a','&ldquo;He is 20.3 projected points a week. He is the most valuable player on any roster in this league and he is the reason I am sitting here, and on Friday a man in Detroit will decide my December with a sentence about an ankle. I have three Lions in one game again on Sunday. It won me the semi&ndash;final. I am aware of what else it can do.&rdquo;'),
 ('q','Haas has no designation against any of his eight starters.'),
 ('a','&ldquo;Haas has won 10 games and nobody has mentioned him for three weeks. That is the one I would be careful of. He put up 126.5 against Kevin Clemens without a single player doing anything remarkable &mdash; five men in double figures and no story. There is no way to prepare for that. You cannot hope somebody has an off week when nobody was having an on week to begin with.&rdquo;'),
 ('q','Last thing. A 7&ndash;7 champion.'),
 ('a','&ldquo;It would be the record this league deserves. 12 teams, 14 games, and the trophy goes to a man who lost half of them and scored the most points of anybody. Put it on the plate exactly like that. Do not round it up.&rdquo;'),
]
F2 = [
 ('p','He is not watching the television, which is showing the semi&ndash;final highlights he is in.'),
 ('q','You won 10 games. You have not been the favourite for one week of these playoffs.'),
 ('a','&ldquo;No.&rdquo;'),
 ('q','Does that bother you?'),
 ('a','&ldquo;It bothered me in October. In October I was 10&ndash;4 and reading that my roster was worth 103.9 a week and sixth in the league, and I remember thinking: sixth of 12, winning more than everybody but one. One of those numbers is describing a different team.&rdquo;'),
 ('q','The number has not moved. 103.4 now. Counihan is 109.9.'),
 ('a','&ldquo;And he was 7&ndash;7 while being worth more than me every single week of it. So one of us has been getting something the model cannot see, and it has not been him.&rdquo;'),
 ('q','You scored 126.5 on Sunday. Highest of the week.'),
 ('a','&ldquo;With nobody scoring 30. Smith&ndash;Njigba 25.7, Bryant 25.1, Mayfield 18.1, Pollard 18.0, the Chiefs 14.0. Five men doing their job. I have not needed a miracle all year and I have not had one.&rdquo;'),
 ('q','You benched Justin Herbert again. He threw 23.9. Mayfield started for 18.1.'),
 ('a','&ldquo;Yes.&rdquo;'),
 ('q','That is four weeks running.'),
 ('a','&ldquo;You have counted. I would expect nothing else.&rdquo;'),
 ('p','He lets it sit there longer than is comfortable.'),
 ('a','&ldquo;It cost me 24.1 points last week and 5.8 this week, and it has not cost me a game. I am aware that sentence has an expiry date and that the date may be Sunday. I start Mayfield because I decided in September how I was going to pick a quarterback and I have not seen a reason good enough to start guessing in the last week of the year.&rdquo;'),
 ('q','A 5.8&ndash;point mistake in a final is a lost final.'),
 ('a','&ldquo;So is a 5.8&ndash;point correction that goes the other way. That is the part people skip. Everybody who tells you to chase the hot quarterback is describing last Sunday, not next one.&rdquo;'),
 ('q','Powell left 45.3 on the bench and lost by 37.7.'),
 ('a','&ldquo;That is the thing about this fortnight. The number&ndash;one seed is out and the man who put him out was 7&ndash;7 and neither of those happened because of anything either of them is actually good at. Powell is still the strongest roster in the league &mdash; 118.8 a week, and he will prove it on Sunday for a hundred dollars.&rdquo;'),
 ('q','You are 42.1%.'),
 ('a','&ldquo;42.1% is not a long shot. It is a coin landing badly. Kevin Clemens went in at 5.6% and took the second favourite out. I have seven times that and eight fit starters.&rdquo;'),
 ('q','That is the one thing you have that he does not.'),
 ('a','&ldquo;It is the only thing, and I would not trade it for his roster. He has Gibbs questionable and three Lions in one game. If that game goes badly for Detroit he loses the final in a single afternoon and there is nothing on his bench that fixes it. I do not have a player who can win me the game on his own. I also do not have one who can lose it.&rdquo;'),
 ('q','You are also 2.5% for the $50.'),
 ('a','&ldquo;Then that is gone. 220.3 against his 271.7 with one week left. I would rather have the $600 and he can have the $50, which I believe is the arrangement he is also hoping for, in reverse.&rdquo;'),
 ('q','Last thing. You have never won this.'),
 ('a','&ldquo;I have never won this. I have also never been written about as though I were about to, which has suited me for 16 weeks. Sunday is the first day it stops being useful.&rdquo;'),
]

def _body(items, start):
    out=[]; n=start
    for kind,txt in items:
        if kind=='q': out.append('<p data-fiction="%d"><strong>%s</strong></p>'%(n,txt))
        else:         out.append('<p data-fiction="%d">%s</p>'%(n,txt))
        n+=1
    return '\n'.join(out), n

def build(fig1, fig2):
    """fig1/fig2: full <figure> HTML for each interview, or '' for none."""
    n=1
    h1=('<h3 class="fichead" data-fiction="%d">&ldquo;I put the champion out with 69.4 and three Detroit Lions.&rdquo;</h3>'%n); n+=1
    d1=('<p class="ficdek" data-fiction="%d">7&ndash;7 in the regular season, and more points than anybody in the league across all 16 weeks. The fourth seed on the afternoon he was losing and the Monday night he was not.</p>'%n); n+=1
    b1=('<p class="ficby" data-fiction="%d">By our correspondent &middot; A conversation that never occurred &middot; A kitchen table, a folded printout &middot; <strong>After Week 16</strong></p>'%n); n+=1
    body1,n=_body(F1,n)
    h2=('<h3 class="fichead" data-fiction="%d">&ldquo;Sixth of 12, winning more than everybody but one. One of those numbers is describing a different team.&rdquo;</h3>'%n); n+=1
    d2=('<p class="ficdek" data-fiction="%d">10 wins, the second seed, the highest score of Week 16 &mdash; and not one week of these playoffs spent as the favourite.</p>'%n); n+=1
    b2=('<p class="ficby" data-fiction="%d">By our correspondent &middot; A conversation that never occurred &middot; A front room, a television nobody is watching &middot; <strong>After Week 16</strong></p>'%n); n+=1
    body2,n=_body(F2,n)
    return """<!--FICTION:START-->
  <!-- ============ FEATURE 1 ============ -->
  <div class="fic">
  <span class="ficstamp">Invented &middot; Nobody said this &middot; Fiction</span>
%s
%s
%s
%s
%s
  </div>
  <!-- ============ FEATURE 2 ============ -->
  <div class="fic">
  <span class="ficstamp">Invented &middot; Nobody said this &middot; Fiction</span>
%s
%s
%s
%s
%s
  </div>
"""%(h1,d1,b1,fig1,body1,h2,d2,b2,fig2,body2), n-1
