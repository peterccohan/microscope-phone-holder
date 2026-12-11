"""
Swift M7000D binocular microscope phone holder (iPhone 18 Pro), two-part version
Parametric CadQuery model. All units mm.

Coordinates (as mounted):
  X = left/right along the line between the eyepieces
  Y = +Y toward YOU (the low side of the tilted shelf; phone rests against the fence here)
  Z = up along the eyepiece axis; Z=0 is the deck top surface

Build (v15): ONE piece, printed in place, sleeves down on the bed, no supports.
  Set TWO_PART = True for the v13/v14 two-part build instead.
  frame  - two eyepiece sleeves, side walls carrying a dovetail track with 1.5 mm detent teeth,
           fixed back rail. Walls reach the bed so everything above prints without supports.
  cradle - hooked landscape cradle, printed already trapped on the track; legs + flex detent tab.
           Snap it free after printing (0.3 mm gap over the wall tops).
  sizing rings - 30 mm and 37.5 mm rings at -0.4 / 0 / +0.4 mm to confirm the eyepiece fit first.
Run: pip install cadquery ; python scope_phone_shelf.py  (writes out/*.stl and out/assembly.step)
"""
import cadquery as cq

# ---------------- MEASURE THESE ----------------
D_L = 30.0          # left eyepiece (copper, diopter) top OD: same as the right (v13 print test)
D_R = 30.0          # right eyepiece OD: the 30 mm bore fit it perfectly (v13 print test)
IPD = 64.0          # eyepiece center-to-center, set the head and read the scale
RIM_DZ_L = 0.0      # +ve if the left eyepiece rim sits higher than the right
RIM_DZ_R = 0.0
TUBE_L_L = 52.5     # left eyepiece: black head surface to rim
TUBE_L_R = 52.5     # right eyepiece: black head surface to rim
D_L_BASE = 37.5     # left tube diameter down at the head (below the diopter ring)
D_R_BASE = 30.0
DIOP_OD = 37.0      # left diopter ring outer diameter (sleeve clears it so it can't jam)
DIOP_FROM_RIM = 30.0  # rim down to the top of the left knurled diopter ring (estimated from photos)

# ---------------- FIT / OPTICS ----------------
CLEAR = 0.30        # diametral clearance on the collar bore
RIB_INTERF = 0.25   # crush rib radial interference
WIN_W = 13.0  # sleeve window width
FLAT_WINDOWS = True # square-topped windows (bridged) instead of pointed arches
STRUT_W = 4.0       # sleeve cage struts (mm, at the outer surface)
STOP_LIP = 1.2      # flat part of the rim stop above its 45 deg cone
TIE_TOP_H = 6.0     # top sleeve-to-wall tie height
WIN_ANGLES = (30, 150, 240, 300)  # clear of ribs (90/210/330), slit (270) and beams (0/180)
GRIP_H = 7.0  # top grip band on the right sleeve
BOTTOM_GRIP_H = 5.0  # grip band at the base of each sleeve
BOTTOM_GAP = 1.0    # sleeve stops this far above the black head
BEAM_T, BEAM_W = 6.0, 10.0  # outer beams (X thickness, Y width)
WALL = 1.8  
LENS_ABOVE_RIM = 10.0   # camera lens front to eyepiece rim; ~eye point. Main tuning knob.
# iPhone 18 Pro: full-width camera plateau at the top edge; that end sits on the cradle foot
PLATEAU = 2.8       # plateau height above the flat back (18 Pro Max dummies: 11.54 - 8.75)
BUMP_H = 2.3        # lens rings beyond the plateau (dummies: 13.77 - 11.54)
RAIL_H = 3.5  # cradle foot height; plateau rests here, lenses float above the sleeves
RAIL_BACK_H = RAIL_H + 0.0   # landscape: foot and back rail both touch the case back, so same height (square to the eyepiece)

# ---------------- FRAME ----------------
DECK_T = 4.0                      # frame thickness
STRIP_W = 12.0                    # side strips (carry the cradle + rail screws)
STRIP_Y0, STRIP_Y1 = -51.0, 38.5  # strip length: back rail end, your end
BRIDGE_W = 8.0                    # bar tying the two sleeves together
SLOT_W = 3.4
FENCE_SLOT = (10.0, 35.0)         # cradle screw travel (y)
RAIL_SLOT = (-52.2, -51.8)        # (unused in the one-piece version)

# ---------------- ONE-PIECE / PRINT-IN-PLACE ----------------
WALL_T = 3.0  # side walls = beams, full depth
CENTRE_T = 4.0  # centre wall under the cradle and rail
WEB_T = 6.0           # cross web tying the sleeves
BACK_Y, BACK_W = -42.0, 3.0  # fixed back rail
DIAMOND = 18.0
DIAMOND_Y = ()  
KEEP_CENTRE = False   # centre wall + sleeve-to-sleeve web (removed: cradle bar and back rail now bridge)
WALL_BAND_Z = -20.5  # side walls are solid above this (dovetail + detent band)
SLIDE_GAP = 0.45      # lateral clearance, moving part to fixed part
Z_GAP = 0.30          # cradle bar over the wall tops (snap free after printing)
TRAVEL_Y0, TRAVEL_Y1 = 7.0, 31.0  # cradle stop-face travel = camera distance from phone top edge
PRINT_F = 19.0        # cradle position as printed
LEG_T = 8.0  
LEG_D0, LEG_D1 = 6.5, 2.5  # leg extent behind / in front of the stop face
DT_Z0, DT_Z1, DT_P = -9.5, -2.5, 2.5  # dovetail rail band and protrusion (45 deg)
STOP_P = 3.5          # end-block protrusion (past the leg's inner face)
PITCH = 2.0  # detent step
NUB_Y = -2.0  # nub position relative to the stop face
NUB_Z0, NUB_Z1 = -18.5, -13.5  
TAB_L, TAB_W, TAB_T, TAB_SLOT = 8.0, 5.0, 2.0, 0.8

# ---------------- BARS ----------------
BAR_L = None  # set from frame_x()
PHONE_T = 11.6         # thickness at the plateau end (18 Pro ~11.5, no case)
HOOK = 3.0             # hook reach over the screen edge
HOOK_T = 2.5
FENCE_LIP_H = PHONE_T + 0.8 + HOOK + 1.6  # cradle height above the foot (hook underside is chamfered 45 deg)
END_STOP = 3.0  # end walls on the cradle
END_STOPS_ON = False  # off: a cased phone in landscape overhangs both cradle ends
HOOK_SEG = 8.0       # hook is split into segments this long, centred on each plate post
POST_X, POST_Y = 3.0, 3.0   # leg post below the leg (tapers to the leg at 45 deg)
LEG_ROOT = 1.5       # full leg starts this far below the tab root
BAR_WIN_PITCH, BAR_POST = 18.0, 3.0   # cradle plate windows
FENCE_FOOT = 2.5  # foot the phone edge rests on, toward the phone (-Y)
FENCE_BODY = 2.5  # body behind the stop face (+Y)
RAIL_W = 5.0
NUT_AF, NUT_T = 5.6, 2.6   # M3 nut trap (across flats, depth)


def arch(plane, u0, u1, z0, z_peak, depth, offset):
    """Pointed (45 deg) window: vertical sides from z0, roof meeting at z_peak. Prints with no supports."""
    if FLAT_WINDOWS:   # square top: the band above bridges the gap instead of a pointed roof
        pts = [(u0, z0), (u1, z0), (u1, z_peak), (u0, z_peak)]
        return cq.Workplane(plane).workplane(offset=offset).polyline(pts).close().extrude(depth)
    w = u1 - u0
    zr = z_peak - w / 2
    if zr <= z0 + 1:
        return None
    pts = [(u0, z0), (u1, z0), (u1, zr), ((u0 + u1) / 2, z_peak), (u0, zr)]
    return cq.Workplane(plane).workplane(offset=offset).polyline(pts).close().extrude(depth)


def collar(D_top, D_base, rim_dz, tube_l, relief_od=0.0, relief_from_rim=0.0):
    """Full-length sleeve from the black head up to the eyepiece rim, plus spacer up to the deck.
    Returns (solid, cut, ribs, od, bot_z)."""
    rim_z = RAIL_H - BUMP_H - LENS_ABOVE_RIM + rim_dz
    top = -DECK_T
    if rim_z > top:
        raise ValueError("Eyepiece rim above deck bottom: lower LENS_ABOVE_RIM or raise RAIL_H")
    bot = rim_z - tube_l + BOTTOM_GAP
    # lower bore must slide over everything below the top grip band
    b_top = D_top + CLEAR
    b_low = max(D_top, D_base, relief_od) + CLEAR
    od = b_low + 2 * WALL
    grip_bot = rim_z - (relief_from_rim if relief_od else GRIP_H)
    sleeve = cq.Workplane("XY").workplane(offset=bot).circle(od / 2).extrude(top - bot)
    od_t = b_top + 2 * WALL
    if od - od_t > 0.2:
        z_s = grip_bot + (b_low - b_top) / 2          # above the inner 45 deg bore transition
        taper = (od - od_t) / 2
        ring = (cq.Workplane("XY").workplane(offset=z_s).circle(od / 2 + 2).circle(od / 2)
                .extrude(0.01))  # placeholder, replaced below
        outer = (cq.Workplane("XY").workplane(offset=z_s).circle(od / 2 + 0.01)
                 .workplane(offset=taper).circle(od_t / 2).loft())
        keep = outer.union(cq.Workplane("XY").workplane(offset=z_s + taper).circle(od_t / 2).extrude(top - z_s - taper + 1))
        upper = cq.Workplane("XY").workplane(offset=z_s).circle(od / 2 + 1).extrude(top - z_s + 1)
        sleeve = sleeve.cut(upper.cut(keep))
    stop = cq.Workplane("XY").workplane(offset=rim_z).circle((D_top - 4) / 2).extrude(1 - rim_z)
    h_c = (b_top - (D_top - 4)) / 2
    cone = (cq.Workplane("XY").workplane(offset=rim_z - 0.01).circle(b_top / 2)
            .workplane(offset=h_c + 0.01).circle((D_top - 4) / 2).loft())
    stop = stop.union(cone)
    lip_top = rim_z + h_c + STOP_LIP
    # above the lip the bore opens again at 45 deg (not a step), so the lip also prints upside down
    stop = stop.union(cq.Workplane("XY").workplane(offset=lip_top - 0.01).circle((D_top - 4) / 2)
                      .workplane(offset=h_c + 0.01).circle(b_top / 2).loft())
    stop = stop.union(cq.Workplane("XY").workplane(offset=lip_top + h_c - 0.01).circle(b_top / 2).extrude(1 - lip_top - h_c))
    gtop = cq.Workplane("XY").workplane(offset=grip_bot).circle(b_top / 2).extrude(rim_z - grip_bot)
    glow = cq.Workplane("XY").workplane(offset=bot - 1).circle(b_low / 2).extrude(grip_bot - bot + 1)
    slit = (cq.Workplane("XY").workplane(offset=bot - 1).center(0, -od / 2)
            .rect(2.0, WALL * 3 + (b_low - b_top)).extrude(rim_z - bot + 1))
    cut = stop.union(gtop).union(glow).union(slit)
    if b_low - b_top > 0.2:
        h_t = (b_low - b_top) / 2
        cut = cut.union(cq.Workplane("XY").workplane(offset=grip_bot - 0.01).circle(b_low / 2)
                        .workplane(offset=h_t + 0.01).circle(b_top / 2).loft())
    ribs = None
    def rib_set(z0, h, bore, target):
        nonlocal ribs
        rh = (bore - target) / 2 + RIB_INTERF
        for a in (90, 210, 330):
            r = (cq.Workplane("XY").workplane(offset=z0).transformed(rotate=(0, 0, a))
                 .center(bore / 2 - rh / 2 + 0.2, 0).rect(rh + 0.4, 1.6).extrude(h))
            ribs = r if ribs is None else ribs.union(r)
    # windows between the two grip bands (bare-bones)
    # Cage: everything between the grip bands is cut away except narrow struts on the
    # rib lines (90/210/330) and on each side of the slit (270). Flat window tops bridge.
    import math
    wz0, wpk = bot + BOTTOM_GRIP_H + 2.0, grip_bot - 2.0
    if wpk - wz0 > 3:
        R = od / 2 + 1.0
        d = math.degrees((STRUT_W / 2) / (od / 2))
        ds = math.degrees((1.0 + STRUT_W) / (od / 2))
        for a0, a1 in ((-30 + d, 90 - d), (90 + d, 210 - d), (210 + d, 270 - ds), (270 + ds, 330 - d)):
            n = max(3, int((a1 - a0) / 8))
            pts = [(0.0, 0.0)] + [(R * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
                                   R * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
            cut = cut.union(cq.Workplane("XY").workplane(offset=wz0).polyline(pts).close().extrude(wpk - wz0))
    # top-grip ribs start above the 45 deg bore taper, so they grow out of the wall (no floating islands)
    rz0 = grip_bot + max(0.0, (b_low - b_top) / 2) + 0.2
    rib_set(rz0, rim_z - rz0, b_top, D_top)          # grip near the top
    rib_set(bot, BOTTOM_GRIP_H, b_low, D_base)                 # grip at the base
    return sleeve, cut, ribs, od, bot


def sleeve_od(D, Db, relief=0.0):
    return max(D, Db, relief) + CLEAR + 2 * WALL


def frame_x():
    """X of the two side strips / beams / screw slots, just outside the wider sleeve."""
    od = max(sleeve_od(D_L, D_L_BASE, DIOP_OD), sleeve_od(D_R, D_R_BASE))
    return IPD / 2 + od / 2 + WALL_T / 2 - 1.0   # wall overlaps the wider sleeve by 1 mm


def _bot():
    """Lowest point of the sleeves = print bed."""
    bots = []
    for D, Db, dz, tl in ((D_L, D_L_BASE, RIM_DZ_L, TUBE_L_L), (D_R, D_R_BASE, RIM_DZ_R, TUBE_L_R)):
        rim_z = RAIL_H - BUMP_H - LENS_ABOVE_RIM + dz
        bots.append(rim_z - tl + BOTTOM_GAP)
    return min(bots)


def _wall_face():
    return frame_x() + WALL_T / 2       # outer face x of the side walls


def _box(x0, x1, y0, y1, z0, z1):
    xa, xb = min(x0, x1), max(x0, x1)
    ya, yb = min(y0, y1), max(y0, y1)
    za, zb = min(z0, z1), max(z0, z1)
    return cq.Workplane("XY").box(xb - xa, yb - ya, zb - za, centered=False).translate((xa, ya, za))


def _lock_x():
    """x positions (unsigned) of the lock parts."""
    wfx = _wall_face()
    lx0 = wfx + SLIDE_GAP
    lx1 = lx0 + LEG_T
    xo0 = lx1 + BK_GAP           # rail inner face
    xo1 = xo0 + OW_T             # rail outer face
    xb0 = xo1 + BTN_GAP          # button inner face
    return wfx, lx0, lx1, xo0, xo1, xb0, xb0 + BTN_T


def _rail_lock(side):
    """Frame side: outer rail with a long window and a row of square notches, held off the
    wall by two fins with 45 deg gussets (prints with no supports)."""
    wfx, lx0, lx1, xo0, xo1, xb0, xb1 = _lock_x()
    s = side
    y0 = TRAVEL_Y0 - LEG_D0 - SLIDE_GAP
    y1 = TRAVEL_Y1 + LEG_D1 + SLIDE_GAP
    r = _box(s * xo0, s * xo1, y0, y1, OW_Z0, OW_Z1)
    for (fa, fb) in ((y0 - 4.0, y0 + 0.01), (y1 - 0.01, y1 + 4.0)):
        r = r.union(_box(s * wfx, s * xo1, fa, fb, OW_Z0, OW_Z1))
        g = (cq.Workplane("XZ").workplane(offset=-fb)
             .polyline([(s * wfx, OW_Z0 + 0.01), (s * xo1, OW_Z0 + 0.01), (s * wfx, OW_Z0 - (xo1 - wfx))]).close()
             .extrude(fb - fa))
        r = r.union(g)
    # window for the button stem
    wy0 = TRAVEL_Y0 + PR_Y - 2.0 - 0.4
    wy1 = TRAVEL_Y1 + PR_Y + 2.0 + 0.4
    r = r.cut(_box(s * (xo0 - 0.5), s * (xo1 + 0.5), wy0, wy1, STEM_ROOT_Z - 0.1, STEM_Z1 + 0.4))
    # notches on the rail's inner face, one for every 2 mm step
    ys = sorted({round(TRAVEL_Y0 + t + k * PITCH, 3) for t in TOOTH_YS
                 for k in range(int((TRAVEL_Y1 - TRAVEL_Y0) / PITCH) + 1)})
    for yc in ys:
        r = r.cut(_box(s * (xo0 - 0.01), s * (xo0 + NOTCH_D), yc - NOTCH_W / 2, yc + NOTCH_W / 2,
                       TOOTH_Z0 - BK_GAP, TOOTH_Z1 + BK_GAP))
    return r


def _arm_cuts_and_adds(side):
    """Cradle side, local y: carve the spring arm out of the leg's outer layer, and add its
    teeth, the stem through the window, and the thumb button."""
    wfx, lx0, lx1, xo0, xo1, xb0, xb1 = _lock_x()
    s = side
    xa0 = lx1 - PR_T                 # arm inner face
    ya, yb = PR_Y - PR_W / 2, PR_Y + PR_W / 2
    sl = 0.8
    cut = _box(s * (xa0 - PR_GAP), s * xa0, ya, yb, PR_Z0, PR_Z1 + sl)          # flex room behind the arm
    cut = cut.union(_box(s * (xa0 - PR_GAP), s * (lx1 + 1), ya - sl, ya, PR_Z0, PR_Z1 + sl))
    cut = cut.union(_box(s * (xa0 - PR_GAP), s * (lx1 + 1), yb, yb + sl, PR_Z0, PR_Z1 + sl))
    cut = cut.union(_box(s * (xa0 - PR_GAP), s * (lx1 + 1), ya - sl, yb + sl, PR_Z1, PR_Z1 + sl))
    add = None
    for ty in TOOTH_YS:
        t = _box(s * (lx1 - 0.01), s * (lx1 + TOOTH_D), ty - TOOTH_W / 2, ty + TOOTH_W / 2, TOOTH_Z0, TOOTH_Z1)
        add = t if add is None else add.union(t)
    # stem: 45 deg ramp underneath, from the arm out through the window to the button
    L = xb0 + 0.01 - lx1
    stem = (cq.Workplane("XZ").workplane(offset=-(PR_Y + 2.0))
            .polyline([(s * (lx1 - 0.01), STEM_ROOT_Z), (s * (lx1 + L), STEM_ROOT_Z + L),
                       (s * (lx1 + L), STEM_Z1), (s * (lx1 - 0.01), STEM_Z1)]).close()
            .extrude(4.0))
    add = add.union(stem)
    zb0 = STEM_ROOT_Z + L
    btn = _box(s * xb0, s * xb1, PR_Y - BTN_W / 2, PR_Y + BTN_W / 2, zb0, BTN_TOP)
    # 45 deg chamfers where the button overhangs the 4 mm stem
    for sgn in (-1, 1):
        yy = PR_Y + sgn * BTN_W / 2
        ch = (cq.Workplane("YZ").workplane(offset=min(s * xb0, s * xb1) - 0.01)
              .polyline([(yy, zb0 - 0.01), (PR_Y + sgn * 2.0, zb0 - 0.01), (yy, zb0 + (BTN_W / 2 - 2.0))]).close()
              .extrude(BTN_T + 0.02))
        btn = btn.cut(ch)
    add = add.union(btn)
    return cut, add


def body_onepiece():
    """Fixed frame: sleeves, two full-depth side walls (the beams), a centre wall,
    a cross web between the sleeves, and the fixed back rail. Prints sleeves-down."""
    fx, bot = frame_x(), _bot()
    H = -bot
    specs = ((+1, D_L, D_L_BASE, RIM_DZ_L, TUBE_L_L, DIOP_OD, DIOP_FROM_RIM),   # your LEFT is +X (you sit at +Y)
             (-1, D_R, D_R_BASE, RIM_DZ_R, TUBE_L_R, 0.0, 0.0))
    solid, cuts, ribs = None, [], []
    for side, D, Db, dz, tl, rod, rfr in specs:
        x = side * IPD / 2
        sl, c, r, od, b = collar(D, Db, dz, tl, rod, rfr)
        od_top = D + CLEAR + 2 * WALL
        sl = sl.union(cq.Workplane("XY").workplane(offset=-DECK_T).circle(od_top / 2).extrude(DECK_T))
        solid = sl.translate((x, 0, 0)) if solid is None else solid.union(sl.translate((x, 0, 0)))
        # beam: ties this sleeve to its side wall over the full height
        x_out = side * fx
        for z0, hh, o in ((b, 4.0, od), (-TIE_TOP_H, TIE_TOP_H, od_top)):
            x_in = x + side * (o / 2 - 1.0)
            solid = solid.union(cq.Workplane("XY").workplane(offset=z0).center((x_in + x_out) / 2, 0)
                                .rect(abs(x_out - x_in), BEAM_W).extrude(hh))
        cuts.append(c.translate((x, 0, 0)))
        ribs.append(r.translate((x, 0, 0)))
    ymid, ylen = (STRIP_Y0 + STRIP_Y1) / 2, STRIP_Y1 - STRIP_Y0
    for side in (-1, 1):
        wall = cq.Workplane("XY").workplane(offset=bot).center(side * fx, ymid).rect(WALL_T, ylen).extrude(H)
        # lightening diamonds (self-supporting), kept clear of the sleeve
        for yc in DIAMOND_Y:
            d = (cq.Workplane("YZ").workplane(offset=side * fx - WALL_T)
                 .center(yc, bot + 4 + DIAMOND / 2).rect(DIAMOND / 1.414, DIAMOND / 1.414)
                 .extrude(2 * WALL_T).rotate((side * fx, yc, bot + 4 + DIAMOND / 2), (side * fx + 1, yc, bot + 4 + DIAMOND / 2), 45))
            wall = wall.cut(d)
        for (u0, u1) in ((STRIP_Y0 + 4, -BEAM_W / 2 - 3), (BEAM_W / 2 + 3, STRIP_Y1 - 5)):
            a = arch("YZ", u0, u1, bot - 1, WALL_BAND_Z - 1, 2 * WALL_T + 2, side * fx - WALL_T - 1)
            if a is not None:
                wall = wall.cut(a)
        # behind the sleeves the band only has to carry the back rail: open it up
        a = arch("YZ", STRIP_Y0 + 4, -BEAM_W / 2 - 3, WALL_BAND_Z - 1, -7.0, 2 * WALL_T + 2, side * fx - WALL_T - 1)
        wall = wall.cut(a)
        # dovetail rail on the outer face, between two end blocks
        wf = side * _wall_face()
        rail = (cq.Workplane("XZ").workplane(offset=-TRAVEL_Y1 - LEG_D1)      # XZ normal is -Y
                .polyline([(wf, DT_Z0), (wf + side * DT_P, DT_Z0 + DT_P), (wf + side * DT_P, DT_Z1 - DT_P), (wf, DT_Z1)]).close()
                .extrude(TRAVEL_Y1 + LEG_D1 - (TRAVEL_Y0 - LEG_D0)))
        wall = wall.union(rail)
        for (y0, y1) in ((TRAVEL_Y0 - LEG_D0 - 4.0 - SLIDE_GAP, TRAVEL_Y0 - LEG_D0 - SLIDE_GAP),
                         (TRAVEL_Y1 + LEG_D1 + SLIDE_GAP, min(TRAVEL_Y1 + LEG_D1 + SLIDE_GAP + 4.0, STRIP_Y1))):
            blk = (cq.Workplane("XZ").workplane(offset=-y1)
                   .polyline([(wf, DT_Z0 - STOP_P), (wf + side * STOP_P, DT_Z0), (wf + side * STOP_P, DT_Z1), (wf, DT_Z1)]).close()
                   .extrude(y1 - y0))
            wall = wall.union(blk)
        if BUCKLE:
            wall = wall.union(_rail_lock(side))
        else:
            n = int((TRAVEL_Y1 - TRAVEL_Y0) / PITCH) + 3
            for i in range(n):
                yc = TRAVEL_Y0 + NUB_Y - PITCH + i * PITCH
                v = (cq.Workplane("XY").workplane(offset=NUB_Z0 - 2)
                     .polyline([(wf + side * 0.01, yc - PITCH / 2), (wf - side * PITCH / 2, yc), (wf + side * 0.01, yc + PITCH / 2)]).close()
                     .extrude(NUB_Z1 - NUB_Z0 + 4))
                wall = wall.cut(v)
        solid = solid.union(wall)
    centre = cq.Workplane("XY").workplane(offset=bot).center(0, ymid).rect(CENTRE_T, ylen).extrude(H)
    for (u0, u1) in ((STRIP_Y0 + 4, -4.0), (4.0, STRIP_Y1 - 4)):
        a = arch("YZ", u0, u1, bot - 1, -6.0, CENTRE_T + 2, -CENTRE_T / 2 - 1)
        if a is not None:
            centre = centre.cut(a)
    web = cq.Workplane("XY").workplane(offset=-6.0).rect(IPD, WEB_T).extrude(6.0)
    back = (cq.Workplane("XY").center(0, BACK_Y).rect(2 * fx + WALL_T, BACK_W).extrude(RAIL_BACK_H)
            .edges("|X and >Z").fillet(1.0))
    if KEEP_CENTRE:
        solid = solid.union(centre).union(web)
    solid = solid.union(back)
    for c in cuts:
        solid = solid.cut(c)
    for r in ribs:
        solid = solid.union(r)
    return solid


def slider_onepiece(F=None):
    """Captive cradle: a hooked bar across the top, a leg down each side wall that hooks
    its dovetail, and a flex tab with a V nub that clicks into the sawtooth."""
    if F is None:
        F = PRINT_F
    fx, bot = frame_x(), _bot()
    wfx = _wall_face()
    lx0 = wfx + SLIDE_GAP                    # leg inner face |x|
    lx1 = lx0 + LEG_T
    top = RAIL_H + FENCE_LIP_H
    hook_tip_z = RAIL_H + PHONE_T + 0.8 + HOOK      # 45deg chamfer under the hook
    bar_x = 2 * lx1
    # cradle profile in local y (stop face at 0, phone toward -y), z absolute
    body_ = cq.Workplane("XY").workplane(offset=Z_GAP).center(0, FENCE_BODY / 2).rect(bar_x, FENCE_BODY).extrude(top - Z_GAP)
    foot = cq.Workplane("XY").workplane(offset=Z_GAP).center(0, -FENCE_FOOT / 2).rect(bar_x, FENCE_FOOT + 0.02).extrude(RAIL_H - Z_GAP)
    hook = (cq.Workplane("YZ").workplane(offset=-bar_x / 2)
            .polyline([(0.01, hook_tip_z - HOOK), (-HOOK, hook_tip_z), (-HOOK, top), (0.01, top)]).close()
            .extrude(bar_x))
    f = body_.union(foot).union(hook)
    # windows through the cradle plate between the foot and the hook (posts every ~BAR_WIN_PITCH)
    wz0, wz1 = RAIL_H + 1.0, hook_tip_z - HOOK - 1.0
    n = int((2 * lx1 - 2 * END_STOP) // BAR_WIN_PITCH)
    for i in range(n):
        xc = -lx1 + END_STOP + BAR_WIN_PITCH * (i + 0.5)
        f = f.cut(cq.Workplane("XY").workplane(offset=wz0).center(xc, FENCE_BODY / 2)
                  .rect(BAR_WIN_PITCH - BAR_POST, FENCE_BODY + 2).extrude(wz1 - wz0))
    # split the hook into short segments over the posts (bare-bones; phone edge still can't tip out)
    hz0 = hook_tip_z - HOOK - 0.5
    for i in range(n):
        xc = -lx1 + END_STOP + BAR_WIN_PITCH * (i + 0.5)
        gap = BAR_WIN_PITCH - HOOK_SEG
        f = f.cut(cq.Workplane("XY").workplane(offset=hz0).center(xc, -HOOK / 2 - 0.5)
                  .rect(gap, HOOK + 1.0).extrude(top - hz0 + 1))
    for sx in (-1, 1):   # phone end stops, sitting over the side walls
        if not END_STOPS_ON:
            continue
        x = sx * (lx1 - END_STOP / 2)     # at the bar ends, over the legs: max sideways travel
        f = f.union(cq.Workplane("XY").workplane(offset=RAIL_H - 0.01).center(x, -HOOK / 2)
                    .rect(END_STOP, HOOK + 0.02).extrude(hook_tip_z - HOOK - RAIL_H + 0.02))
    for side in (-1, 1):
        xc = side * (lx0 + LEG_T / 2)
        lz = (PR_Z0 - 1.5) if BUCKLE else (NUB_Z0 - TAB_L - LEG_ROOT)
        yc = (LEG_D1 - LEG_D0) / 2
        leg = cq.Workplane("XY").workplane(offset=lz).center(xc, yc).rect(LEG_T, LEG_D0 + LEG_D1).extrude(Z_GAP - lz + 0.01)
        # thin post from the bed, tapering out to the leg at 45 deg (no overhang)
        taper_h = max((LEG_D0 + LEG_D1 - POST_Y) / 2, (LEG_T - POST_X) / 2)
        pxc = side * (lx0 + POST_X / 2)          # post hugs the inner (wall) side of the leg
        post = cq.Workplane("XY").workplane(offset=bot).center(pxc, yc).rect(POST_X, POST_Y).extrude(lz - taper_h - bot + 0.01)
        taper = (cq.Workplane("XY").workplane(offset=lz - taper_h).center(pxc, yc).rect(POST_X, POST_Y)
                 .workplane(offset=taper_h).center(xc - pxc, 0).rect(LEG_T, LEG_D0 + LEG_D1).loft())
        leg = leg.union(post).union(taper)
        # dovetail groove = rail grown by SLIDE_GAP
        wf = side * wfx
        g = SLIDE_GAP
        groove = (cq.Workplane("XZ").workplane(offset=-LEG_D1 - 1)
                  .polyline([(wf, DT_Z0 - g * 2.4), (wf + side * (DT_P + g), DT_Z0 + DT_P - g * 0.4),
                             (wf + side * (DT_P + g), DT_Z1 - DT_P + g * 0.4), (wf, DT_Z1 + g * 2.4)]).close()
                  .extrude(LEG_D0 + LEG_D1 + 2))
        leg = leg.cut(groove)
        if BUCKLE:
            c_, a_ = _arm_cuts_and_adds(side)
            leg = leg.cut(c_).union(a_)
        else:
            # flex tab: pocket from the outside leaves a thin tab on the inner side.
            # Tab is rooted at the BOTTOM (prints on the leg) with its free end up.
            tz0, tz1 = NUB_Z0 - TAB_L, NUB_Z1 + 1.0
            tab_y = NUB_Y
            h = tz1 - tz0 + TAB_SLOT
            pocket = (cq.Workplane("XY").workplane(offset=tz0)
                      .center(side * (lx0 + TAB_T + (LEG_T - TAB_T) / 2 + 0.5), tab_y).rect(LEG_T - TAB_T + 1, TAB_W + 2 * TAB_SLOT).extrude(h))
            slots = None
            for dy in (-(TAB_W + TAB_SLOT) / 2, (TAB_W + TAB_SLOT) / 2):
                sl_ = (cq.Workplane("XY").workplane(offset=tz0)
                       .center(side * (lx0 + LEG_T / 2), tab_y + dy).rect(LEG_T + 2, TAB_SLOT).extrude(h))
                slots = sl_ if slots is None else slots.union(sl_)
            endgap = (cq.Workplane("XY").workplane(offset=tz1)
                      .center(side * (lx0 + LEG_T / 2), tab_y).rect(LEG_T + 2, TAB_W + 2 * TAB_SLOT).extrude(TAB_SLOT))
            leg = leg.cut(pocket).cut(slots).cut(endgap)
            # V nub on the tab's inner face, in register with a groove, SLIDE_GAP off it
            lf = side * lx0
            nub = (cq.Workplane("XY").workplane(offset=NUB_Z0)
                   .polyline([(lf + side * 0.01, tab_y - PITCH / 2), (lf - side * (PITCH / 2 - SLIDE_GAP * 1.414 + SLIDE_GAP), tab_y), (lf + side * 0.01, tab_y + PITCH / 2)]).close()
                   .extrude(NUB_Z1 - NUB_Z0))
            leg = leg.union(nub)
        f = f.union(leg)
    return f.translate((0, F, 0))


def onepiece():
    return body().union(slider())


def _unused_nut_traps(bar, y_screw):
    for sx in (-frame_x(), frame_x()):
        hole = cq.Workplane("XY").workplane(offset=-1).center(sx, y_screw).circle(1.7).extrude(30)
        trap = cq.Workplane("XY").workplane(offset=-0.01).center(sx, y_screw).polygon(6, NUT_AF / 0.866).extrude(NUT_T)
        # nut trap opens on the bottom face; screw comes up from under the deck
        bar = bar.cut(hole)
    return bar


def bar_l():
    return 2 * frame_x() + STRIP_W


def fence():
    """Hooked cradle. Local: z=0 on deck, phone edge stop face at y=0, phone toward -Y.
    Print it lying on its back face (+Y) so the hook needs no support."""
    top = RAIL_H + FENCE_LIP_H
    foot = cq.Workplane("XY").center(0, (FENCE_BODY - FENCE_FOOT) / 2).rect(bar_l(), FENCE_FOOT + FENCE_BODY).extrude(RAIL_H)
    body = cq.Workplane("XY").workplane(offset=RAIL_H).center(0, FENCE_BODY / 2).rect(bar_l(), FENCE_BODY).extrude(FENCE_LIP_H)
    hook_z = min(RAIL_H + PHONE_T + 0.8, top - HOOK_T)
    hook = cq.Workplane("XY").workplane(offset=hook_z).center(0, -HOOK / 2 + 0.01).rect(bar_l(), HOOK + 0.02).extrude(top - hook_z)
    f = foot.union(body).union(hook)
    # end stops: close both ends of the phone slot so it can't slide out sideways
    for sx in (-1, 1):
        x = sx * (bar_l() / 2 - END_STOP / 2)
        f = f.union(cq.Workplane("XY").workplane(offset=RAIL_H - 0.01).center(x, -HOOK / 2)
                    .rect(END_STOP, HOOK + 0.02).extrude(hook_z - RAIL_H + 0.02))
    ys = FENCE_BODY / 2 + 0.5
    for sx in (-frame_x(), frame_x()):
        f = f.cut(cq.Workplane("XY").workplane(offset=-1).center(sx, ys).circle(1.7).extrude(top + 2))
        f = f.cut(cq.Workplane("XY").workplane(offset=top - NUT_T).center(sx, ys)
                  .polygon(6, NUT_AF / 0.866).extrude(NUT_T + 1))
    return f, ys


def rail():
    r = cq.Workplane("XY").rect(bar_l(), RAIL_W).extrude(RAIL_BACK_H).edges("|X and >Z").fillet(1.0)
    for sx in (-frame_x(), frame_x()):
        r = r.cut(cq.Workplane("XY").workplane(offset=-1).center(sx, 0).circle(1.7).extrude(20))
        r = r.cut(cq.Workplane("XY").workplane(offset=RAIL_BACK_H - NUT_T).center(sx, 0)
                  .polygon(6, NUT_AF / 0.866).extrude(NUT_T + 1))
    return r


def fittest():
    """Six 8 mm sizing rings: three for the 25 mm tops, three for the 30 mm left base,
    bored for nominal -0.4 / 0 / +0.4 mm. Notches on the rim: 1 = small, 2 = nominal, 3 = large."""
    parts = None
    sizes = [(D_R, -0.4), (D_R, 0.0), (D_R, 0.4), (D_L_BASE, -0.4), (D_L_BASE, 0.0), (D_L_BASE, 0.4)]
    x = 0.0
    for i, (D0, dd) in enumerate(sizes):
        D = D0 + dd
        b = D + CLEAR
        od = b + 2 * WALL
        x += od / 2 + (0 if i == 0 else 4)
        ring = cq.Workplane("XY").center(x, 0).circle(od / 2).circle(b / 2).extrude(8)
        ring = ring.cut(cq.Workplane("XY").workplane(offset=-1).center(x, -od / 2).rect(2.0, WALL * 3).extrude(10))
        for a in (90, 210, 330):
            rh = RIB_INTERF + 0.15
            ring = ring.union(cq.Workplane("XY").center(x, 0).transformed(rotate=(0, 0, a))
                              .center(b / 2 - rh / 2 + 0.2, 0).rect(rh + 0.4, 1.6).extrude(8))
        for k in range(i % 3 + 1):
            ring = ring.cut(cq.Workplane("XY").workplane(offset=6.8).center(x - 3 + 3 * k, od / 2 - 0.5).rect(1.2, 3).extrude(2))
        parts = ring if parts is None else parts.union(ring)
        x += od / 2
    return parts


# ---------------- BUCKLE LOCK (v16) ----------------
BUCKLE = True          # squeeze-to-release lock instead of the old V-detent
PR_T, PR_W = 1.5, 6.0  # spring arm (in the cradle leg's outer layer): thickness, width
PR_GAP = 1.6           # room behind the arm so it can flex in
PR_Z0, PR_Z1 = -26.0, -11.0   # arm root (bottom) and free top end
PR_Y = -2.0            # arm centre, relative to the cradle stop face
TOOTH_W, TOOTH_D = 0.8, 1.0
TOOTH_Z0, TOOTH_Z1 = -14.4, -11.4
TOOTH_YS = (-4.0, -2.0, 0.0)   # three teeth, 2 mm pitch
BK_GAP = 0.35          # print-in-place clearance around the lock parts
OW_T = 2.4             # outer rail wall thickness
OW_Z0, OW_Z1 = -25.0, -9.0
NOTCH_W = TOOTH_W + 2 * BK_GAP * 0.85
NOTCH_D = TOOTH_D + BK_GAP
BTN_GAP = 1.2          # button to rail gap = press travel
BTN_T, BTN_W, BTN_TOP = 1.5, 6.0, -9.5
STEM_Z1 = -15.6        # top of the stem through the window; bottom is a 45 deg ramp
STEM_ROOT_Z = -21.5

# ======================= TWO-PART VERSION (no print-only material) =======================
TWO_PART = False   # one piece, print in place (v15)
RAIL_OFFSET = 55.0     # back rail sits this far behind the cradle stop face (rides with the cradle)
RUN_W, RUN_H = 3.0, 3.0   # carriage runners riding on the band tops (+ one down the middle)
BACK_BAND_H = 5.0      # band height behind the track
CROSS_W = 6.0          # sleeve-to-sleeve tie width
INSTALL_F = -4.0       # carriage drops onto the track here (behind the dovetail), then slides forward


def body():
    if not TWO_PART:
        return body_onepiece()
    return frame2()


def slider(F=None):
    if not TWO_PART:
        return slider_onepiece(F)
    return carriage(F)


def frame2():
    """Frame: two sleeves, top ties, and a 20 mm track band each side. Nothing reaches
    down to the bed except the sleeves, because it prints UPSIDE DOWN (top face on the bed)."""
    fx = frame_x()
    specs = ((+1, D_L, D_L_BASE, RIM_DZ_L, TUBE_L_L, DIOP_OD, DIOP_FROM_RIM),   # your LEFT is +X (you sit at +Y)
             (-1, D_R, D_R_BASE, RIM_DZ_R, TUBE_L_R, 0.0, 0.0))
    solid, cuts, ribs = None, [], []
    for side, D, Db, dz, tl, rod, rfr in specs:
        x = side * IPD / 2
        sl, c, r, od, b = collar(D, Db, dz, tl, rod, rfr)
        od_top = D + CLEAR + 2 * WALL
        sl = sl.union(cq.Workplane("XY").workplane(offset=-DECK_T).circle(od_top / 2).extrude(DECK_T))
        sl = sl.translate((x, 0, 0))
        x_in = x + side * (od_top / 2 - 1.0)
        tie = (cq.Workplane("XY").workplane(offset=-TIE_TOP_H).center((x_in + side * fx) / 2, 0)
               .rect(abs(side * fx - x_in), BEAM_W).extrude(TIE_TOP_H))
        solid = sl.union(tie) if solid is None else solid.union(sl).union(tie)
        cuts.append(c.translate((x, 0, 0)))
        ribs.append(r.translate((x, 0, 0)))
    # cross tie between the sleeves: the only thing holding the eyepiece spacing (prints flat on the bed)
    solid = solid.union(cq.Workplane("XY").workplane(offset=-TIE_TOP_H).rect(IPD, CROSS_W).extrude(TIE_TOP_H))
    ymid, ylen = (STRIP_Y0 + STRIP_Y1) / 2, STRIP_Y1 - STRIP_Y0
    y_r0 = TRAVEL_Y0 - LEG_D0 - SLIDE_GAP            # dovetail starts here; behind it is the drop-in gap
    y_b0 = TRAVEL_Y1 + LEG_D1 + SLIDE_GAP            # front end block
    y_b1 = min(y_b0 + 4.0, STRIP_Y1)
    for side in (-1, 1):
        band = (cq.Workplane("XY").workplane(offset=WALL_BAND_Z).center(side * fx, ymid)
                .rect(WALL_T, ylen).extrude(-WALL_BAND_Z))
        wf = side * _wall_face()
        rail = (cq.Workplane("XZ").workplane(offset=-y_b0)
                .polyline([(wf, DT_Z0), (wf + side * DT_P, DT_Z0 + DT_P), (wf + side * DT_P, DT_Z1 - DT_P), (wf, DT_Z1)]).close()
                .extrude(y_b0 - y_r0))
        blk = (cq.Workplane("XZ").workplane(offset=-y_b1)      # front stop, runs up to the top face (bed when printing)
               .polyline([(wf, DT_Z0 - STOP_P), (wf + side * STOP_P, DT_Z0), (wf + side * STOP_P, 0.0), (wf, 0.0)]).close()
               .extrude(y_b1 - y_b0))
        band = band.union(rail).union(blk)
        # behind the track the band only carries the runners: keep a thin strip at the top
        band = band.cut(cq.Workplane("XY").workplane(offset=WALL_BAND_Z - 1).center(side * fx, (STRIP_Y0 - 1 + -BEAM_W / 2) / 2)
                        .rect(WALL_T + 2, (-BEAM_W / 2) - (STRIP_Y0 - 1)).extrude(-WALL_BAND_Z + 1 - BACK_BAND_H))
        n = int((TRAVEL_Y1 - TRAVEL_Y0) / PITCH) + 3
        for i in range(n):
            yc = TRAVEL_Y0 + NUB_Y - PITCH + i * PITCH
            v = (cq.Workplane("XY").workplane(offset=NUB_Z0 - 2)
                 .polyline([(wf + side * 0.01, yc - PITCH / 2), (wf - side * PITCH / 2, yc), (wf + side * 0.01, yc + PITCH / 2)]).close()
                 .extrude(NUB_Z1 - NUB_Z0 + 4))
            band = band.cut(v)
        solid = solid.union(band)
    for c in cuts:
        solid = solid.cut(c)
    for r in ribs:
        solid = solid.union(r)
    return solid


def carriage(F=None):
    """Cradle + back rail as one sliding part: the hooked cradle and its legs (same track
    interface as before, legs stop at the tab root), runners on the band tops, and the
    back rail RAIL_OFFSET behind the stop face."""
    if F is None:
        F = PRINT_F
    fx = frame_x()
    c = slider_onepiece(0.0)
    # chop off the leg posts: nothing below the tab root
    lz = NUB_Z0 - TAB_L - LEG_ROOT
    c = c.cut(cq.Workplane("XY").workplane(offset=lz - 200).rect(500, 500).extrude(200))
    xs = (-fx, 0.0, fx)
    for x in xs:
        c = c.union(cq.Workplane("XY").workplane(offset=Z_GAP).center(x, -RAIL_OFFSET / 2)
                    .rect(RUN_W, RAIL_OFFSET + 0.02).extrude(RUN_H))
    rail = (cq.Workplane("XY").workplane(offset=Z_GAP).center(0, -RAIL_OFFSET)
            .rect(2 * fx + WALL_T, BACK_W).extrude(RAIL_BACK_H - Z_GAP))
    c = c.union(rail)
    return c.translate((0, F, 0))


def frame_print():
    """Frame upside down: its top face on the bed."""
    f = frame2().rotate((0, 0, 0), (1, 0, 0), 180)
    return f


def carriage_print():
    """Carriage lying on the back face of the cradle plate (+Y face down)."""
    return carriage(0.0).rotate((0, 0, 0), (1, 0, 0), -90)


# ---------------- BREAKAWAY POSTS (print aid, snap off after printing) ----------------
POST_ON = True
POST_W = 3.5          # post cross-section
POST_BASE = 8.0       # wider foot on the bed for adhesion
NECK_W = 1.5          # the snap point
POST_GAP = 0.2        # gap under the bar (like a support's top Z distance)


def breakaway_posts():
    """Two free-standing posts that hold up the middle of the two ~100 mm bridges
    (cradle bar and back rail) while printing. Not attached to the part: a 0.2 mm gap
    on top and a 1.5 mm neck, so they snap off. Model coordinates (bed at _bot())."""
    bot = _bot()
    posts = None
    for (yc, pad_y, top) in ((PRINT_F + (FENCE_BODY - FENCE_FOOT) / 2, FENCE_BODY + FENCE_FOOT - 0.6, Z_GAP),
                             (BACK_Y, BACK_W - 0.6, 0.0)):
        pad_x = 8.0
        z_pad1 = top - POST_GAP          # pad top
        z_pad0 = z_pad1 - 0.8            # pad bottom
        flare = (max(pad_x, pad_y) - NECK_W) / 2
        z_neck1 = z_pad0 - flare         # 45 deg flare from neck up to pad
        z_neck0 = z_neck1 - 1.2
        z_shaft1 = z_neck0 - (POST_W - NECK_W) / 2
        p = _box(-POST_BASE / 2, POST_BASE / 2, yc - POST_BASE / 2, yc + POST_BASE / 2, bot, bot + 0.8)
        p = p.union(cq.Workplane("XY").workplane(offset=bot + 0.8).center(0, yc).rect(POST_BASE, POST_BASE)
                    .workplane(offset=(POST_BASE - POST_W) / 2).rect(POST_W, POST_W).loft())
        p = p.union(_box(-POST_W / 2, POST_W / 2, yc - POST_W / 2, yc + POST_W / 2,
                         bot + 0.8 + (POST_BASE - POST_W) / 2 - 0.01, z_shaft1 + 0.01))
        p = p.union(cq.Workplane("XY").workplane(offset=z_shaft1).center(0, yc).rect(POST_W, POST_W)
                    .workplane(offset=z_neck0 - z_shaft1).rect(NECK_W, NECK_W).loft())
        p = p.union(_box(-NECK_W / 2, NECK_W / 2, yc - NECK_W / 2, yc + NECK_W / 2, z_neck0 - 0.01, z_neck1 + 0.01))
        p = p.union(cq.Workplane("XY").workplane(offset=z_neck1).center(0, yc).rect(NECK_W, NECK_W)
                    .workplane(offset=flare).rect(pad_x, pad_y).loft())
        p = p.union(_box(-pad_x / 2, pad_x / 2, yc - pad_y / 2, yc + pad_y / 2, z_pad0 - 0.01, z_pad1))
        posts = p if posts is None else posts.union(p)
    return posts


if __name__ == "__main__":
    import os
    os.makedirs("out", exist_ok=True)
    if TWO_PART:
        cq.exporters.export(frame_print(), "out/frame.stl", tolerance=0.02, angularTolerance=0.1)
        cq.exporters.export(carriage_print(), "out/carriage.stl", tolerance=0.02, angularTolerance=0.1)
    else:   # one piece, printed sleeves-down, cradle trapped on its track
        cq.exporters.export(onepiece().translate((0, 0, -_bot())), "out/phone-holder-one-piece.stl",
                            tolerance=0.02, angularTolerance=0.1)
    asm = (cq.Assembly().add(body(), name="frame", color=cq.Color(0.8, 0.8, 0.8))
           .add(slider(), name="cradle", color=cq.Color(0.2, 0.45, 0.9)))
    asm.save("out/assembly.step")
    cq.exporters.export(fittest(), "out/sizing-rings.stl")
    print("ok")
