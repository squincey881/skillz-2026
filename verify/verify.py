# -*- coding: utf-8 -*-
"""
Skillz guide claim verifier.

Three passes over the published HTML:
  1. TRACEABLE  every decimal figure in prose must resolve to a value in the
                model state files (or the allowlist). Catches stale copy.
  2. SUPERLATIVE comparative/superlative claims are parsed and, where the
                pattern is mechanically evaluable, checked against computed
                truth. Contradictions are errors; unparseable ones are REVIEW.
  3. MANIFEST   explicit assertions emitted by the generators (claims.json).

Exit 0 clean, 1 on any ERROR, 2 on usage problems.
"""
import io, json, os, re, sys, html as _html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from facts import Facts

HERE = os.path.dirname(os.path.abspath(__file__))
TOL  = 0.051
MARGIN_MAX = 60.0          # above this, a figure must be a recorded fact
MARGIN_CUE = re.compile(
    r'\b(by|swing|wasted|waste|left|needs?|short|behind|ahead|margin|gap|'
    r'more than|less than|difference|averages?|cost|up from|down from)\b', re.I)

# ---------------------------------------------------------------- text ----
def prose(path):
    h = open(path, encoding='utf-8').read()
    h = re.sub(r'<script\b.*?</script>', ' ', h, flags=re.S | re.I)
    h = re.sub(r'<style\b.*?</style>',  ' ', h, flags=re.S | re.I)
    h = re.sub(r'<[^>]+>', ' ', h)          # drops every attribute, incl. base64
    h = _html.unescape(h)
    return re.sub(r'[ \t\xa0]+', ' ', h)

def sentences(text):
    for raw in re.split(r'(?<=[.!?])\s+|\n+|\s{3,}', text):
        s = raw.strip()
        if len(s) > 12:
            yield s

# ------------------------------------------------------- pass 1: numbers --
def allowed(n, al):
    if round(n, 1) in {round(x, 1) for x in al['exact']}:
        return True
    for lo, hi, _ in al['ranges']:
        if lo <= n <= hi and abs(n - round(n)) < 1e-9:
            return True
    return False

def pass_traceable(text, F, al):
    known = F.all_numbers()
    kl = sorted(known)
    # A margin between two recorded figures is legitimate prose. But with
    # ~2000 recorded numbers almost ANY mid-range value is some pairwise
    # difference, which would swallow stale scores and projections outright.
    # So the relaxation is capped at MARGIN_MAX and requires margin language
    # in the sentence. Anything in the score range must be a recorded fact.
    diffs = set()
    for i, a in enumerate(kl):
        for b in kl[i + 1:]:
            d = round(b - a, 1)
            if 0 < d <= MARGIN_MAX:
                diffs.add(d)
    bad, derived = [], []
    for s in sentences(text):
        for m in re.finditer(r'(?<![\w.,])(\d{1,3}(?:,\d{3})*\.\d)(?![\d])', s):
            n = float(m.group(1).replace(',', ''))
            if allowed(n, al):
                continue
            if any(abs(n - k) <= TOL for k in known):
                continue
            if n <= MARGIN_MAX and MARGIN_CUE.search(s) and \
               any(abs(n - d) <= TOL for d in diffs):
                derived.append((n, s[:120]))      # a margin between two facts
                continue
            bad.append((n, s[:150]))
    return bad, derived

# --------------------------------------------------- pass 2: superlatives --
NAMES = r"(?:[A-Z]\.\s*)?[A-Z][a-zA-Z'\u2019.]+(?:\s+[A-Z][a-zA-Z'\u2019.]+)?"

SCOPE_WORDS = [
    (r'still alive|left in it|still standing|yet alive|teams? still', 'alive_w16'),
    (r'of the six|of the playoff six|playoff teams?', 'playoff_six'),
    (r'eliminated teams|teams already out|the eliminated',             'eliminated_w16'),
    (r'in the league|of the twelve|all twelve|any (?:other )?team',     'league'),
]
ORD = {'second': 2, 'third': 3, 'fourth': 4, 'fifth': 5, 'sixth': 6,
       'seventh': 7, 'eighth': 8, 'ninth': 9, 'tenth': 10}

# metrics a sentence's cited figure may resolve to, most specific first
RESOLVABLE = ['pf', 'ppw', 'champ', 'final', 'third', 'php', 'phptotal'] + \
             ['w%d' % i for i in range(1, 18)]

def detect_scope(s):
    """Return the sentence's scope, or '*AMBIGUOUS*' when it carries more than
    one. A sentence like 'third-highest of the week ... and leads the
    eliminated teams' holds two claims with different scopes; attaching one
    scope to the other claim manufactures a false error."""
    hits = [name for pat, name in SCOPE_WORDS if re.search(pat, s, re.I)]
    uniq = list(dict.fromkeys(hits))
    if len(uniq) > 1:
        return '*AMBIGUOUS*'
    return uniq[0] if uniq else None

def anchor_metric(F, owner, nums):
    """Identify the metric from the figure the sentence actually cites.

    Never guesses. Returns (metric, value) only when exactly one metric of
    this owner matches a cited figure; otherwise None, so the claim goes to
    REVIEW rather than being 'corrected' against the wrong column.
    """
    hits = []
    for n in nums:
        for m in RESOLVABLE:
            got = F.get(owner, m)
            if got is not None and abs(got - n) <= TOL:
                hits.append((m, n))
    uniq = {m for m, _ in hits}
    return hits[0] if len(uniq) == 1 else None

def pass_superlatives(text, F, week):
    errs, review = [], []
    SUP = re.compile(
        r'\b(?P<ord>second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth)?[\s\-\u2013]*'
        r'(?P<dir>highest|lowest|most|fewest|best|worst)\b', re.I)
    MORE = re.compile(r'\bmore than (?P<q>every|any|all|each)\b', re.I)
    ONLY = re.compile(r'\bthe only (?:man|team|one|owner)\b', re.I)

    for s in sentences(text):
        names = [F.who(n) for n in re.findall(NAMES, s)]
        names = [n for n in names if n]
        if not names:
            continue
        sc_name = detect_scope(s)
        nums = [float(x.replace(',', '')) for x in re.findall(r'(?<![\w.,])(\d{1,3}(?:,\d{3})*\.\d)(?![\d])', s)]
        has_sup, has_more, has_only = SUP.search(s), MORE.search(s), ONLY.search(s)
        if not (has_sup or has_more or has_only):
            continue

        if has_only:
            review.append(('only-claim', s[:170]))
            continue
        if sc_name == '*AMBIGUOUS*':
            review.append(('multi-scope', s[:170]))
            continue
        if not sc_name:
            review.append(('no-scope', s[:170]))
            continue
        scope = F.scope(sc_name)
        anc = anchor_metric(F, names[0], nums)
        if not anc:
            review.append(('metric-unresolved/%s' % sc_name, s[:170]))
            continue
        metric, _ = anc
        o = names[0]

        if has_more:
            mine = F.get(o, metric)
            others = [(F.get(x, metric), x) for x in scope
                      if x != o and F.get(x, metric) is not None]
            if others and mine <= max(others)[0]:
                top = max(others)
                errs.append(('more-than-all', s[:170],
                             '%s %s=%s but %s has %s' % (o, metric, mine, top[1], top[0])))
            continue

        want = ORD.get((has_sup.group('ord') or '').lower(), 1)
        high = has_sup.group('dir').lower() in ('highest', 'most', 'best')
        got, n_pool = F.rank(o, metric, scope, high_is_first=high)
        if got is None:
            review.append(('rank-unresolved', s[:170]))
        elif got != want:
            errs.append(('rank', s[:170],
                         '%s is #%d of %d by %s within %s; prose says #%d'
                         % (o, got, n_pool, metric, sc_name, want)))
    return errs, review

# ------------------------------------------------------ pass 3: manifest --
def pass_manifest(F):
    p = os.path.join(HERE, 'claims.json')
    if not os.path.exists(p):
        return [], 0
    errs = []
    claims = json.load(open(p, encoding='utf-8')).get('claims', [])
    for c in claims:
        o, metric, op, val = c['owner'], c['metric'], c['op'], c.get('value')
        got = F.get(o, metric)
        if got is None:
            errs.append(('manifest/missing', c.get('text', ''), f'no fact {o}/{metric}'))
            continue
        ok = {'==': lambda a, b: abs(a - b) <= TOL,
              '>':  lambda a, b: a > b,
              '<':  lambda a, b: a < b,
              '>=': lambda a, b: a >= b,
              '<=': lambda a, b: a <= b}[op](got, val)
        if not ok:
            errs.append(('manifest', c.get('text', ''), f'{o}/{metric}={got} fails {op} {val}'))
    return errs, len(claims)

# ----------------------------------------------------------------- main --
def _key(n, ctx):
    import hashlib
    return '%s|%s' % (n, hashlib.sha1(re.sub(r'\s+', ' ', ctx).strip()
                                      .encode('utf-8')).hexdigest()[:10])

def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('html')
    ap.add_argument('--week', type=int, default=16)
    ap.add_argument('--strict', action='store_true', help='REVIEW items also fail')
    ap.add_argument('--write-baseline', action='store_true',
                    help='record today\'s untraceable figures as accepted debt')
    a = ap.parse_args()

    F  = Facts()
    al = json.load(open(os.path.join(HERE, 'allowlist.json'), encoding='utf-8'))
    text = prose(a.html)

    untraceable, derived = pass_traceable(text, F, al)
    sup_errs, review = pass_superlatives(text, F, a.week)
    man_errs, n_man  = pass_manifest(F)

    print('=' * 72)
    print('SKILLZ CLAIM VERIFIER  ·  %s' % os.path.basename(a.html))
    print('=' * 72)

    # ---- baseline ratchet -------------------------------------------------
    # Figures the guide already published before the verifier existed are
    # accepted as debt, not silently blessed: they stay listed and countable,
    # and the build fails on any NEW untraceable figure. Drive the count down
    # by recording figures in state as each section is next regenerated.
    bpath = os.path.join(HERE, 'baseline.json')
    if a.write_baseline:
        json.dump({'_what': 'Untraceable figures accepted as pre-existing debt. '
                            'Never add to this by hand - it exists to be shrunk.',
                   '_recorded': __import__('datetime').date.today().isoformat(),
                   'keys': sorted({_key(n, c) for n, c in untraceable})},
                  io.open(bpath, 'w', encoding='utf-8'), indent=1)
        print('\nwrote baseline: %d figures accepted as debt' % len(untraceable))
        return 0
    base = set(json.load(io.open(bpath, encoding='utf-8'))['keys']) \
        if os.path.exists(bpath) else set()
    fresh = [(n, c) for n, c in untraceable if _key(n, c) not in base]
    old   = len(untraceable) - len(fresh)

    print('\n[1] UNTRACEABLE FIGURES  new %d · accepted debt %d · '
          '%d resolved as margins' % (len(fresh), old, len(derived)))
    for n, s in fresh[:40]:
        print('    NEW  %-8s %s' % (n, s))
    if len(fresh) > 40:
        print('    ... %d more' % (len(fresh) - 40))

    print('\n[2] COMPARATIVE CLAIMS   errors %d · review %d' % (len(sup_errs), len(review)))
    for kind, s, why in sup_errs:
        print('  ERROR  [%s] %s\n         -> %s' % (kind, s, why))
    for kind, s in review[:25]:
        print('  review [%s] %s' % (kind, s))
    if len(review) > 25:
        print('  ... %d more review items' % (len(review) - 25))

    print('\n[3] MANIFEST ASSERTIONS  (%d checked, %d failed)' % (n_man, len(man_errs)))
    for kind, s, why in man_errs:
        print('  ERROR  [%s] %s -> %s' % (kind, s, why))

    n_err = len(fresh) + len(sup_errs) + len(man_errs)
    if a.strict:
        n_err += len(review)
    print('\n' + '-' * 72)
    print('RESULT: %s   (%d errors, %d review)' %
          ('FAIL' if n_err else 'PASS', n_err, len(review)))
    return 1 if n_err else 0

if __name__ == '__main__':
    sys.exit(main())
