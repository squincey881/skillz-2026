# -*- coding: utf-8 -*-
"""Single source of truth for interview figure markup.

Used by build17.py when regenerating, and by place_art17.py when patching a
published page. Keeping the markup in one place stops the two drifting.
"""
import base64, os
ART = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'art')

def fig(filename, alt, caption, cls='illo ficillo'):
    with open(os.path.join(ART, filename), 'rb') as f:
        b64 = base64.b64encode(f.read()).decode('ascii')
    return ('<figure class="%s"><img src="data:image/jpeg;base64,%s" alt="%s">'
            '<figcaption>%s</figcaption></figure>' % (cls, b64, alt, caption))

# ---- Week 17 interview portraits, generated 29 Dec -----------------------------
COUNIHAN = dict(
    filename='counihan_w17_monday.jpg',
    alt=('Illustration: a man sitting alone late at night on a hard wooden chair, leaning '
         'forward with his elbows on his knees, lit only by a television out of frame'),
    caption=('Still up when everybody else had gone to bed &middot; Counihan, Monday night '
             '&middot; illustration, not a photograph'))

HAAS = dict(
    filename='haas_w17_firewood.jpg',
    alt=('Illustration: a bearded man in a wide&ndash;brimmed hat stacking split firewood '
         'against a dry&ndash;stone wall, placing one piece at a time'),
    caption=('One piece at a time, no audience, no hurry &middot; Haas, before the final '
             '&middot; illustration, not a photograph'))

def counihan(): return fig(**COUNIHAN)
def haas():     return fig(**HAAS)

LEAD = dict(
    filename='front_w17_ladder.jpg', cls='illo',
    alt=('Illustration: in a trophy room a man on a low stool stretches for a second trophy on a high shelf, '
         'a few inches out of reach, while another man strolls out of the door with the ladder'),
    caption=('So close, and Eric has the ladder &middot; Powell and Counihan &middot; illustration, not a photograph'))
def lead(): return fig(**LEAD)
