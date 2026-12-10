"""The light that moves through the title cross (s11_title): a typed PROCEDURE. The cross is two white bars. Coloured light drifts through them: red and pink glows that swell, sweep along a bar and fade, and shadows that black a stretch of a bar out. Each of these is one EVENT below: ev(name, colour, keys, soft, tilt, rel, across) keys   : [(frame, lo, hi, amp[, tilt]), ...]  At a key frame the event covers the stretch lo..hi along the bar (the two half-strength points of its soft shoulders) with strength amp (0..1); between keys everything moves linearly. The first key is the start frame, the last key the end; a moving lo / hi is the travel of a colour front (positive = to the right on the horizontal bar, downward on the vertical bar). A stretch that runs past the end of a bar is typed as FAR. soft   : width of the shoulders (px over which the strength goes 0 -> 1, smoothstep), (lo side, hi side). tilt   : how far a front leans across the bar (px, far edge minus near edge: bottom minus top on the horizontal bar, right minus left on the vertical bar). across : strength at (near edge, centre line, far edge) of the bar, as factors: (0.3, 1, 0.3) is a glow that sits in the middle of the bar, (0.6, 0.8, 1) a shade that is heavier on the far side. Default: even across the bar. rel    : False = screen pixels along the bar (x on the horizontal bar, y on the vertical bar); (used in the pull-back, where the light arrives with the shrinking cross). Events are painted in list order over the white bar: RED ones tint it (weak red over white = pink), DARK ones take the light away (dark over white = grey, dark over red = deep crimson), a RED painted after a DARK is light coming up out of the dark, WHITE ones are a glow's hot core or a red that turns white. Their timing was then typed 880, 1115, 1180, 1350, 1580, 1880; vertical bar: y 60, 200, 320, 760, 880, 1020, two points left / right of its centre line and four in the crossing): where a curve passes half strength gives a front's position on that frame, its height gives the strength. The result was checked with side-by-side comparisons. Nothing here is a stored picture or a colour grid: three colours, and for each event where it is, how strong it is and when."""

WHITE = (0xfd, 0xf7, 0xfe)        # the bars at rest (frame 1060, anywhere on the cross)
RED = (0xf6, 0x1c, 0x52)          # the hot red glow (1170 above the crossing, 1228 right end, 1340 left end)
DARK = (0x0a, 0x00, 0x02)         # no light (1164 right arm, 1150 top of the vertical bar)


def ev(name, colour, keys, soft=160.0, tilt=0.0, rel=False, across=None):
    s = soft if isinstance(soft, (tuple, list)) else (soft, soft)
    return dict(name=name, col=colour, keys=[tuple(k) for k in keys], soft=(float(s[0]), float(s[1])),
                tilt=float(tilt), rel=bool(rel), across=across)


FAR = 9000.0                      # "past the end of the bar"
V_SOFT_K = 1.5

# ----------------------------------------------------------------------------- horizontal bar (x along the bar)
H_EVENTS = [
    # ---- the pull-back (946..1016): the light comes in with the shrinking cross
    ev("pull-back: crimson light fills the upper left of the bar (leaning front); 980..984 it spreads to the "
       "crossing as pink and whitens from the lower left; a pink patch stays next to the crossing to 1016", RED,
       [(946, -1500, -110, 1.0, -380), (964, -1500, -110, 1.0, -380), (972, -1500, -98, 1.0, -350),
        (976, -1500, -60, 0.9, -300), (980, -1500, -70, 0.8, -300), (984, -520, 40, 0.8, 200), (988, -330, 10, 0.72, 300),
        (992, -220, 0, 0.75, 150), (996, -170, 40, 0.55, 0), (1000, -170, 110, 0.35, 0), (1004, -170, 110, 0.22, 0),
        (1008, -170, 110, 0.1, 0), (1016, -170, 110, 0.0, 0)], soft=260, rel=True),
    ev("pull-back: the crimson is deep at first", DARK,
       [(946, -FAR, FAR, 0.45), (972, -FAR, FAR, 0.42), (976, -FAR, FAR, 0.3), (980, -FAR, FAR, 0.2),
        (984, -FAR, FAR, 0.0)], rel=True),
    ev("pull-back: the bar is unlit beyond that front, then only its right arm", DARK,
       [(946, -110, FAR, 0.97, -380), (964, -110, FAR, 0.97, -380), (972, -98, FAR, 0.97, -350),
        (976, -60, FAR, 0.97, -300), (980, -70, FAR, 0.97, -300), (984, 60, FAR, 0.97, -150), (990, 70, FAR, 0.97, -100),
        (994, 110, FAR, 0.6, 0), (998, 200, FAR, 0.0, 0)], soft=260, rel=True),
    ev("as the pull-back ends the left arm under D / E is a pale grey, not full white (the white letters stay "
       "readable on it)", DARK,
       [(980, -FAR, -330, 0.0), (984, -FAR, -330, 0.2), (988, -FAR, -330, 0.15), (992, -FAR, -330, 0.1),
        (996, -FAR, -330, 0.05), (1002, -FAR, -330, 0.0)], soft=220, rel=True),
    ev("pull-back: the far left of the bar glows red as well", RED,
       [(946, -FAR, -200, 0.5), (976, -FAR, -200, 0.5), (984, -FAR, -200, 0.0)], soft=100, rel=True),
    ev("the bar is dim next to the crossing as the cross settles", DARK,
       [(984, -170, 130, 0.0), (988, -170, 130, 0.4), (992, -170, 130, 0.25), (996, -170, 130, 0.17),
        (1000, -170, 130, 0.09), (1004, -170, 130, 0.05), (1010, -170, 130, 0.0)], soft=120, rel=True),
    ev("the light runs out along the right arm to its end (a broad front, 29 px a frame)", DARK,
       [(990, 1000, FAR, 0.0), (994, 1050, FAR, 0.98), (1000, 1237, FAR, 0.98), (1012, 1580, FAR, 0.98),
        (1022, 1880, FAR, 0.98), (1040, 2380, FAR, 0.98), (1056, 2900, FAR, 0.0)], soft=1300),
    ev("at rest the far left end is a touch dimmer", DARK,
       [(1030, -FAR, 200, 0.0), (1040, -FAR, 200, 0.05), (1098, -FAR, 200, 0.05), (1104, -FAR, 200, 0.0)], soft=200),
    # ---- the dark spell (1062..1264): the right arm goes dark, a shadow crosses the rest of the bar to the left
    #      end, a red glow lights up in it round the crossing, white light sweeps back in from the left
    ev("faint pink at the far left end", RED,
       [(1098, -FAR, 200, 0.0), (1104, -FAR, 200, 0.12), (1150, -FAR, 200, 0.12), (1160, -FAR, 200, 0.0)], soft=200),
    ev("red rises right of the crossing and spreads left to the end of the bar (1090..1166); it clears from the "
       "left end, then the white sweep takes it (40 px a frame, 1190..1218)", RED,
       [(1090, 1150, 1260, 0.0), (1100, 1100, 1260, 0.3), (1116, 1050, 1260, 0.6), (1128, 900, 1260, 0.8),
        (1136, 780, 1260, 0.9), (1144, 700, 1260, 1.0), (1150, 640, 1260, 1.0), (1156, 500, 1260, 1.0),
        (1160, 380, 1260, 1.0), (1166, 40, 1260, 1.0), (1172, 60, 1260, 1.0), (1176, 130, 1260, 1.0),
        (1180, 200, 1260, 1.0), (1190, 500, 1260, 1.0), (1193, 640, 1260, 1.0), (1196, 780, 1260, 1.0),
        (1200, 890, 1260, 1.0), (1211, 1115, 1260, 1.0), (1214, 1200, 1280, 1.0), (1218, 1300, 1320, 0.0)],
       soft=(300, 200)),
    ev("... the red runs ahead along the lower edge of the bar (about 8 frames early)", RED,
       [(1090, 1150, 1260, 0.0), (1100, 1050, 1260, 0.25), (1116, 900, 1260, 0.55), (1128, 700, 1260, 0.8),
        (1140, 560, 1260, 0.9), (1150, 480, 1260, 1.0), (1160, 380, 1260, 1.0), (1168, 380, 1260, 0.0)],
       soft=(300, 200), across=(0.0, 0.45, 1.0)),
    ev("the left arm dims slowly ahead of the shadow", DARK,
       [(1108, -FAR, 900, 0.0), (1120, -FAR, 900, 0.04), (1128, -FAR, 900, 0.07), (1132, -FAR, 900, 0.11),
        (1136, -FAR, 900, 0.14), (1140, -FAR, 900, 0.2), (1148, -FAR, 900, 0.2), (1156, -FAR, 900, 0.0)], soft=300),
    ev("the right end goes dark first (half dark at 1093)", DARK,
       [(1062, 1750, FAR, 0.0), (1072, 1750, FAR, 0.1), (1084, 1750, FAR, 0.25), (1092, 1750, FAR, 0.47),
        (1100, 1750, FAR, 0.7), (1108, 1750, FAR, 0.88), (1116, 1750, FAR, 0.96), (1132, 1750, FAR, 0.96),
        (1140, 1750, FAR, 0.0)], soft=300),
    ev("the right arm goes dark as a whole (half dark at 1106) and stays dark; the light comes back into it "
       "1208..1256", DARK,
       [(1070, 1250, FAR, 0.0), (1084, 1250, FAR, 0.1), (1092, 1250, FAR, 0.18), (1100, 1250, FAR, 0.32),
        (1104, 1250, FAR, 0.43), (1108, 1250, FAR, 0.55), (1112, 1250, FAR, 0.68), (1116, 1250, FAR, 0.78),
        (1120, 1250, FAR, 0.87), (1124, 1250, FAR, 0.93), (1132, 1250, FAR, 0.98), (1140, 1250, FAR, 0.99),
        (1204, 1250, FAR, 0.99), (1208, 1290, FAR, 0.99), (1216, 1320, FAR, 0.86), (1224, 1360, FAR, 0.65),
        (1232, 1410, FAR, 0.39), (1240, 1470, FAR, 0.19), (1248, 1525, FAR, 0.05), (1256, 1560, FAR, 0.0)],
       soft=300),
    ev("a shadow runs from there to the left end of the bar (30..60 px a frame, 1100..1166), then lifts from the "
       "left end (1175..1206)", DARK,
       [(1092, 1500, 1300, 0.99), (1100, 1440, 1300, 0.99), (1108, 1367, 1300, 0.99), (1116, 1277, 1300, 0.99),
        (1124, 1130, 1300, 0.99), (1128, 1040, 1300, 0.99), (1132, 930, 1300, 0.99), (1136, 860, 1300, 0.99), (1142, 640, 1300, 0.99),
        (1146, 500, 1300, 0.99), (1149, 310, 1300, 0.99), (1160, 60, 1300, 0.99), (1166, 20, 1300, 0.99),
        (1175, 60, 1300, 0.99), (1182, 310, 1300, 0.99), (1184, 500, 1300, 0.99), (1187, 640, 1300, 0.99),
        (1192, 900, 1300, 0.99), (1200, 1300, 1320, 0.99), (1206, 1500, 1520, 0.0)], soft=(1400, 300)),
    ev("the red glow lights up in the dark round the crossing 1156..1168; the white sweep takes it", RED,
       [(1134, 640, 1235, 0.0), (1144, 640, 1235, 0.22), (1152, 640, 1235, 0.22), (1156, 640, 1235, 0.27),
        (1160, 640, 1235, 0.6), (1164, 640, 1235, 0.88), (1168, 640, 1235, 1.0), (1188, 640, 1235, 1.0),
        (1196, 780, 1215, 1.0), (1200, 890, 1205, 1.0), (1211, 1115, 1200, 1.0), (1216, 1250, 1260, 0.0)],
       soft=(280, 200)),
    ev("a dark edge runs through the lower half of the bar ahead of the white sweep", DARK,
       [(1178, 860, 1260, 0.0), (1188, 860, 1260, 0.45), (1196, 860, 1260, 0.5), (1204, 860, 1260, 0.35),
        (1212, 860, 1260, 0.1), (1216, 860, 1260, 0.0)], soft=120, across=(0.0, 0.35, 1.0)),
    ev("red flash out of the dark at the right end 1196..1224", RED,
       [(1188, 1760, FAR, 0.0), (1196, 1760, FAR, 0.04), (1200, 1760, FAR, 0.09), (1204, 1760, FAR, 0.19),
        (1208, 1760, FAR, 0.24), (1212, 1760, FAR, 0.45), (1216, 1760, FAR, 0.74), (1220, 1760, FAR, 0.88),
        (1224, 1760, FAR, 0.95), (1256, 1760, FAR, 1.0), (1262, 1760, FAR, 1.0), (1264, 1760, FAR, 0.0)], soft=140),
    ev("... which turns white 1232..1264", WHITE,
       [(1228, 1760, FAR, 0.0), (1232, 1760, FAR, 0.1), (1236, 1760, FAR, 0.22), (1240, 1760, FAR, 0.33),
        (1244, 1760, FAR, 0.57), (1248, 1760, FAR, 0.68), (1252, 1760, FAR, 0.8), (1256, 1760, FAR, 0.9),
        (1262, 1760, FAR, 1.0), (1266, 1760, FAR, 1.0), (1270, 1760, FAR, 0.0)], soft=140),
    # ---- the red spell (1204..1412)
    ev("red wells up in the left arm (x 200, 1216) and spreads: to the left end by 1260, to the right at 7 px a "
       "frame as far as x 750 (1320); it draws back and greys in the fade", RED,
       [(1212, 200, 205, 0.0), (1218, 200, 220, 1.0), (1224, 180, 265, 1.0), (1232, 133, 320, 1.0),
        (1240, 100, 380, 1.0), (1252, 0, 440, 1.0), (1260, -300, 510, 1.0), (1268, -300, 542, 1.0),
        (1288, -300, 570, 1.0), (1296, -300, 605, 1.0), (1304, -300, 700, 1.0), (1320, -300, 750, 1.0),
        (1336, -300, 600, 1.0), (1352, -300, 500, 1.0), (1368, -300, 390, 1.0), (1384, -300, 390, 1.0),
        (1392, -300, 390, 0.43), (1404, -300, 390, 0.0)], soft=(200, 350)),
    ev("a red glow lights up left of the crossing 1252..1278 and fades slowly, drifting left", RED,
       [(1248, 580, 860, 0.0), (1256, 580, 860, 0.2), (1264, 580, 860, 0.55), (1272, 580, 860, 0.8),
        (1278, 570, 860, 0.95), (1292, 560, 860, 1.0), (1298, 560, 900, 1.0), (1320, 560, 900, 0.85),
        (1332, 540, 860, 0.78), (1348, 520, 800, 0.66), (1364, 500, 740, 0.5), (1380, 500, 720, 0.38),
        (1400, 500, 720, 0.22), (1412, 500, 720, 0.22)], soft=250, across=(1.0, 0.8, 0.3)),
    ev("the left end goes black 1208..1248; the red then comes up in it 1264..1344", DARK,
       [(1204, -FAR, 226, 0.0), (1212, -FAR, 226, 0.11), (1216, -FAR, 226, 0.38), (1224, -FAR, 226, 0.7),
        (1232, -FAR, 226, 0.89), (1248, -FAR, 226, 1.0), (1256, -FAR, 210, 1.0), (1264, -FAR, 200, 1.0),
        (1276, -FAR, 200, 0.9), (1300, -FAR, 200, 0.85), (1308, -FAR, 200, 0.65), (1320, -FAR, 200, 0.33),
        (1332, -FAR, 200, 0.13), (1344, -FAR, 200, 0.0)], soft=400),
    ev("a shadow drifts left through the left arm (8 px a frame), ahead along the lower edge, and stays on the "
       "arm faintly", DARK,
       [(1260, 800, 1050, 0.0), (1272, 800, 1050, 0.3), (1288, 770, 1050, 0.6), (1300, 690, 960, 0.5),
        (1312, 550, 800, 0.45), (1320, 440, 720, 0.52), (1334, 380, 600, 0.65), (1350, 380, 580, 0.55),
        (1368, 380, 560, 0.36), (1412, 380, 560, 0.33)], soft=200, tilt=-200),
    ev("the bar stays a little dim just right of the crossing", DARK,
       [(1256, 960, 1150, 0.0), (1272, 960, 1150, 0.15), (1296, 960, 1150, 0.27), (1320, 960, 1150, 0.18),
        (1372, 960, 1150, 0.14), (1412, 960, 1150, 0.14)], soft=200),
    ev("the right arm turns pink towards its end, redder as the cross fades", RED,
       [(1316, 1500, FAR, 0.0), (1324, 1500, FAR, 0.1), (1340, 1500, FAR, 0.22), (1356, 1500, FAR, 0.35),
        (1368, 1500, FAR, 0.47), (1376, 1500, FAR, 0.6), (1384, 1500, FAR, 0.73), (1392, 1500, FAR, 0.73),
        (1396, 1500, FAR, 0.6), (1400, 1500, FAR, 0.47), (1404, 1500, FAR, 0.22), (1410, 1500, FAR, 0.0)],
       soft=1200),
    ev("the fade takes the left end first", DARK,
       [(1368, -FAR, 250, 0.0), (1376, -FAR, 250, 0.15), (1380, -FAR, 250, 0.31), (1384, -FAR, 250, 0.5),
        (1388, -FAR, 250, 0.64), (1396, -FAR, 250, 0.68), (1412, -FAR, 250, 0.68)], soft=300),
    ev("... and the right end next", DARK,
       [(1384, 1650, FAR, 0.0), (1388, 1650, FAR, 0.09), (1392, 1650, FAR, 0.18), (1396, 1650, FAR, 0.36),
        (1400, 1650, FAR, 0.41), (1412, 1650, FAR, 0.41)], soft=300),
]

# ----------------------------------------------------------------------------- vertical bar (y along the bar)
V_EVENTS = [
    # ---- the pull-back and the settling (946..1040)
    ev("pull-back: red in the top arm; it fades to white and draws back upwards 988..1040", RED,
       [(946, -FAR, -130, 1.0), (984, -FAR, -130, 1.0), (988, -FAR, -115, 0.92), (992, -FAR, -110, 0.85),
        (1000, -FAR, -150, 0.67), (1012, -FAR, -230, 0.43), (1024, -FAR, -300, 0.2), (1032, -FAR, -320, 0.1),
        (1040, -FAR, -330, 0.0)], soft=200, rel=True),
    ev("pull-back: that red is crimson, darker to the right", DARK,
       [(946, -FAR, -130, 0.7), (972, -FAR, -130, 0.6), (976, -FAR, -130, 0.35), (980, -FAR, -130, 0.4), (992, -FAR, -130, 0.45),
        (996, -FAR, -130, 0.3), (1000, -FAR, -130, 0.16), (1008, -FAR, -130, 0.06), (1016, -FAR, -130, 0.0)],
       soft=90, rel=True, across=(0.15, 0.5, 1.0)),
    ev("... and from 996 it is a soft pink glow left of the centre line: the right side whitens first", WHITE,
       [(992, -FAR, -60, 0.0), (1000, -FAR, -60, 0.55), (1024, -FAR, -60, 0.55), (1040, -FAR, -60, 0.0)],
       soft=160, rel=True, across=(0.0, 0.15, 1.0)),
    ev("the top end is dim as the cross settles", DARK,
       [(988, -FAR, 130, 0.0), (992, -FAR, 130, 0.22), (1000, -FAR, 130, 0.12), (1008, -FAR, 130, 0.07),
        (1016, -FAR, 130, 0.03), (1028, -FAR, 130, 0.0)], soft=200),
    ev("pull-back: the crossing is unlit", DARK,
       [(946, -150, 70, 0.93), (988, -150, 70, 0.93), (998, -150, 70, 0.0)], soft=110, rel=True),
    ev("pull-back: the lower arm is grey, darker on the right; it lights up 984..1012", DARK,
       [(946, 60, FAR, 1.0), (960, 60, FAR, 1.0), (980, 60, FAR, 0.95), (984, 60, FAR, 0.88), (988, 60, FAR, 0.52),
        (992, 60, FAR, 0.35), (996, 60, FAR, 0.23), (1000, 60, FAR, 0.14), (1004, 60, FAR, 0.09),
        (1008, 60, FAR, 0.04), (1012, 60, FAR, 0.0)], soft=110, rel=True, across=(0.66, 0.8, 1.0)),
    ev("pink glow at the foot as the cross settles", RED,
       [(984, 940, FAR, 0.0), (988, 940, FAR, 0.6), (992, 940, FAR, 0.47), (996, 940, FAR, 0.35),
        (1000, 940, FAR, 0.22), (1004, 940, FAR, 0.1), (1008, 940, FAR, 0.08), (1014, 940, FAR, 0.0)], soft=160),
    # ---- the dark spell (1050..1220): the bar reddens, a shadow climbs from the foot through the crossing, the
    #      red glow lights up round the crossing, the top end goes black
    ev("the lower arm reddens 1084..1136; turns white 1196..1220", RED,
       [(1084, 680, FAR, 0.0), (1092, 680, FAR, 0.2), (1105, 680, FAR, 0.32), (1114, 680, FAR, 0.5),
        (1120, 680, FAR, 0.67), (1126, 680, FAR, 0.78), (1132, 680, FAR, 0.9), (1136, 680, FAR, 1.0),
        (1196, 680, FAR, 1.0), (1200, 680, FAR, 0.9), (1204, 680, FAR, 0.67), (1208, 680, FAR, 0.55),
        (1212, 680, FAR, 0.32), (1216, 680, FAR, 0.1), (1220, 680, FAR, 0.0)], soft=200),
    ev("the upper arm reddens 1104..1144, its top end last; turns white 1196..1224", RED,
       [(1104, 150, 700, 0.0), (1110, 150, 700, 0.12), (1116, 150, 700, 0.3), (1120, 150, 700, 0.45),
        (1124, 100, 700, 0.6), (1128, 70, 700, 0.7), (1132, 40, 700, 0.8), (1136, -30, 700, 0.88),
        (1140, -100, 700, 0.95), (1148, -200, 700, 1.0), (1196, -200, 700, 1.0), (1200, -200, 700, 0.7),
        (1204, -200, 700, 0.45), (1208, -200, 700, 0.22), (1212, -200, 700, 0.12), (1216, -200, 700, 0.06),
        (1224, -200, 700, 0.0)], soft=(160, 200)),
    ev("... as it reddens (1108..1140) the red is a blob right of the centre line: the left side stays white "
       "longer", WHITE,
       [(1106, -FAR, 520, 0.0), (1114, -FAR, 520, 0.8), (1128, -FAR, 520, 0.8), (1136, -FAR, 520, 0.5),
        (1144, -FAR, 520, 0.0)], soft=220, across=(1.0, 0.12, 0.0)),
    ev("the glow's core above the crossing whitens to pink from 1168", WHITE,
       [(1166, 130, 430, 0.0), (1172, 130, 430, 0.22), (1178, 130, 430, 0.33), (1188, 130, 430, 0.45),
        (1196, 130, 430, 0.5), (1212, 130, 430, 0.5), (1220, 130, 430, 0.0)], soft=(120, 150),
       across=(0.6, 1.0, 0.35)),
    ev("the white comes back into the upper arm from its left side 1198..1220 (the right side is pink last)", WHITE,
       [(1196, -FAR, 620, 0.0), (1202, -FAR, 620, 0.45), (1206, -FAR, 620, 0.8), (1216, -FAR, 620, 0.7),
        (1224, -FAR, 620, 0.0)], soft=240, across=(1.0, 0.7, 0.0)),
    ev("pink band in the lower arm, reddening to 1276, stronger on the left; gone by 1330", RED,
       [(1212, 700, 1040, 0.0), (1220, 700, 1040, 0.12), (1232, 720, 1040, 0.22), (1244, 720, 1040, 0.45),
        (1256, 720, 1030, 0.55), (1264, 720, 1020, 0.68), (1276, 710, 1000, 0.74), (1284, 700, 940, 0.72),
        (1290, 700, 860, 0.68), (1296, 700, 840, 0.47), (1300, 700, 840, 0.35), (1304, 700, 840, 0.22),
        (1308, 700, 840, 0.11), (1330, 700, 840, 0.0)], soft=(160, 300), across=(1.0, 0.9, 0.65)),
    ev("a shadow climbs the bar from the foot (15 px a frame, 1066..1130) and stays on the lower arm, heavier "
       "on the right; 1196..1216 it sinks back to the foot, which stays grey; it creeps up once more (to 1276) "
       "and sinks away by 1336", DARK,
       [(1050, 1700, FAR, 0.99, -160), (1066, 1500, FAR, 0.99, -160), (1088, 1250, FAR, 0.99, -160),
        (1106, 1020, FAR, 0.99, -160), (1115, 880, FAR, 0.99, -160), (1123, 760, FAR, 0.99, -160),
        (1130, 700, FAR, 0.99, -160), (1176, 700, FAR, 0.99, -160), (1190, 580, FAR, 0.99, -160),
        (1196, 580, FAR, 0.99, -160), (1200, 694, FAR, 0.99, -120), (1204, 772, FAR, 0.99, -80),
        (1208, 812, FAR, 0.99, -40), (1212, 905, FAR, 0.99, 0), (1216, 1015, FAR, 0.99, 0),
        (1232, 1006, FAR, 0.99, 0), (1240, 985, FAR, 0.99, 0), (1248, 957, FAR, 0.99, 0), (1256, 922, FAR, 0.99, 0),
        (1264, 880, FAR, 0.99, 0), (1276, 852, FAR, 0.99, 0), (1284, 887, FAR, 0.99, 0), (1288, 936, FAR, 0.99, 0),
        (1292, 971, FAR, 0.99, 0), (1296, 1034, FAR, 0.99, 0), (1300, 1083, FAR, 0.99, 0),
        (1304, 1132, FAR, 0.99, 0), (1308, 1174, FAR, 0.99, 0), (1316, 1237, FAR, 0.99, 0),
        (1322, 1272, FAR, 0.99, 0), (1336, 1400, FAR, 0.0, 0)], soft=700),
    ev("the upper arm and the crossing dim before the glow lights up (darkest 1148..1156, relit by 1168)", DARK,
       [(1116, 120, 700, 0.0), (1124, 120, 700, 0.11), (1132, 120, 700, 0.25), (1136, 120, 700, 0.34),
        (1140, 120, 700, 0.46), (1144, 120, 700, 0.54), (1148, 120, 700, 0.61), (1152, 120, 700, 0.61),
        (1156, 120, 700, 0.58), (1160, 120, 700, 0.4), (1164, 120, 700, 0.16), (1168, 120, 700, 0.05),
        (1172, 120, 700, 0.0)], soft=200),
    ev("... the crossing sooner and deeper", DARK,
       [(1100, 400, 700, 0.0), (1116, 400, 700, 0.25), (1124, 400, 700, 0.4), (1132, 400, 700, 0.5),
        (1140, 400, 700, 0.4), (1148, 400, 700, 0.2), (1156, 400, 700, 0.1), (1164, 400, 700, 0.0)], soft=150),
    ev("... but a spot of red stays lit in the upper arm, right of its centre line", RED,
       [(1120, 120, 280, 0.0), (1130, 120, 280, 0.55), (1156, 120, 280, 0.57), (1162, 120, 280, 0.4),
        (1168, 120, 280, 0.0)], soft=100, across=(0.0, 1.0, 0.9)),
    ev("the top end goes black 1120..1148 and lights up again slowly, from the left, to 1212", DARK,
       [(1110, -FAR, 130, 0.0), (1120, -FAR, 130, 0.12), (1128, -FAR, 130, 0.31), (1132, -FAR, 130, 0.55),
        (1136, -FAR, 130, 0.7), (1140, -FAR, 130, 0.85), (1144, -FAR, 130, 0.96), (1148, -FAR, 130, 1.0),
        (1164, -FAR, 130, 1.0), (1168, -FAR, 130, 0.84), (1172, -FAR, 130, 0.68), (1176, -FAR, 130, 0.57),
        (1180, -FAR, 130, 0.52), (1184, -FAR, 130, 0.36), (1192, -FAR, 130, 0.24), (1200, -FAR, 130, 0.15),
        (1204, -FAR, 130, 0.08), (1212, -FAR, 130, 0.0)], soft=140, across=(0.5, 0.75, 1.0)),
    # ---- the red spell (1212..1412)
    ev("the left side of the lower arm is in shadow 1256..1312", DARK,
       [(1250, 700, FAR, 0.0), (1264, 700, FAR, 0.1), (1276, 700, FAR, 0.15), (1288, 700, FAR, 0.28),
        (1296, 700, FAR, 0.2), (1308, 700, FAR, 0.08), (1316, 700, FAR, 0.0)], soft=160, across=(1.0, 0.3, 0.0)),
    ev("red in the upper arm from 1260, stronger on the left; it spreads to the crossing and to the top end, "
       "fading to pink", RED,
       [(1258, -300, 290, 0.0, -240), (1268, -300, 290, 0.23, -240), (1276, -300, 290, 0.5, -240),
        (1280, -300, 290, 0.77, -240), (1284, -300, 300, 0.9, -240), (1300, -300, 330, 0.9, -220),
        (1312, -300, 360, 0.9, -160), (1316, -300, 370, 0.82, -140), (1320, -300, 380, 0.8, -120), (1332, -300, 400, 0.8, -60),
        (1340, -200, 400, 0.77, 0), (1344, -200, 400, 0.68, 0), (1356, -200, 390, 0.63, 0), (1360, -200, 380, 0.55, 0),
        (1366, -200, 370, 0.45, 0), (1372, -200, 360, 0.32, 0), (1380, -200, 350, 0.2, 0), (1412, -200, 350, 0.16, 0)],
       soft=(140, 200), across=(1.0, 0.8, 0.1)),
    ev("a shadow passes down the upper arm and through the crossing (peak 1288)", DARK,
       [(1260, 160, 650, 0.0), (1268, 160, 650, 0.07), (1276, 160, 650, 0.21), (1284, 160, 650, 0.36),
        (1290, 160, 650, 0.37), (1296, 160, 650, 0.33), (1304, 160, 650, 0.25), (1312, 160, 650, 0.12),
        (1320, 160, 650, 0.07), (1332, 160, 650, 0.0)], soft=200, across=(1.0, 0.9, 0.7)),
    ev("... deepest in the crossing", DARK,
       [(1260, 380, 620, 0.0), (1284, 380, 620, 0.25), (1292, 380, 620, 0.25), (1308, 380, 620, 0.1),
        (1320, 380, 620, 0.0)], soft=100, across=(1.0, 0.8, 0.5)),
    ev("a mild shade stays on the upper arm, more on its right side", DARK,
       [(1288, -FAR, 300, 0.0), (1300, -FAR, 300, 0.2), (1330, -FAR, 300, 0.15), (1372, -FAR, 300, 0.12),
        (1412, -FAR, 300, 0.12)],
       soft=150, across=(0.75, 0.4, 1.0)),
    ev("... and on the right side of the crossing", DARK,
       [(1250, 300, 640, 0.0), (1264, 300, 640, 0.12), (1300, 300, 640, 0.18), (1372, 300, 640, 0.14),
        (1412, 300, 640, 0.14)], soft=120, across=(0.0, 0.3, 1.0)),
    ev("the top end dims 1260..1292 and stays dim, lifting a little", DARK,
       [(1248, -FAR, 130, 0.0), (1260, -FAR, 130, 0.07), (1268, -FAR, 130, 0.2), (1276, -FAR, 130, 0.43),
        (1284, -FAR, 130, 0.65), (1292, -FAR, 130, 0.75), (1304, -FAR, 130, 0.75), (1320, -FAR, 130, 0.68),
        (1336, -FAR, 130, 0.5), (1352, -FAR, 130, 0.32), (1364, -FAR, 130, 0.22), (1372, -FAR, 130, 0.18),
        (1412, -FAR, 130, 0.18)], soft=200),
]


# ----------------------------------------------------------------------------- reading an event
def state(e, f):
    """(lo, hi, amp, tilt) of event e at frame f, or None while it is off"""
    ks = e["keys"]
    if f < ks[0][0] or f > ks[-1][0]:
        return None
    a = b = ks[0]
    for i in range(len(ks) - 1):
        a, b = ks[i], ks[i + 1]
        if f <= b[0]:
            break
    u = (f - a[0]) / float(b[0] - a[0]) if b[0] > a[0] else 1.0
    amp = a[3] + (b[3] - a[3]) * u
    if amp <= 0.002:
        return None
    ta = a[4] if len(a) > 4 else e["tilt"]
    tb = b[4] if len(b) > 4 else e["tilt"]
    return a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u, amp, ta + (tb - ta) * u


def _shoulder(x):
    """smooth 0 -> 1 step, x = (position - front) / width"""
    t = min(1.0, max(0.0, x + 0.5))
    return t * t * (3.0 - 2.0 * t)


_SH = (-0.5, -0.38, -0.27, -0.16, -0.05, 0.05, 0.16, 0.27, 0.38, 0.5)


def profile(lo, hi, s_lo, s_hi):
    """strength (0..1) of a band lo..hi along the bar as gradient stops [(position, strength), ...]"""
    ps = sorted(set([lo + q * s_lo for q in _SH] + [hi + q * s_hi for q in _SH]))
    return [(p, _shoulder((p - lo) / s_lo) * _shoulder((hi - p) / s_hi)) for p in ps]


def across_profile(near, mid, far):
    """strength factor across a bar as gradient stops [(0..1 across, factor), ...]: near edge, centre line, far edge"""
    out = []
    for i in range(9):
        t = i / 8.0
        if t <= 0.5:
            u = t * 2.0
            out.append((t, near + (mid - near) * u * u * (3.0 - 2.0 * u)))
        else:
            u = (t - 0.5) * 2.0
            out.append((t, mid + (far - mid) * u * u * (3.0 - 2.0 * u)))
    return out
