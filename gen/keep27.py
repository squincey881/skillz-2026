# -*- coding: utf-8 -*-
"""Section: an early look at 2027 keepers.

Figures are numerals. Every ECR cited here is recorded in
model_state_w17.json under keeper_2027 so the verifier can trace it.
"""

# Best free agents by 2027 expert consensus rank, round-1/2 exclusion applied.
# (ecr, player, pos, team, note)
BOARD = [
 (70,  'Konata Mumpfield', 'WR', 'LAR', 'Quietly 23.4% rostered and the best-ranked man on the wire'),
 (78,  'Ted Hurst III',    'WR', 'TB',  'Rookie third-rounder; led his college class in air-yard share'),
 (84,  'Quentin Johnston', 'WR', 'LAC', 'Former NFL first-rounder, 27.1 in Week 14'),
 (91,  'Xavier Hutchinson','WR', 'HOU', '102.4 points without ever being startable'),
 (104, 'Omar Cooper Jr.',  'WR', 'NYJ', 'Rookie, 80.1 points, 20.4% rostered'),
 (109, 'Dalton Kincaid',   'TE', 'BUF', 'The most-rostered free agent in the league at 74.2%'),
 (113, "Ja'Kobi Lane",     'WR', 'BAL', 'Went around 196 in 2026 drafts; 3.8% rostered here'),
 (126, 'Brenton Strange',  'TE', 'JAX', '84.9 points, 37.6% rostered'),
 (128, 'Emanuel Wilson',   'RB', 'SEA', 'Usage climbing all month, 57.1% rostered'),
 (131, 'Cade Otton',       'TE', 'TB',  '75.0 points'),
 (137, 'Romeo Doubs',      'WR', 'NE',  ''),
 (139, 'DeMario Douglas',  'WR', 'NE',  '2027 free agent'),
 (143, 'Tank Dell',        'WR', 'HOU', ''),
]

# On the wire right now and permanently unkeepable: 2026 picks 1-24.
TRAP = [('De&rsquo;Von Achane', 'RB', 'MIA', 9, 24.7),
        ('A.J. Brown',          'WR', 'NE',  11, 57.9),
        ('Jalen Hurts',         'QB', 'PHI', 21, 23.2)]

def build():
    rows = '\n'.join(
      '      <tr><td>%s</td><td class="n">%s</td><td class="n">%s</td>'
      '<td class="n">%d</td><td class="n">R%d</td><td class="sub">%s</td></tr>'
      % (p, pos, tm, ecr, (ecr + 11) // 12, note)
      for ecr, p, pos, tm, note in BOARD)
    trap = '\n'.join(
      '      <tr><td>%s</td><td class="n">%s</td><td class="n">%s</td>'
      '<td class="n">%d</td><td class="n">%s%%</td></tr>' % (p, pos, tm, pick, own)
      for p, pos, tm, pick, own in TRAP)
    return """<details class="drop" id="keep27"><summary><span class="dropcap">An early look at 2027 keepers</span><span class="dropmore">The last roster move of the year &mdash; and why the wire cannot sell you a bargain</span></summary><div style="padding:12px 4px 4px">
  <p class="sub">Week 17 is the last week anybody can add a player. The rulebook shuts the wire
  from the championship game until after the 2027 draft, and a player who is not on a roster when
  the championship ends cannot be kept. Whatever anybody is going to do about next season, this is
  the week to do it.</p>

  <h4>The rule that decides it</h4>
  <p>Three lines of the rulebook do all the work. Each owner keeps <strong>two</strong> players.
  Anybody taken in the <strong>first or second round</strong> of the 2026 draft &mdash; overall
  picks 1 to 24 &mdash; <em>&ldquo;cannot be kept under any circumstances&rdquo;</em>, and that
  follows the player, not the owner. And a man picked up off the wire costs
  <em>&ldquo;a draft pick equal to their Average Draft Position as ranked by ESPN&rdquo;</em> on
  <strong>31 July 2027</strong>.</p>

  <p>Read that third line twice, because it is the one that spoils the fun.
  <strong>A player added off the wire can never be a bargain.</strong> His price is his draft
  position, and his draft position is what the market thinks he is worth, so the two cancel.
  You pay exactly what he is worth. Picking a good free agent is picking a good player; it is not
  a keeper edge, and no amount of shopping this week will make it one.</p>

  <p>The edge in this league has only ever come from the other direction: a player already on a
  roster at a 2026 draft round <em>cheaper</em> than what he will be worth next August. Those
  contracts were signed in the draft room four months ago. Nothing on the wire competes with them.</p>

  <h4>The best of the wire anyway</h4>
  <p class="sub">Ranked by 2027 expert consensus, with the round that consensus implies in a
  12&ndash;team draft. Everyone here is eligible &mdash; the round 1&ndash;2 exclusion has already
  been applied.</p>
  <div class="tw">
    <table>
      <thead><tr><th>Player</th><th class="n">Pos</th><th class="n">Team</th>
        <th class="n">2027 ECR</th><th class="n">&asymp; cost</th><th>Note</th></tr></thead>
      <tbody>
%s
      </tbody>
    </table>
  </div>

  <h4>Three men on the wire who cannot be kept at all</h4>
  <p class="sub">All three were taken in the first two rounds in August, dropped since, and are
  sitting in free agency this morning. Add them to win Week 17 by all means. They are rentals.</p>
  <div class="tw">
    <table>
      <thead><tr><th>Player</th><th class="n">Pos</th><th class="n">Team</th>
        <th class="n">2026 pick</th><th class="n">Rostered</th></tr></thead>
      <tbody>
%s
      </tbody>
    </table>
  </div>

  <p class="sub"><strong>Where these numbers come from.</strong> The 2027 ranks are an expert
  consensus board supplied to this paper and used for this edition only; the free&ndash;agent list
  and ownership are ESPN&rsquo;s, read on 29 December. Neither is the number the rules actually
  use. That one is ESPN&rsquo;s own ADP on 31 July 2027, which does not exist yet and will move a
  long way between now and then &mdash; after the NFL draft, after free agency, after camp. Treat
  everything above as a sense of direction, not a price. The one line that is not a forecast is
  the deadline: it really is this week.</p>
</div></details>""" % (rows, trap)
