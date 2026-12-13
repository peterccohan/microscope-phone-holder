"""v17 frame: two sleeves, ties, and a closed U-channel track on each side.
Prints upside down (z = 0 plane on the bed). Uses v17_common for every shared value."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import v17_common as c          # configures base first
import cadquery as cq
base = c.base

CROSS_W = 8.0        # sleeve-to-sleeve tie (y)
TIE_W = 10.0         # sleeve-to-band tie (y)
TIE_H = 6.0          # tie height (z -6..0)
WEB_Y = (-4.0, 4.0)  # vertical web under each tie, sleeve to band, down to the channel floor
DEEP_Z0 = -(c.CH_D + c.FLOOR_T)
RAIL_RIB = True
RIB_T, RIB_D = 2.0, 2.0   # rib thickness (y) and depth (x) on the rail outer face


def _sleeves():
    specs = ((+1, base.D_L, base.D_L_BASE, base.RIM_DZ_L, base.TUBE_L_L, base.DIOP_OD, base.DIOP_FROM_RIM),
             (-1, base.D_R, base.D_R_BASE, base.RIM_DZ_R, base.TUBE_L_R, 0.0, 0.0))
    solid, cuts, ribs = None, [], []
    for side, D, Db, dz, tl, rod, rfr in specs:
        x = side * c.IPD / 2
        sl, cut, r, od, b = base.collar(D, Db, dz, tl, rod, rfr)
        od_top = D + base.CLEAR + 2 * base.WALL
        sl = sl.union(cq.Workplane("XY").workplane(offset=-base.DECK_T).circle(od_top / 2).extrude(base.DECK_T))
        sl = sl.translate((x, 0, 0))
        x_in = side * (c.IPD / 2 + od_top / 2 - 1.0)        # 1 mm into the sleeve top
        band_in = side * (c.fx() - c.WALL_T / 2 + 0.5)      # 0.5 mm into the band
        tie = c.box(x_in, side * c.fx(), -TIE_W / 2, TIE_W / 2, -TIE_H, 0)
        web = c.box(x_in, band_in, WEB_Y[0], WEB_Y[1], DEEP_Z0, -TIE_H + 0.01)
        part = sl.union(tie).union(web)
        solid = part if solid is None else solid.union(part)
        cuts.append(cut.translate((x, 0, 0)))
        ribs.append(r.translate((x, 0, 0)))
    solid = solid.union(c.box(-c.IPD / 2, c.IPD / 2, -CROSS_W / 2, CROSS_W / 2, -TIE_H, 0))
    return solid, cuts, ribs


def _side(side):
    s = side
    fx, wf, ri, ro = c.fx(), c.wf(), c.ri(), c.ro()
    y0, y1 = c.ch_y0(), c.ch_y1()
    ye0, ye1 = y0 - c.END_T, y1 + c.END_T
    # band: thin strip full length, deep over the channel region
    band = c.box(s * (fx - c.WALL_T / 2), s * wf, c.STRIP_Y0, c.STRIP_Y1, -c.BACK_STRIP_H, 0)
    band = band.union(c.box(s * (fx - c.WALL_T / 2), s * wf, ye0, ye1, DEEP_Z0, 0))
    # U-channel: floor, outer rail, end walls (all overlap the band by 0.01 to fuse)
    floor = c.box(s * (wf - 0.01), s * ro, y0, y1, DEEP_Z0, -c.CH_D)
    rail = c.box(s * ri, s * ro, y0, y1, DEEP_Z0, 0)
    ends = (c.box(s * (wf - 0.01), s * ro, ye0, y0 + 0.01, DEEP_Z0, 0)
            .union(c.box(s * (wf - 0.01), s * ro, y1 - 0.01, ye1, DEEP_Z0, 0)))
    side_part = band.union(floor).union(rail).union(ends)
    if RAIL_RIB:   # vertical stiffening rib on the rail's outer face at mid channel span
        ym = (y0 + y1) / 2
        side_part = side_part.union(c.box(s * (ro - 0.01), s * (ro + RIB_D), ym - RIB_T / 2, ym + RIB_T / 2, DEEP_Z0, 0))
    # notches in the rail's inner face (the rail stays solid above NOTCH_Z1: retaining lip)
    for yc in c.notch_ys():
        side_part = side_part.cut(c.box(s * (ri - 0.01), s * (ri + c.NOTCH_D), yc - c.NOTCH_W / 2, yc + c.NOTCH_W / 2,
                                        c.NOTCH_Z0, c.NOTCH_Z1))
    return side_part


def frame():
    solid, cuts, ribs = _sleeves()
    for side in (+1, -1):
        solid = solid.union(_side(side))
    # back cross tie: closes the two 50 mm strips into a frame (was the flimsy part)
    solid = solid.union(c.box(-(c.fx() - c.WALL_T / 2 + 0.01), c.fx() - c.WALL_T / 2 + 0.01,
                              c.BACK_TIE_Y0, c.BACK_TIE_Y1, c.BACK_TIE_Z0, 0))
    for cu in cuts:
        solid = solid.cut(cu)
    for r in ribs:
        solid = solid.union(r)
    # the cage/bore cuts must not have reached the track: re-cut only the notches is unnecessary (cuts are sleeve-local)
    return solid.clean()


def frame_print():
    """Upside down, z = 0 plane on the bed (min z = 0)."""
    f = frame().rotate((0, 0, 0), (1, 0, 0), 180)
    zmin = f.val().BoundingBox().zmin
    return f.translate((0, 0, -zmin))


if __name__ == "__main__":
    f = frame()
    print("solids", f.solids().size(), "valid", f.val().isValid(), "vol cm3", round(f.val().Volume() / 1000, 2))
