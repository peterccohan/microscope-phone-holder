# Microscope Phone Holder

## Workshop Instagram: [@petercohanlab](https://instagram.com/petercohanlab)

A 3D-printed mount that holds an iPhone over the eyepiece of a binocular biology microscope, so the phone's camera can photograph what's on the slide.

![First print in use: the phone's camera seeing through the eyepiece](docs/images/v13-in-use-camera-view.jpg)

## The problem

The biology lab uses Swift M7000D binocular microscopes. Recording data from them means holding a phone up to an eyepiece by hand, which is hard to line up and hard to keep steady. The camera has to sit square to the eyepiece, close to it, and within about a millimeter of its center line, or the image vignettes into a small circle or misses entirely.

## How it works (current version, v18)

- **Two parts plus two M3 × 10 mm bolts and two M3 hex nuts.** A frame that slides onto the eyepieces, and a carriage that holds the phone. Both print flat with no supports.
- **The frame:** two sleeves at a fixed spacing (same sizes as the v16 print that fit), joined into a closed frame by side bands and cross ties. Each side band has a serrated clamp face, a bolt hole, a hex pocket that traps the nut, and "M7000D" engraved underneath.
- **The carriage** holds the phone, in a case, in landscape: its long edge sits in a hooked cradle and its back rests on a back rail. On each side a skirt hangs down outside the frame's band, with a 24 mm slot for the bolt.
- **Bolt-on lock.** Loosen both bolts, slide the carriage front to back to center the camera, then tighten. Matching 45° serrations on the band and the skirt mesh in 1 mm steps, so the clamped position can't slip.
- The phone slides left and right in the cradle to put the camera over an eyepiece.

![v18 mounted with a cased phone in landscape](docs/images/render-v18-mounted-with-phone.png)

![v18 exploded](docs/images/render-v18-exploded.png)

![Section through the bolt: carriage skirt (orange) clamped to the frame band (blue), nut pocket on the inside](docs/images/render-v18-lock-section.png)

## Compatibility

| | |
|---|---|
| Microscope | Swift M7000D (binocular head). Both eyepieces are about 30 mm OD at the top; this was confirmed by the v13 print test. The left eyepiece's knurled diopter ring is estimated at about 37 mm, starting about 30 mm below the rim. |
| Phone | iPhone Pro (17 Pro / 18 Pro size: 150 × 71.9 × 8.75 mm) in a case, used in landscape. Not designed for the Pro Max. |

Other microscopes or phones need new numbers in the parameter block at the top of `cad/current/scope_phone_shelf.py`.

## Status

- **v13 (first print):** tested on the microscope, and the phone's camera got an image through the eyepiece. The sleeves were too tight on both eyepieces, and parts had to be broken off and adjusted to make it work.
- **v14:** resized from those results (two parts).
- **v15:** the same sizes as one print-in-place part.
- **v16:** the old detent replaced with a squeeze-to-release buckle lock. Print-in-place didn't work well in practice.
- **v17:** back to two parts, rebuilt sturdier with a snap-in buckle lock; never printed.
- **v18:** v16's fit, sturdier, with an M3 bolt-on serrated clamp instead of the buckle. Printed and works well; the sleeves were a little loose.
- **v18.2:** sleeve bores 0.5 mm smaller in diameter (right 29.8 mm with ribs at 29.0; left 29.8 at the top and 37.3 at the bottom). A 1.25 mm version (v18.1) was drafted and dropped as too much.

Still to confirm:

- the ring size that fits each eyepiece snugly
- the left diopter ring's size and position
- the eyepiece-spacing (interpupillary) setting, set to 64 mm for now

## Printing

Intended setup: Bambu P1S, PETG, no supports.

1. Print `cad/current/phone-holder-v18.2-sleeves-0.5-tighter.3mf`. Both parts are on one plate, already oriented: the frame upside down, the carriage lying on its back. About 75 g total (frame 43 g, carriage 29 g, breakaway fins 3 g).
2. Supports off. Two breakaway fins under the carriage's back rail halve its 47 mm bridge. Snap them off with pliers and sand the nubs on the cradle foot flush.
3. Bridge settings: import `cad/current/bambu-process-bridges-petg.json` in Bambu Studio (File > Import > Import Configs), or set bridge speed 25 mm/s, bridge flow 0.9, thick bridges on.
4. Hardware: 2 × M3 × 10 mm socket-head bolts and 2 × M3 hex nuts. A 2.5 mm hex key tightens them.
5. Assembly: press a nut into the hex pocket on the inside of each side band. Set the carriage on the frame with the skirts outside the bands, push the bolts through the slots into the nuts, and tighten.

`cad/current/sizing-rings.3mf` is still there if a different microscope needs its eyepiece sizes checked.

## Files

| Path | What it is |
|---|---|
| `cad/current/v18_common.py`, `frame_v18.py`, `carriage_v18.py` | Parametric CadQuery model (shared dimensions, frame, carriage); sleeve geometry comes from `scope_phone_shelf.py`. `pip install cadquery trimesh`, then `python export_v18.py` writes the print plate, STEP and STLs to `out/`. |
| `cad/current/phone-holder-v18.2-sleeves-0.5-tighter.3mf` | Print file: frame + carriage on one plate |
| `cad/current/phone-holder-v18-assembly.step` | Assembled model for Onshape or Fusion |
| `cad/current/sizing-rings.3mf` | Eyepiece fit test |
| `cad/history/` | Models from earlier iterations that were kept |
| `docs/iterations.md` | Every design iteration and the decision behind it |
| `docs/images/` | Original side-view sketch, eyepiece photo, in-use photos, renders |
