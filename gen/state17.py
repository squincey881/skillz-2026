# -*- coding: utf-8 -*-
"""Patches the model state in place for Week 17, preserving schema skillz-model-state/1,
and emits the companion files the claim verifier reads."""
import io, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
ROOT=os.path.dirname(HERE); OUT='/home/claude/w17'
from data17 import *
S=json.load(open(os.path.join(ROOT,'verify','state_snapshot_w16.json'),encoding='utf-8'))
mod=json.load(open(OUT+'/model_w17.json',encoding='utf-8'))
det=json.load(open(OUT+'/wk16_detail.json',encoding='utf-8'))
cal=json.load(open(OUT+'/calib.json',encoding='utf-8'))
SHORT={v:k for k,v in FULL.items()}

assert S['schema']=='skillz-model-state/1'
S['generated']='2026-12-29'; S['through_week']=16
S['league']['notes']=('Regular season complete at Wk14. Wk15 quarter-finals and Wk16 semi-finals played. '
 'Wk17 is the final: Counihan v Haas. Powell (1 seed) eliminated in the semi-final.')
S['method']['calibration_k']=CAL['k']
S['method']['calibration_basis']=('observed %.2f pts/team-game over %d team-games, Weeks 1-16 '
 '(was 104.09/180 after Wk15)')%(CAL['mean'],CAL['team_games'])
S['method']['sim']['sigma']=CAL['sigma']
S['method']['sim']['sigma_basis']='pooled within-team SD of %d team-games (was 22.73 after Wk15)'%CAL['team_games']
S['method']['sim']['n']=CAL['n']
S['method']['sim']['weeks_remaining']='playoffs 17 only'
S['method']['sim']['seed']=20261229
S['method']['ros_source']=('4for4 rest-of-season. LAST GOOD PULL 22 Dec 2026. The 29 Dec attempt bounced '
 'to a login page and was NOT retried - never sign in on Sean\'s behalf. Ranks are therefore 7 days old; '
 'rosters are frozen so the effect is small, but say so in the guide. Seven players added since that pull '
 'have no rank: Hunter Henry/Samaje Perine/Matt Gay were priced from the 22 Dec waiver board; Harrison '
 'Wallace III, Elic Ayomanor, Jordan Watkins and the Chargers D/ST are priced just OUTSIDE the pull '
 'coverage (QB41 RB91 WR90 TE41 K33 DEF33), not at the 2.0k floor, which badly misprices a starter.')
# weekly scores: append Week 16
for full,row in S['standings'].items():
    row['w16']=WK16[SHORT[full]][0]
    row['pf16']=PF16[SHORT[full]]          # points for, Weeks 1-16 (reg season + playoffs)
S['ros_strength']={full:PROJ[SHORT[full]] for full in S['standings']}
S['rosters']={FULL[o]:[{'n':p['n'],'pos':p['pos'],'slot':p['slot'],'inj':p['inj'],'rk':p['rk'],
                        'ppw':p['ppw'],'v':p['v']} for p in pl] for o,pl in mod['teams'].items()}
S['wk16_detail']={FULL[o]:{'score':v['score'],'optimal':v['optimal'],'wasted':v['wasted'],
    'top':v['top'],'bench_best':v['bench_best'],'optimal_lineup':v['optimal_lineup']}
    for o,v in det.items()}
S.pop('provisional_for',None)
S['playoffs'].update({
 'wk16_results':[
   {'win':'Eric Counihan','ws':122.3,'lose':'Darryl Powell','ls':84.6,
    'note':'1 seed out. Powell optimal 129.9 beat what Counihan actually scored; 45.3 wasted, most of the week. Counihan was on 69.4 until three Lions scored 52.9 on Monday night.'},
   {'win':'Brian Haas','ws':126.5,'lose':'Kevin Clemens','ls':82.9,
    'note':'highest score of the week, nobody over 30. Haas benched Justin Herbert (23.9) for a 4th straight week.'}],
 'wk16_other':[{'win':'Kevin Flanagan','ws':88.9,'lose':'Brian Clemens','ls':79.8,'tier':'fifth'},
   {'win':'Patrick Hanna','ws':96.1,'lose':'Dannie Walker','ls':73.0,'tier':'consolation'},
   {'win':'Sean Quincey','ws':105.0,'lose':'Ken Tinkham','ls':71.4,'tier':'consolation'},
   {'win':'Jon Nairn','ws':95.7,'lose':'James Lombardi','ls':89.0,'tier':'consolation'}],
 'final':['Eric Counihan','Brian Haas'],
 'odds_title':{'Eric Counihan':57.9,'Brian Haas':42.1},
 'odds_third':{'Darryl Powell':72.0,'Kevin Clemens':28.0},
 'odds_fifth':{'Kevin Flanagan':52.8,'Brian Clemens':47.2},
 'wk17_schedule':('Verified against ESPN mMatchupScore 29 Dec: SIX matchups, no byes, all twelve play. '
   'Final Haas v Counihan; 3rd Powell v K. Clemens; 5th Flanagan v B. Clemens; '
   'Quincey v Hanna, Walker v Nairn, Lombardi v Tinkham.'),
 'n':CAL['n'],
 'note':('Powell eliminated. Counihan (7-7, 4 seed) reached the final having scored 1945.4 across 16 weeks, '
   'more than any other team. Fitness: Gibbs QUESTIONABLE is Counihan\'s only designation; Haas has none '
   'against a starter. No NFL team fielding a finalist starter has clinched seeding, so no Week 17 rest risk.')})
S['edition']='week17-final'
S['playoff_high_points'].update({'banked_wk15_wk16':{FULL[o]:v for o,v in PHP_BANKED.items()},
 'odds':{FULL[o]:v for o,v in PHP_ODDS.items()},
 'generator':'gen/ (php_all.py rebuilt as /home/claude/w17/php_all.py; generators now versioned in the repo)',
 'note':('Counihan leads on 271.7 by 48.6 with one week left and is 90.4%. Hanna 223.1/4.0%, '
   'Haas 220.3/2.5%, K. Clemens 215.3/1.2%, Quincey 213.2/1.2%. All twelve eligible and all twelve play.')})
S['pf_16wk']={FULL[o]:v for o,v in PF16.items()}
S['guide'].update({'headline':'Powell Had the Winning Lineup. He Never Played It.',
 'commit':'(pending)','contents':{'illustrations':3,'interviews':2,'sections':13,
 'narration':{'dispatch':9,'story':9,'fiction':62}}})
io.open(os.path.join(ROOT,'claude_state_w17.json'),'w',encoding='utf-8').write(
    json.dumps(S,ensure_ascii=False,indent=None,separators=(',',':')))

# ---- companion files for the verifier -----------------------------------------
os.makedirs(OUT,exist_ok=True)
json.dump(S,open(OUT+'/model_state_v16.json','w'),ensure_ascii=False)
json.dump({FULL[o]:v for o,v in PHP_ODDS.items()}, open(OUT+'/php_all.json','w'), ensure_ascii=False)
json.dump({'scores':{full:[row['w%d'%i] for i in range(1,17)] for full,row in S['standings'].items()},
           'through_week':16},open(OUT+'/state16.json','w'),ensure_ascii=False)
json.dump({'champ':{'Eric Counihan':57.9,'Brian Haas':42.1},
           'final':{'Eric Counihan':100.0,'Brian Haas':100.0},
           'third':{'Darryl Powell':72.0,'Kevin Clemens':28.0},
           'fifth':{'Kevin Flanagan':52.8,'Brian Clemens':47.2},
           'cons':{'Patrick Hanna':54.4,'Sean Quincey':45.6,'Dannie Walker':64.0,
                   'Jon Nairn':36.0,'James Lombardi':53.7,'Ken Tinkham':46.3},
           'proj':{FULL[o]:v for o,v in PROJ.items()},
           'sigma':CAL['sigma'],'k':CAL['k'],'mean':CAL['mean'],'n':CAL['n'],
           'pf_16wk':{FULL[o]:v for o,v in PF16.items()}},open(OUT+'/odds16.json','w'),ensure_ascii=False)
print('state written: through_week=%d, k=%.6f, sigma=%.4f'%(S['through_week'],CAL['k'],CAL['sigma']))
print('schema preserved:',S['schema'])

# ---- figures this build computed and the prose is entitled to cite -------------
# The contract: a figure may appear in the guide only if the build wrote it to
# state first. These are recorded here, not allowlisted, and each is derived.
S['recorded_figures']={
 'wk16_margins':{'Counihan-Powell':37.7,'Haas-K.Clemens':43.6,'Flanagan-B.Clemens':9.1,
                 'Quincey-Tinkham':33.6,'Hanna-Walker':23.1,'Nairn-Lombardi':6.7},
 'wk16_combined_lowest':168.7,
 'wk16_monday_lions':{'total':52.9,'Jahmyr Gibbs':22.4,'Jared Goff':17.5,'Jameson Williams':13.0,
                      'counihan_pre_monday':69.4},
 'final_projection_gap':6.5,
 'haas_qb_bench_delta':{'wk15':24.1,'wk16':5.8,'wk15_herbert':29.3,'wk16_herbert':23.9},
 'powell_optimal_margin_over_counihan':7.6,
 'wk15_carried':{'lombardi_wasted':82.2,'flanagan_best_available':158.0,'flanagan_wasted':52.0,
                 'counihan_wasted':15.9,'haas_proj_wk15':103.9},
 'note':'Derived by gen/ from ESPN box scores and the model; see gen/data17.py.'}
io.open(os.path.join(ROOT,'claude_state_w17.json'),'w',encoding='utf-8').write(
    json.dumps(S,ensure_ascii=False,separators=(',',':')))
json.dump(S,open(OUT+'/model_state_v16.json','w'),ensure_ascii=False)
print('recorded_figures added')
