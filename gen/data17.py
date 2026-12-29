"""Week 17 edition data. Single source of truth for the generators in this folder.
Every figure here was written by the build from ESPN + the model, never typed from prose."""
WK16 = {  # owner -> (score, optimal, wasted)
 'Haas':(126.5,144.9,18.4), 'Counihan':(122.3,139.0,16.7), 'Quincey':(105.0,148.1,43.1),
 'Hanna':(96.1,111.2,15.1), 'Nairn':(95.7,110.2,14.5), 'Lombardi':(89.0,92.9,3.9),
 'Flanagan':(88.9,106.0,17.1), 'Powell':(84.6,129.9,45.3), 'K.Clemens':(82.9,120.4,37.5),
 'B.Clemens':(79.8,96.5,16.7), 'Walker':(73.0,92.2,19.2), 'Tinkham':(71.4,84.0,12.6)}
WK16_GAMES = [
 ('semi','Counihan',122.3,'Powell',84.6), ('semi','Haas',126.5,'K.Clemens',82.9),
 ('fifth','Flanagan',88.9,'B.Clemens',79.8), ('cons','Hanna',96.1,'Walker',73.0),
 ('cons','Quincey',105.0,'Tinkham',71.4), ('cons','Nairn',95.7,'Lombardi',89.0)]
PROJ = {'Powell':118.8,'Flanagan':110.5,'Counihan':109.9,'B.Clemens':108.3,'Hanna':105.6,
        'Haas':103.4,'Quincey':102.0,'Walker':100.7,'K.Clemens':100.2,'Lombardi':97.5,
        'Tinkham':94.6,'Nairn':89.3}
TITLE = {'Counihan':57.9,'Haas':42.1}
W17 = {'final':('Counihan',57.9,'Haas',42.1),'third':('Powell',72.0,'K.Clemens',28.0),
       'fifth':('Flanagan',52.8,'B.Clemens',47.2),'q_h':('Hanna',54.4,'Quincey',45.6),
       'w_n':('Walker',64.0,'Nairn',36.0),'l_t':('Lombardi',53.7,'Tinkham',46.3)}
PHP_BANKED = {'Counihan':271.7,'Hanna':223.1,'Haas':220.3,'K.Clemens':215.3,'Quincey':213.2,
 'Flanagan':194.9,'B.Clemens':178.3,'Powell':175.5,'Tinkham':167.8,'Nairn':158.3,
 'Lombardi':157.0,'Walker':155.6}
PHP_ODDS = {'Counihan':90.4,'Hanna':4.0,'Haas':2.5,'Quincey':1.2,'K.Clemens':1.2,'Flanagan':0.5,
 'Powell':0.1,'B.Clemens':0.0,'Tinkham':0.0,'Nairn':0.0,'Lombardi':0.0,'Walker':0.0}
PF16 = {'Counihan':1945.4,'Powell':1897.6,'Haas':1796.8,'Hanna':1759.7,'B.Clemens':1702.0,
 'Flanagan':1697.4,'K.Clemens':1628.7,'Quincey':1574.6,'Walker':1496.7,'Lombardi':1495.6,
 'Tinkham':1436.8,'Nairn':1420.6}
CAL = {'k':1.130218,'sigma':22.4677,'mean':103.40,'team_games':192,'n':200000}
TEAMNAME = {'Quincey':'Guardians of The Fantasy','Haas':'@haasomeone','Walker':'Aura Farmers',
 'Flanagan':'Love thy Nabers Waddle','Powell':'\U0001F3C6 The History Makers !!!!',
 'Counihan':'Team Racounihans','Hanna':'Beer is  My H2O','Lombardi':'Stu The Assassin',
 'B.Clemens':'RESPECT MY CONGLOMERATE','Nairn':"WHO'S NEXT?",'K.Clemens':'Folsom Bulldogz',
 'Tinkham':'Staff Infection'}
FULL = {'Quincey':'Sean Quincey','Haas':'Brian Haas','Walker':'Dannie Walker',
 'Flanagan':'Kevin Flanagan','Powell':'Darryl Powell','Counihan':'Eric Counihan',
 'Hanna':'Patrick Hanna','Lombardi':'James Lombardi','B.Clemens':'Brian Clemens',
 'Nairn':'Jon Nairn','K.Clemens':'Kevin Clemens','Tinkham':'Ken Tinkham'}
# fitness, from ESPN mRoster injuryStatus pulled 29 Dec; starters only unless marked bench
FITNESS = {
 'Haas':'No injury designation against any of his eight starters. On the bench: Lamar Jackson on injured reserve, Bucky Irving out, Brian Thomas Jr. questionable.',
 'Counihan':'Jahmyr Gibbs questionable &mdash; his only designation, and it is against the best player on his roster.',
 'Powell':'CeeDee Lamb questionable at receiver; Samaje Perine questionable and Kyle Monangai doubtful on the bench.',
 'Flanagan':'Drake London and Zach Charbonnet both questionable, both on the bench.',
 'B.Clemens':'Four designations &mdash; Bijan Robinson, DJ Moore and Carnell Tate questionable, J.J. McCarthy doubtful.',
 'K.Clemens':'No designation anywhere on the roster.',
 'Quincey':'No designation anywhere on the roster.',
 'Hanna':'Puka Nacua on injured reserve; nothing against a starter.',
 'Walker':'Drake Maye out, on injured reserve; nothing against a starter.',
 'Lombardi':'Davante Adams on injured reserve, Mike Evans questionable &mdash; both bench.',
 'Nairn':'Deebo Samuel Sr. questionable, on the bench.',
 'Tinkham':'Saquon Barkley on injured reserve; Mike Washington Jr. and Darren Waller questionable.'}
