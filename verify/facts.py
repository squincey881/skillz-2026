# -*- coding: utf-8 -*-
"""Fact engine: turns the model state files into a queryable table of truth."""
import io, json, os, re

STATE_DIR = os.environ.get('SKILLZ_STATE', '/home/claude/w16')

def _load(name):
    p = os.path.join(STATE_DIR, name)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}

class Facts:
    def __init__(self):
        self.S    = _load('model_state_v16.json')
        self.st   = _load('state16.json')
        self.odds = _load('odds16.json')
        self.php  = _load('php_all.json')
        import os as _os, json as _json
        _h = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'history.json')
        self.history = (_json.load(io.open(_h, encoding='utf-8'))['figures']
                        if _os.path.exists(_h) else {})
        self.owners = list(self.S.get('standings', {}).keys())
        self._alias()
        self._build()

    # ---- name resolution -------------------------------------------------
    def _alias(self):
        self.alias = {}
        for full in self.owners:
            first, last = full.split()[0], full.split()[-1]
            for k in (full, last, f"{first[0]}. {last}", f"{first} {last}"):
                self.alias.setdefault(k.lower(), full)
        # last names shared by two owners must stay ambiguous
        seen = {}
        for full in self.owners:
            seen.setdefault(full.split()[-1].lower(), []).append(full)
        for last, who in seen.items():
            if len(who) > 1:
                self.alias.pop(last, None)
        self.alias['beans'] = 'Kevin Flanagan'

    def who(self, s):
        return self.alias.get(s.strip().lower().rstrip('.,;:\u2019\'s'))

    # ---- metric table ----------------------------------------------------
    def _build(self):
        self.t = {}           # (owner, metric) -> value
        stand = self.S.get('standings', {})
        for o, row in stand.items():
            for k, v in row.items():
                if isinstance(v, (int, float)):
                    self.t[(o, k)] = float(v)
        for o, v in (self.S.get('ros_strength') or {}).items():
            self.t[(o, 'ppw')] = float(v)
        for metric, src in (('champ', self.odds.get('champ')),
                            ('final', self.odds.get('final')),
                            ('third', self.odds.get('third')),
                            ('php',   self.php),
                            ('phptotal', (self.S.get('playoff_high_points') or {})
                                          .get('banked_wk15_wk16'))):
            for o, v in (src or {}).items():
                self.t[(o, metric)] = float(v)
        # weekly scores from state16 (authoritative, all 12, all weeks)
        for wk, row in (self.st.get('weekly') or {}).items():
            for o, v in row.items():
                self.t[(o, 'w%s' % wk)] = float(v)
        # roster player values
        self.players = {}
        for o, lst in (self.S.get('rosters') or {}).items():
            for p in lst:
                self.players[(o, p['n'])] = p

    def get(self, owner, metric):
        return self.t.get((owner, metric))

    def all_numbers(self):
        """Every value recorded anywhere in the state files.

        The contract this enforces: a figure may appear in the guide only if
        the build wrote it to state first. Prose cannot invent numbers.
        """
        ns = set()
        def walk(x):
            if isinstance(x, bool):
                return
            if isinstance(x, (int, float)):
                ns.add(round(float(x), 1))
            elif isinstance(x, dict):
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        for src in (self.S, self.st, self.odds, self.php):
            walk(src)
        for k in self.history:                 # pinned league-history figures
            ns.add(round(float(k), 1))
        return ns

    # ---- scopes ----------------------------------------------------------
    def scope(self, name):
        sc = _load('scopes.json') if os.path.exists(os.path.join(STATE_DIR, 'scopes.json')) else {}
        here = os.path.join(os.path.dirname(__file__), 'scopes.json')
        if os.path.exists(here):
            sc = json.load(open(here, encoding='utf-8'))
        if name == 'league':
            return list(self.owners)
        return sc.get(name)

    def rank(self, owner, metric, scope, high_is_first=True):
        pool = [(self.get(o, metric), o) for o in scope if self.get(o, metric) is not None]
        pool.sort(reverse=high_is_first)
        for i, (_, o) in enumerate(pool, 1):
            if o == owner:
                return i, len(pool)
        return None, len(pool)

    def extreme(self, metric, scope, high=True):
        pool = [(self.get(o, metric), o) for o in scope if self.get(o, metric) is not None]
        if not pool:
            return None
        return (max if high else min)(pool)
