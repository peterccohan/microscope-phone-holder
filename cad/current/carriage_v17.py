"""v17 carriage: cradle + runners + back rail + two snap-in spring arms.
Coordinates per v17_common. carriage(F): stop face at y = F.
carriage_print(): on its back (+Y face down), with breakaway bridge posts.
"""
import v17_common as c          # must be first: sets base parameters
import cadquery as cq
box = c.box

LEG_Y1_EFF = c.BAR_T   # legs/arms run to the plate back so they sit on the bed when printed
                       # (common's LEG_Y1 = 2.5 would leave them 1.5 mm in the air)
POST_X = 27.15         # breakaway posts under the back rail (print only), midspan of each bay
POST_GAP = 0.2


def _hook_z():
    tip = c.RAIL_H + c.PHONE_T + 0.8          # hook tip, lowest point of the underside
    return tip, tip + c.HOOK                  # underside rises 45 deg to the plate


def _side(s=1):
    """Leg, spring arm, teeth, pad for the +X side (mirrored for s=-1 by caller)."""
    wf, ri, ro = c.wf(), c.ri(), c.ro()
    lx0 = wf + c.FIT; lx1 = lx0 + c.LEG_B                    # leg body
    ax1 = ri - c.FIT; ax0 = ax1 - c.ARM_T                    # spring arm
    y0a = c.ARM_YC - c.ARM_W / 2; y1a = LEG_Y1_EFF            # arm y (front edge per spec, back to bed)
    z0 = c.ARM_ROOT_Z0
    leg = box(lx0, lx1, c.LEG_Y0, LEG_Y1_EFF, z0, c.RAIL_H)
    # leg top block bridging over the side runner to the foot (above the band top)
    leg = leg.union(box(c.fx() - c.RUN_W / 2, lx1, c.LEG_Y0, 0, c.Z_GAP, c.RAIL_H))
    root = box(lx1 - 0.01, ax0 + 0.01, y0a, y1a, z0, z0 + c.ARM_ROOT_H)
    arm = box(ax0, ax1, y0a, y1a, z0, c.PAD_Z1)               # arm + neck up to the pad top
    pad = box(ax0, ro + c.PAD_REACH, y0a, y1a, c.PAD_Z0, c.PAD_Z1)
    part = leg.union(root).union(arm).union(pad)
    zt = c.TOOTH_Z1; zf = zt - c.TOOTH_FLAT; zl = zf - c.TOOTH_D
    for t in c.TOOTH_YS:
        yc = c.ARM_YC + t
        prof = [(ax1 - 0.15, zt), (ax1 + c.TOOTH_D, zt), (ax1 + c.TOOTH_D, zf), (ax1, zl), (ax1 - 0.15, zl)]
        tooth = (cq.Workplane("XZ", origin=(0, yc + c.TOOTH_W / 2, 0))
                 .polyline(prof).close().extrude(c.TOOTH_W))
        part = part.union(tooth)
    return part


def _xo():      # plate / foot / hook half-span = leg body outer face
    return c.wf() + c.FIT + c.LEG_B


def _windows():
    """Lightening windows through the plate between foot top and hook (<=15 wide, posts >=4)."""
    tip, _ = _hook_z()
    z0, z1 = c.RAIL_H + 2.5, tip - 2.0
    span, n, post = 48.0, 6, 4.5
    w = (2 * span - (n - 1) * post) / n
    cut = None
    for i in range(n):
        x0 = -span + i * (w + post)
        b = box(x0, x0 + w, -0.5, c.BAR_T + 0.5, z0, z1)
        cut = b if cut is None else cut.union(b)
    return cut, w, post


def carriage0():
    xo = _xo(); tip, root = _hook_z(); ztop = c.RAIL_H + c.LIP_H
    plate = box(-xo, xo, 0, c.BAR_T, c.Z_GAP, ztop)
    win, _, _ = _windows()
    plate = plate.cut(win)
    foot = box(-xo, xo, -c.FOOT_W, 0.01, c.Z_GAP, c.RAIL_H)
    hook = (cq.Workplane("YZ", origin=(-xo, 0, 0))
            .polyline([(0.01, ztop), (-c.HOOK, ztop), (-c.HOOK, tip), (0.01, root + 0.01)]).close()
            .extrude(2 * xo))
    C = plate.union(foot).union(hook)
    # runners
    yb = -c.RAIL_OFFSET
    for x in (0.0, c.fx(), -c.fx()):
        C = C.union(box(x - c.RUN_W / 2, x + c.RUN_W / 2, yb, 0.01, c.Z_GAP, c.Z_GAP + c.RUN_H))
    # back rail + 45 deg rib under it (rib grows from the rail when printed on its back)
    xr = c.fx() + c.WALL_T / 2
    C = C.union(box(-xr, xr, yb - c.BACK_W / 2, yb + c.BACK_W / 2, c.Z_GAP, c.RAIL_H))
    xrib = c.fx() - c.WALL_T / 2 - 0.6   # 0.6 off the band: room for elephant foot
    ya, yr = yb + c.BACK_W / 2, yb - c.BACK_W / 2
    rib = (cq.Workplane("YZ", origin=(-xrib, 0, 0))
           .polyline([(ya, c.Z_GAP + 0.01), (yr, c.Z_GAP + 0.01), (yr, c.Z_GAP - c.BACK_W)]).close()
           .extrude(2 * xrib))
    C = C.union(rib)
    sp = _side()
    C = C.union(sp).union(sp.mirror("YZ"))
    return C


def carriage(F=c.PRINT_F):
    return carriage0().translate((0, F, 0))


def bridge_posts():
    """Breakaway posts (print only): grow from the foot's front face, stop POST_GAP under the back rail."""
    yb = -c.RAIL_OFFSET + c.BACK_W / 2          # rail front face (print underside)
    out = None
    for x in (POST_X, -POST_X):
        # 8 x 2.8 mm fin (stiff enough to stand 50 mm), joined to the foot by a 3 x 2.4 x 1 mm neck: snap with pliers
        y0 = -c.FOOT_W + 0.01; yn = -c.FOOT_W - 1.0; yf = yn - 2.5       # neck, then 45 deg flare to the fin
        neck = (cq.Workplane("XY").workplane(offset=0.7)
                .polyline([(x - 1.5, y0), (x + 1.5, y0), (x + 1.5, yn), (x + 4.0, yf), (x - 4.0, yf), (x - 1.5, yn)])
                .close().extrude(2.4))
        col = box(x - 4.0, x + 4.0, yb + POST_GAP, yf + 0.01, 0.5, 3.3)
        p = neck.union(col)
        out = p if out is None else out.union(p)
    return out


def _to_print(w):
    w = w.rotate((0, 0, 0), (1, 0, 0), -90)
    bb = w.val().BoundingBox()
    return w.translate((0, 0, -bb.zmin))


def carriage_print(posts=True):
    C = carriage0()
    if posts:
        C = C.union(bridge_posts())
    return _to_print(C)
