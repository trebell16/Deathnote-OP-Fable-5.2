"""Shot 17 street level (scene 1, bottom of the tall picture, P ~1130..1920). roads, a round eye-like plaza, toy blocks"). white and pale fragments. The constructed ribbon roads, the ring-road plaza and the window-grid blocks are gone; every region is now painted the same way inside one poster layer (blur 1.3, contrast 1.7): black ground, shadowed surfaces as navy / blue-grey patches, the white and pale fragments as typed irregular shapes (point nudged), black marks on them, and seeded texture only inside typed zones (speck = small ovals in clusters, mottle = hard-edged blotches, a coarse nibble of the white fragments' edges). Nothing comes from a script. Coordinates are SCREEN coordinates of frame 2152 (S); the picture coordinate is P = S + 833. s17_city_street_fan.py    left of tower C: ragged white diagonal bands on black, loop-ramp cluster, kerbed ramp, the pale low block s17_city_street_deck.py   the elevated road as a band with a white kerb line, 17 piers in groups, the black curved facade with 29 lit windows read one by one, two white lanes and a navy road s17_city_street_plaza.py  pale ground with black arch openings and the big round bowl: far rim with three dark openings, stepped ramp, 11 radial ticks round navy patches, terrace lines. (In the s17_city_street_east.py   the avenue (a sheaf of diagonal pale / navy / white / black bands, tree masses, a queue of dark cars) and the east block (black and white bands of a low building, white roofs, tree blobs, a row of dark ovals with white rims) Typed items (shapes, marks, lines): fan 75, deck 71, plaza 65, avenue + east 137 = 348. outside this pass's edit list); this docstring and the moon module's NOTES are the current ones. the roads are now each ONE ribbon = a typed spine with a width (s17_city_street_kit.py: ribbon, kerbs, lane_dashes, car_marks; all generated along the typed spine): fan R1 / R5 (navy decks sharing a kerb line) and R6, the kerbed ramp, the elevated deck (two continuous kerb lines, dashes, cars), the white road under it (two lanes, continuous navy divider), the navy road, the avenue's lane at the black edge (C_SP, kerbs top to bottom), its navy lane (G_SP + taper), the carriageway (dashes, rows of dark cars), white band H_SP. Loose specks were cut to about 40 %, five floating blobs removed, three roofs given a dark side. between S y 480 and 640 are approximate; inner tone variation of white areas is seeded mottle, not read."""
from dn import *
import skia

from .s17_city_kit import poster
from .s17_city_street_kit import SY
from .s17_city_street_fan import draw_fan
from .s17_city_street_deck import draw_deck
from .s17_city_street_plaza import draw_plaza
from .s17_city_street_east import draw_avenue, draw_east


def draw_street(c):
    with xf(c, 0, SY), poster(c, 1.3, 1.7, 0.5):
        draw_fan(c)
        draw_plaza(c)
        draw_deck(c)
        draw_avenue(c)
        draw_east(c)
