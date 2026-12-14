"""
v17 shared interface: TWO parts, sturdier, snap-in buckle lock.
Agents: import this module. Do NOT change values in here; if you think one must
change, say so in your report. Units mm. Use coordinates:
  X = left/right between the eyepieces. +X is the USER'S LEFT (the 30 mm-top / ~37 mm diopter eyepiece).
  Y = +Y toward the user (downhill). The cradle stop face sits at y = F, F in [TRAVEL_Y0, TRAVEL_Y1].
  Z = up along the eyepiece axis; z = 0 is the frame's top plane.
Print orientations:
  frame    -> upside down: z = 0 plane on the bed (rotate 180 deg about X).
  carriage -> on its back: its +Y face (the back of the cradle plate, y = F + BAR_T) on the bed
              (rotate -90 deg about X so +Y points down).
Neither part may need supports: no layer island may start in midair, no overhang
past 45 deg reaching > 1.5 mm, bridges (supported both ends) <= 40 mm.
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import cadquery as cq
import scope_phone_shelf as base

# ---- sturdier sleeves (applied to the base module that owns collar()) ----
base.WALL = 2.4            # sleeve wall (was 1.8)
base.STRUT_W = 6.0         # cage struts (was 4)
base.D_L, base.D_R = 30.0, 30.0
base.D_L_BASE, base.D_R_BASE = 37.5, 30.0   # same as the printed v16, which fit well
base.DIOP_OD, base.DIOP_FROM_RIM = 37.0, 30.0
base.IPD = 64.0            # validated by the v13 print test
base.TUBE_L_L = base.TUBE_L_R = 52.5
base.RAIL_H = 3.5          # phone back / cradle foot height above z=0
base.RAIL_BACK_H = 3.5
base.TWO_PART = True
base.WALL_T = 5.0          # side band thickness (was 3); frame_x() uses it

IPD = base.IPD
RAIL_H = base.RAIL_H

# ---- travel ----
TRAVEL_Y0, TRAVEL_Y1 = 7.0, 31.0     # cradle stop face position range
PITCH = 2.0                          # lock steps
PRINT_F = 19.0                       # nominal position used for checks

# ---- side band + U-channel (frame), per side, x given unsigned (mirror with side=+1/-1) ----
def fx():                 # band centre x (unsigned)
    return base.frame_x()
WALL_T = base.WALL_T
STRIP_Y0, STRIP_Y1 = -56.0, 42.0     # band length (back rail rides on it behind the sleeves)
BACK_STRIP_H = 5.0                   # band height behind the channel region
CH_D = 24.0                          # channel depth (z from -CH_D to 0)
FLOOR_T = 2.0                        # channel floor thickness (z from -CH_D-FLOOR_T to -CH_D)
FIT = 0.25                           # clearance carriage <-> frame on every sliding face
LEG_B = 3.5                          # carriage leg body thickness (x), rides on the band's outer face
G_FLEX = 2.4                         # gap between leg body and arm (arm flexes into it)
ARM_T = 2.2                          # spring arm thickness (x)
CH_W = FIT + LEG_B + G_FLEX + ARM_T + FIT   # channel width = 7.95
RAIL_T = 3.0                         # outer rail wall thickness
def wf():  return fx() + WALL_T / 2              # band outer face (unsigned x)
def ri():  return wf() + CH_W                    # rail inner face
def ro():  return ri() + RAIL_T                  # rail outer face
# channel runs (closed at both ends by end walls END_T thick) over:
END_T = 3.0
ARM_W = 9.0                          # arm width along Y, centred on y = F + ARM_YC
ARM_YC = -2.5                        # arm centre relative to the stop face F
LEG_Y0, LEG_Y1 = -7.5, 4.0            # leg extent along Y relative to F (leg back face flush with plate back at F+BAR_T)
def ch_y0(): return TRAVEL_Y0 + LEG_Y0 - FIT     # channel inner ends
def ch_y1(): return TRAVEL_Y1 + LEG_Y1 + FIT

# ---- lock: teeth on the arm's OUTER face, notches in the rail's INNER face ----
TOOTH_YS = (-2.0, 0.0, 2.0)          # tooth centres relative to (F + ARM_YC)
TOOTH_W = 0.75                       # along Y
TOOTH_D = 1.2                        # how far a tooth sticks out past the arm face (into the notch)
TOOTH_Z1 = -2.6                      # flat top of the tooth (catches the notch ceiling: lift retention)
TOOTH_FLAT = 1.4                     # full-depth height below the top, then a 45 deg lead-in down to the arm face
NOTCH_W = TOOTH_W + 0.25          # 1.0 wide -> 1.0 mm ridges between notches             # along Y
NOTCH_D = TOOTH_D + FIT              # into the rail
NOTCH_Z1 = TOOTH_Z1 + 0.15           # notch ceiling (rail is solid above it up to z=0: the retaining lip)
NOTCH_Z0 = TOOTH_Z1 - TOOTH_FLAT - TOOTH_D - 0.4   # notch bottom
# notch centre ys (absolute): every tooth position for every step
def notch_ys():
    n = int(round((TRAVEL_Y1 - TRAVEL_Y0) / PITCH))
    return sorted({round(TRAVEL_Y0 + ARM_YC + t + k * PITCH, 4) for t in TOOTH_YS for k in range(n + 1)})

# ---- arm geometry (carriage) ----
ARM_ROOT_Z0 = -CH_D + 0.6            # leg/arm bottom (0.6 above the channel floor)
ARM_ROOT_H = 3.0                     # bridge joining arm to leg body at the bottom (the arm's root)
ARM_TOP_Z = 0.0                      # arm top; the finger pad sits above this
PAD_Z0, PAD_Z1 = 0.7, 3.0            # finger pad: above the rail top, below the phone back (RAIL_H)
PAD_REACH = 7.0                      # pad extends this far past the rail outer face
PAD_GAP = 0.6                        # pad underside to rail top... pad is above z=0, rail top is z=0
RELEASE = 2.2               # pad travel; teeth move ~0.6x this (need 0.95 to clear)        # pad travel inward to release (must be < G_FLEX)

# ---- carriage (cradle + runners + back rail) ----
Z_GAP = 0.3                          # carriage underside above the band tops
BAR_T = 4.0                          # cradle plate thickness (y), behind the stop face
FOOT_W = 3.0                         # phone edge foot, in front of the stop face (-y)
LIP_H = 19.0                         # cradle height above the foot (RAIL_H)
PHONE_T = 11.6                       # phone+case thickness at the edge held by the hook
HOOK = 3.0                           # hook reach over the screen (-y), continuous, 45 deg chamfer under
RAIL_OFFSET = 55.0                   # back rail centre behind the stop face
BACK_W = 5.0                         # back rail width (y); top at RAIL_H; stiffening rib under it
RIB_D = 5.0                          # rib depth below z=0 under the back rail (must clear the sleeves at all F)
RUN_W, RUN_H = 4.0, 3.0              # runners on the band tops (+ one in the middle)

def box(x0, x1, y0, y1, z0, z1):
    xa, xb = sorted((x0, x1)); ya, yb = sorted((y0, y1)); za, zb = sorted((z0, z1))
    return cq.Workplane("XY").box(xb - xa, yb - ya, zb - za, centered=False).translate((xa, ya, za))

print_tag = "v18"

BACK_TIE_Y0, BACK_TIE_Y1, BACK_TIE_Z0 = -56.0, -53.0, -5.0   # cross tie joining the two back strips

# ======================= v18: BOLT-ON CLAMP (replaces the buckle lock) =======================
# Channel/arm/teeth/notch values above are UNUSED in v18. Per side: the carriage has a vertical
# SKIRT outside the frame's side band. One M3 x 10 bolt per side goes (outside -> inside, -x for side +1)
# through a SLOT in the skirt and a hole in the band into a hex nut trapped in a pocket on the band's
# inner face. Matching 45 deg serrations (1 mm pitch) on the band's outer face and the skirt's inner
# face lock the position in 1 mm steps when the bolt is tight. Loosen, slide, tighten.
LEG_T = 4.0                         # skirt thickness (x)
SER_P, SER_D = 1.0, 0.5              # serration pitch (y) and depth (x), 90 deg included V
# frame ridges: roots on the band outer face x = wf(), tips at wf()+SER_D, PEAKS at y = k*SER_P (integers)
# skirt ridges: roots at x = wf()+SER_D (skirt inner face), tips at wf(), peaks at LOCAL y = 0.5 + k
#   -> fully meshed when F is an integer. Skirt outer face at wf()+SER_D+LEG_T.
BOLT_Y, BOLT_Z = -15.0, -6.0         # bolt axis (absolute, fixed on the frame), axis along x
CLAMP_Y0, CLAMP_Y1 = -25.0, -5.0     # frame band: deep clamp zone (y), serrated outer face here only
CLAMP_D = 12.0                       # band depth in the clamp zone: z from -CLAMP_D to 0
HOLE_D = 3.4                         # bolt clearance (frame hole and skirt slot width)
NUT_AF, NUT_DEPTH = 5.8, 2.7         # hex pocket across flats / depth from the band inner face; FLATS top+bottom
                                     #   (normal to z) so the pocket roof is a 3.3 mm bridge in print
SKIRT_Y0, SKIRT_Y1 = -55.0, 4.0      # skirt local y (same as runner, back face on the bed when printed)
SKIRT_Z0 = -11.0                     # skirt bottom; skirt top joins a flange over the band top at z Z_GAP..Z_GAP+RUN_H
def slot_local():                    # slot centre-line ends (local y): bolt reachable for every F in TRAVEL
    return BOLT_Y - TRAVEL_Y1, BOLT_Y - TRAVEL_Y0        # -46 .. -22
STRIP_Y1 = 36.0                      # band front end (no channel any more)

# v18.1: sleeves tightened after the v18 print test (fit was loose): bores 0.5 mm smaller in diameter
SLEEVE_TIGHTEN = 0.5
base.D_L, base.D_R = 30.0 - SLEEVE_TIGHTEN, 30.0 - SLEEVE_TIGHTEN
base.D_L_BASE, base.D_R_BASE = 37.5 - SLEEVE_TIGHTEN, 30.0 - SLEEVE_TIGHTEN
base.DIOP_OD = 37.0 - SLEEVE_TIGHTEN   # diopter clearance tightened the same amount
# keep the side bands (and the carriage that rides on them) exactly where they were on the printed v18
_FX_V18 = 54.8
def fx():
    return _FX_V18
