# -*- coding: utf-8 -*-
"""Regression tests: each case is an error that ACTUALLY SHIPPED this season.
Run before trusting the verifier after any change to it."""
import io, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, '..', 'index.html')

CASES = [
    # (label, prose injected into the page, must_fail, expected marker)
    ("wk15 'more than every team still alive' (shipped, front page, twice)",
     "<p>Behind it all, Patrick Hanna scored 127.0 in Week 15 \u2014 more than every team still alive.</p>",
     True, "more-than-all"),
    ("Powell 90.9 'second-lowest of the six' (shipped; it was the lowest)",
     "<p>Darryl Powell posted 90.9, the second-lowest of the six playoff teams.</p>",
     True, "rank"),
    ("stale projection figure not in any state file",
     "<p>Darryl Powell now projects 117.2 projected points a week.</p>",
     True, "UNTRACEABLE"),
    ("stale roster value",
     "<p>Eric Counihan's roster is worth 1,284.0 this week.</p>",
     True, "UNTRACEABLE"),
    ("a correct claim must NOT fail",
     "<p>Eric Counihan scored 149.4 in Week 15, the highest score of the week in the league.</p>",
     False, None),
]

def run(extra_html):
    src = io.open(PAGE, encoding='utf-8').read()
    marker = '<!--FRONT:START-->'
    doc = src.replace(marker, marker + extra_html, 1) if marker in src else src + extra_html
    fd, tmp = tempfile.mkstemp(suffix='.html'); os.close(fd)
    io.open(tmp, 'w', encoding='utf-8').write(doc)
    try:
        p = subprocess.run([sys.executable, os.path.join(HERE, 'verify.py'), tmp,
                            '--week', '16'], capture_output=True, text=True)
        return p.returncode, p.stdout
    finally:
        os.unlink(tmp)

base_rc, _ = run('')
print('baseline page: %s\n' % ('PASS' if base_rc == 0 else 'FAIL (fix before testing)'))

ok = True
for label, html, must_fail, marker in CASES:
    rc, out = run(html)
    caught = rc != 0
    hit = (marker is None) or (marker in out)
    good = (caught == must_fail) and (hit if must_fail else True)
    ok &= good
    print('%s  %s' % ('PASS' if good else 'FAIL', label))
    if not good:
        print('      expected %s, got rc=%d, marker %s' %
              ('failure' if must_fail else 'clean', rc, 'found' if hit else 'MISSING'))

print('\n%s' % ('ALL REGRESSION TESTS PASS' if ok else 'REGRESSION SUITE FAILED'))
sys.exit(0 if ok else 1)
