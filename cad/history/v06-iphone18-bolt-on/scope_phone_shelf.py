"""
Swift M7000D binocular phone shelf (iPhone Pro / regular, not Max)
Parametric CadQuery model. All units mm.

Coordinates (as mounted):
  X = left/right along the line between the eyepieces
  Y = +Y toward YOU (the low side of the tilted shelf; phone rests against the fence here)
  Z = up along the eyepiece axis; Z=0 is the deck top surface

Parts:
  body   - deck + two eyepiece collars (print deck-top face DOWN on the bed, no supports)
  cradle - hooked stop on your side; phone (portrait, camera end down) sits in it (print on its back)
  rail   - fixed back support bar (print flat)
  fittest- two short collars at the set spacing, ~15 min print, to check diameters + spacing
Hardware: 2x M3x25 (cradle) + 2x M3x10 (rail) socket head screw + 4x M3 hex nut + 4x M3 washer
"""
import cadquery as cq

# ---------------- MEASURE THESE ----------------
D_L = 33.0          # left eyepiece (copper, diopter) outer diameter at the top
D_R = 33.0          # right eyepiece outer diameter at the top
IPD = 64.0          # eyepiece center-to-center, set the head and read the scale
RIM_DZ_L = 0.0      # +ve if the left eyepiece rim sits higher than the right
RIM_DZ_R = 0.0
TUBE_L_L = 35.0     # left eyepiece: black head surface to rim
TUBE_L_R = 35.0     # right eyepiece: black head surface to rim
D_L_BASE = 33.0     # left tube diameter down at the head (below the diopter ring)
D_R_BASE = 33.0
DIOP_OD = 35.0      # left diopter ring outer diameter (sleeve clears it so it can't jam)
DIOP_FROM_RIM = 14.0  # rim down to the top of the diopter ring

# ---------------- FIT / OPTICS ----------------
CLEAR = 0.30        # diametral clearance on the collar bore
RIB_INTERF = 0.25   # crush rib radial interference
GRIP_H = 10.0       # top grip band on the right sleeve
BOTTOM_GRIP_H = 8.0 # grip band at the base of each sleeve
BOTTOM_GAP = 1.0    # sleeve stops this far above the black head
BEAM_T, BEAM_W = 6.0, 14.0   # outer beams (X thickness, Y width)
WALL = 2.6
LENS_ABOVE_RIM = 10.0   # camera lens front to eyepiece rim; ~eye point. Main tuning knob.
# iPhone 18 Pro: full-width camera plateau at the top edge; that end sits on the cradle foot
PLATEAU = 2.8       # plateau height above the flat back (18 Pro Max dummies: 11.54 - 8.75)
BUMP_H = 2.3        # lens rings beyond the plateau (dummies: 13.77 - 11.54)
RAIL_H = 5.2        # cradle foot height; plateau rests here, lenses float above the sleeves
RAIL_BACK_H = RAIL_H + PLATEAU   # back rail is taller so the phone sits square to the eyepiece

# ---------------- FRAME ----------------
DECK_T = 4.0                      # frame thickness
STRIP_W = 12.0                    # side strips (carry the cradle + rail screws)
STRIP_Y0, STRIP_Y1 = -58.0, 41.0  # strip length: back rail end, your end
BRIDGE_W = 8.0                    # bar tying the two sleeves together
SLOT_W = 3.4
FENCE_SLOT = (10.0, 35.0)         # cradle screw travel (y)
RAIL_SLOT = (-52.2, -51.8)        # fixed rail position

# ---------------- BARS ----------------
BAR_L = None  # set from frame_x()
FENCE_LIP_H = 16.0     # cradle height above the foot
PHONE_T = 11.6         # thickness at the plateau end (18 Pro ~11.5, no case)
HOOK = 3.0             # hook reach over the screen edge
HOOK_T = 2.5
END_STOP = 4.0       # end walls on the cradle
FENCE_FOOT = 3.0       # foot the phone edge rests on, toward the phone (-Y)
FENCE_BODY = 6.0       # body behind the stop face (+Y)
RAIL_W = 5.0
NUT_AF, NUT_T = 5.6, 2.6   # M3 nut trap (across flats, depth)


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
    stop = cq.Workplane("XY").workplane(offset=rim_z).circle((D_top - 4) / 2).extrude(1 - rim_z)
    gtop = cq.Workplane("XY").workplane(offset=grip_bot).circle(b_top / 2).extrude(rim_z - grip_bot)
    glow = cq.Workplane("XY").workplane(offset=bot - 1).circle(b_low / 2).extrude(grip_bot - bot + 1)
    slit = (cq.Workplane("XY").workplane(offset=bot - 1).center(0, -od / 2)
            .rect(2.0, WALL * 3 + (b_low - b_top)).extrude(rim_z - bot + 1))
    cut = stop.union(gtop).union(glow).union(slit)
    ribs = None
    def rib_set(z0, h, bore, target):
        nonlocal ribs
        rh = (bore - target) / 2 + RIB_INTERF
        for a in (90, 210, 330):
            r = (cq.Workplane("XY").workplane(offset=z0).transformed(rotate=(0, 0, a))
                 .center(bore / 2 - rh / 2 + 0.2, 0).rect(rh + 0.4, 1.6).extrude(h))
            ribs = r if ribs is None else ribs.union(r)
    rib_set(grip_bot, rim_z - grip_bot, b_top, D_top)          # grip near the top
    rib_set(bot, BOTTOM_GRIP_H, b_low, D_base)                 # grip at the base
    return sleeve, cut, ribs, od, bot


def sleeve_od(D, Db, relief=0.0):
    return max(D, Db, relief) + CLEAR + 2 * WALL


def frame_x():
    """X of the two side strips / beams / screw slots, just outside the wider sleeve."""
    od = max(sleeve_od(D_L, D_L_BASE, DIOP_OD), sleeve_od(D_R, D_R_BASE))
    return IPD / 2 + od / 2 + BEAM_T / 2 - 1.0


def body():
    """Two sleeves, a beam on each outer side, two side strips that carry the cradle and
    rail, and one small bridge tying the sleeves together. Nothing else."""
    fx = frame_x()
    specs = ((-1, D_L, D_L_BASE, RIM_DZ_L, TUBE_L_L, DIOP_OD, DIOP_FROM_RIM),
             (+1, D_R, D_R_BASE, RIM_DZ_R, TUBE_L_R, 0.0, 0.0))
    solid, cuts, ribs = None, [], []
    for side, D, Db, dz, tl, rod, rfr in specs:
        x = side * IPD / 2
        sl, c, r, od, bot = collar(D, Db, dz, tl, rod, rfr)
        sl = sl.union(cq.Workplane("XY").workplane(offset=-DECK_T).circle(od / 2).extrude(DECK_T))  # sleeve top up to frame level
        sl = sl.translate((x, 0, 0))
        x_in = x + side * (od / 2 - 1.0)
        x_out = side * (fx + STRIP_W / 2)
        beam = (cq.Workplane("XY").workplane(offset=bot + 1)
                .center((x_in + x_out) / 2, 0).rect(abs(x_out - x_in), BEAM_W).extrude(-bot - 1))
        strip = (cq.Workplane("XY").workplane(offset=-DECK_T)
                 .center(side * fx, (STRIP_Y0 + STRIP_Y1) / 2).rect(STRIP_W, STRIP_Y1 - STRIP_Y0).extrude(DECK_T)
                 .edges("|Z").fillet(3))
        part = sl.union(beam).union(strip)
        solid = part if solid is None else solid.union(part)
        cuts.append(c.translate((x, 0, 0)))
        ribs.append(r.translate((x, 0, 0)))
    bridge = cq.Workplane("XY").workplane(offset=-DECK_T).rect(IPD, BRIDGE_W).extrude(DECK_T)
    solid = solid.union(bridge)
    for c in cuts:
        solid = solid.cut(c)
    for r in ribs:
        solid = solid.union(r)
    for sx in (-fx, fx):
        for (y0, y1) in (FENCE_SLOT, RAIL_SLOT):
            slot = (cq.Workplane("XY").workplane(offset=-DECK_T - 1)
                    .center(sx, (y0 + y1) / 2).slot2D(y1 - y0 + SLOT_W, SLOT_W, angle=90)
                    .extrude(DECK_T + 2))
            solid = solid.cut(slot)
    return solid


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
    """Top 10 mm of each sleeve at the set spacing, joined by a bar."""
    parts = None
    for x, D, Db, rod in ((-IPD / 2, D_L, D_L_BASE, DIOP_OD), (IPD / 2, D_R, D_R_BASE, 0.0)):
        b = D + CLEAR
        od = max(D, Db, rod) + CLEAR + 2 * WALL
        ring = cq.Workplane("XY").center(x, 0).circle(od / 2).circle(b / 2).extrude(10)
        ring = ring.cut(cq.Workplane("XY").workplane(offset=-1).center(x, -od / 2).rect(2.0, od).extrude(12))
        for a in (90, 210, 330):
            rh = RIB_INTERF + 0.15
            ring = ring.union(cq.Workplane("XY").center(x, 0).transformed(rotate=(0, 0, a))
                              .center(b / 2 - rh / 2 + 0.2, 0).rect(rh + 0.4, 1.6).extrude(10))
        parts = ring if parts is None else parts.union(ring)
    odr = max(D_R, D_R_BASE) + CLEAR + 2 * WALL
    bar = cq.Workplane("XY").center(0, odr / 2 - 1.5).rect(IPD, 4).extrude(3)
    return parts.union(bar)


if __name__ == "__main__":
    import os
    os.makedirs("out", exist_ok=True)
    b = body()
    f, f_ys = fence()
    r = rail()
    t = fittest()
    # print orientations
    cq.exporters.export(b.rotate((0, 0, 0), (1, 0, 0), 180), "out/Body (print deck down).stl")
    cq.exporters.export(f.rotate((0, 0, 0), (1, 0, 0), -90), "out/Cradle (print on its back).stl")
    cq.exporters.export(r, "out/Rail.stl")
    cq.exporters.export(t, "out/Fit test rings.stl")
    # assembly as mounted, fence at y=22 (stop face), rail at y=-40
    asm = (cq.Assembly()
           .add(b, name="body", color=cq.Color(0.85, 0.85, 0.85))
           .add(f.translate((0, 15, 0)), name="cradle", color=cq.Color(0.2, 0.45, 0.9))
           .add(r.translate((0, -52, 0)), name="rail", color=cq.Color(0.2, 0.45, 0.9)))
    asm.save("out/Scope phone shelf assembly.step")
    cq.exporters.export(b, "out/Body.step")
    print("ok")
