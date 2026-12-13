# Microscope Phone Holder

## Workshop Instagram: [@petercohanlab](https://instagram.com/petercohanlab)

A 3D-printed mount that holds an iPhone over the eyepiece of a binocular biology microscope, so the phone's camera can photograph what's on the slide.

![First print in use: the phone's camera seeing through the eyepiece](docs/images/v13-in-use-camera-view.jpg)

## The problem

The biology lab uses Swift M7000D binocular microscopes. Recording data from them means holding a phone up to an eyepiece by hand, which is hard to line up and hard to keep steady. The camera has to sit square to the eyepiece, close to it, and within about a millimeter of its center line, or the image vignettes into a small circle or misses entirely.

## How it works (current version, v17)

- **Two parts, no hardware.** A frame that clips onto the eyepieces, and a carriage that holds the phone. Both print flat with no supports.
- **The frame:** two sleeves slide over both eyepieces at a fixed spacing; crush ribs and a slit give a snug fit without tools, and the left sleeve opens up at the bottom to clear the diopter ring. Each side has a deep U-channel with notches every 2 mm in its outer wall, and the two side bands are joined behind the sleeves into a closed frame.
- **The carriage** holds the phone, in a case, in landscape: its long edge sits in a hooked cradle and its back rests on a back rail. A leg on each side drops into the frame's channel.
- **Buckle lock.** Each leg carries a spring arm with three teeth. Push the carriage straight down and the teeth cam inward on 45° ramps, then snap into the notches. Flat tops on the teeth catch under the notch ceilings, so the phone can't lift or slide. Squeeze the two finger pads at the top of the arms to slide the carriage front to back (2 mm steps) or lift it off.
- The phone slides left and right in the cradle to put the camera over an eyepiece.

![v17 mounted with a cased phone in landscape](docs/images/render-v17-mounted-with-phone.png)

![v17 exploded: carriage above the frame](docs/images/render-v17-exploded.png)

![Cross-section through the buckle lock: spring arm, tooth in its notch](docs/images/render-v17-lock-section.png)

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
- **v17:** back to two parts, rebuilt sturdier with a snap-in buckle lock; not yet printed.

Still to confirm:

- the ring size that fits each eyepiece snugly
- the left diopter ring's size and position
- the eyepiece-spacing (interpupillary) setting, set to 64 mm for now

## Printing

Intended setup: Bambu P1S, PETG, no supports.

1. Print `cad/current/sizing-rings.3mf` first (about 20 minutes). It holds three 30 mm rings and three 37.5 mm rings. Rim notches mark the size: 1 = 0.4 mm under nominal, 2 = nominal, 3 = 0.4 mm over. Use the ring that slides on snug without forcing.
2. Print `cad/current/phone-holder-v17-two-part.3mf`. Both parts are on one plate, already oriented: the frame upside down, the carriage lying on its back. About 93 g total (frame 64 g, carriage 26 g, breakaway posts 3 g).
3. Supports off. Two breakaway fins under the carriage's back rail halve its 47 mm bridge. Snap them off at the thin neck with pliers, then sand the nubs on the cradle foot flush.
4. Bridge settings: import `cad/current/bambu-process-bridges-petg.json` in Bambu Studio (File > Import > Import Configs), or set bridge speed 25 mm/s, bridge flow 0.9, thick bridges on.
5. Check the slicer preview: the ridges between the notches are 1 mm wide, so they should show as two lines each.
6. Assembly: put the frame on the eyepieces, then push the carriage straight down into the channels until both sides click.

## Files

| Path | What it is |
|---|---|
| `cad/current/v17_common.py`, `frame_v17.py`, `carriage_v17.py` | Parametric CadQuery model (shared dimensions, frame, carriage); sleeve geometry comes from `scope_phone_shelf.py`. `pip install cadquery trimesh`, then `python export_v17.py` writes the print plate, STEP and STLs to `out/`. |
| `cad/current/phone-holder-v17-two-part.3mf` | Print file: frame + carriage on one plate |
| `cad/current/phone-holder-v17-assembly.step` | Assembled model for Onshape or Fusion |
| `cad/current/sizing-rings.3mf` | Eyepiece fit test |
| `cad/history/` | Models from earlier iterations that were kept |
| `docs/iterations.md` | Every design iteration and the decision behind it |
| `docs/images/` | Original side-view sketch, eyepiece photo, in-use photos, renders |
