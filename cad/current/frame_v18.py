"""v18 frame: two sleeves, ties, side bands with a serrated bolt-clamp zone (M3 x 10 + nut) each side.
Prints upside down (z = 0 plane on the bed). Uses v17_common for every shared value."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import v18_common as c          # configures base first
import cadquery as cq
base = c.base

CROSS_W = 8.0        # sleeve-to-sleeve tie (y)
TIE_W = 10.0         # sleeve-to-band tie (y)
TIE_H = 6.0          # tie height (z -6..0)
WEB_Y = (-4.0, 4.0)  # vertical web under each tie, sleeve to band, down to the channel floor
DEEP_Z0 = -c.CLAMP_D       # webs reach down to the clamp-zone depth
DEEP_Y1 = WEB_Y[1]         # deep (unserrated) band runs from the clamp zone forward past the web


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
    fx, wf = c.fx(), c.wf()
    xi = fx - c.WALL_T / 2
    band = c.box(s * xi, s * wf, c.STRIP_Y0, c.STRIP_Y1, -c.BACK_STRIP_H, 0)
    band = band.union(c.box(s * xi, s * wf, c.CLAMP_Y0, DEEP_Y1, -c.CLAMP_D, 0))
    # 45 deg serrations on the clamp zone's outer face: roots x=wf, tips wf+SER_D, peaks at integer y
    k0, k1 = int(round(c.CLAMP_Y0 + c.SER_D)), int(round(c.CLAMP_Y1 - c.SER_D))
    for k in range(k0, k1 + 1):
        tri = (cq.Workplane("XY").workplane(offset=-c.CLAMP_D)
               .polyline([(s * (wf - 0.01), k - c.SER_D), (s * (wf + c.SER_D), k), (s * (wf - 0.01), k + c.SER_D)])
               .close().extrude(c.CLAMP_D))
        band = band.union(tri)
    # bolt hole along x, through band + serrations
    hole = (cq.Workplane("YZ", origin=(s * (xi - 1.0), 0, 0)).center(c.BOLT_Y, c.BOLT_Z)
            .circle(c.HOLE_D / 2).extrude(s * (c.WALL_T + c.SER_D + 2.0)))
    # hex nut pocket from the band inner face, flats normal to z (vertices at +/-y)
    nut = (cq.Workplane("YZ", origin=(s * (xi - 1.0), 0, 0)).center(c.BOLT_Y, c.BOLT_Z)
           .polygon(6, c.NUT_AF / 0.8660254).extrude(s * (c.NUT_DEPTH + 1.0)))
    return band.cut(hole).cut(nut)


LABEL, LABEL_H, LABEL_DEPTH = "M7000D", 3.6, 0.6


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
    # engrave the microscope model on the underside of each clamp zone (faces up when printed upside down)
    for sx in (+1, -1):
        pl = cq.Plane(origin=(sx * c.fx(), (c.CLAMP_Y0 + c.CLAMP_Y1) / 2 + 2.0, -c.CLAMP_D), xDir=(0, 1, 0), normal=(0, 0, -1))
        txt = cq.Workplane(pl).text(LABEL, LABEL_H, -LABEL_DEPTH, kind="bold", halign="center", valign="center", combine=False)
        solid = solid.cut(txt)
    return solid.clean()


def frame_print():
    """Upside down, z = 0 plane on the bed (min z = 0)."""
    f = frame().rotate((0, 0, 0), (1, 0, 0), 180)
    zmin = f.val().BoundingBox().zmin
    return f.translate((0, 0, -zmin))


if __name__ == "__main__":
    f = frame()
    print("solids", f.solids().size(), "valid", f.val().isValid(), "vol cm3", round(f.val().Volume() / 1000, 2))
