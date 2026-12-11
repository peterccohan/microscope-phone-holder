# Microscope Phone Holder

## Workshop Instagram: [@petercohanlab](https://instagram.com/petercohanlab)

A 3D-printed mount that holds an iPhone over the eyepiece of a binocular biology microscope, so the phone's camera can photograph what's on the slide.

![First print in use: the phone's camera seeing through the eyepiece](docs/images/v13-in-use-camera-view.jpg)

## The problem

The biology lab uses Swift M7000D binocular microscopes. Recording data from them means holding a phone up to an eyepiece by hand, which is hard to line up and hard to keep steady. The camera has to sit square to the eyepiece, close to it, and within about a millimeter of its center line, or the image vignettes into a small circle or misses entirely.

## How it works (current version, v14)

- **Two sleeves** slide over both eyepieces at a fixed spacing. Crush ribs and a slit in each sleeve give a snug fit without tools. The left sleeve opens up at the bottom to clear the diopter ring.
- **A track band** on each side carries a 45° dovetail rail with a row of 1.5 mm detent teeth.
- **The carriage** holds the phone, in a case, in landscape: the phone's long edge sits in a hooked cradle and its back rests on a rail. The carriage slides front to back on the dovetail and clicks into place to center the camera front to back. The phone slides left and right in the cradle to put the camera over an eyepiece.
- **Two parts, no hardware.** The carriage drops onto the back of the track and slides forward. Slide it all the way back to lift it off.

![v14 print plate and assembly](docs/images/v14-render.png)

## Compatibility

| | |
|---|---|
| Microscope | Swift M7000D (binocular head). Both eyepieces are about 30 mm OD at the top; this was confirmed by the v13 print test. The left eyepiece's knurled diopter ring is estimated at about 37 mm, starting about 30 mm below the rim. |
| Phone | iPhone Pro (17 Pro / 18 Pro size: 150 × 71.9 × 8.75 mm) in a case, used in landscape. Not designed for the Pro Max. |

Other microscopes or phones need new numbers in the parameter block at the top of `cad/current/scope_phone_shelf.py`.

## Status

- **v13 (first print):** tested on the microscope, and the phone's camera got an image through the eyepiece. The sleeves were too tight on both eyepieces, and parts had to be broken off and adjusted to make it work.
- **v14:** resized from those results, not yet printed.

Still to confirm:

- the ring size that fits each eyepiece snugly
- the left diopter ring's size and position
- the eyepiece-spacing (interpupillary) setting, set to 64 mm for now

## Printing

Intended setup: Bambu P1S, PETG, no supports.

1. Print `cad/current/sizing-rings.3mf` first (about 20 minutes). It holds three 30 mm rings and three 37.5 mm rings. Rim notches mark the size: 1 = 0.4 mm under nominal, 2 = nominal, 3 = 0.4 mm over. Use the ring that slides on snug without forcing.
2. Print `cad/current/phone-holder-2-parts.3mf`. Both parts are already in print orientation: the frame upside down, the carriage on its back. About 37 cm³, roughly 48 g.
3. Leave bridge settings on. The longest bridge is about 54 mm, under the carriage's back rail.

## Files

| Path | What it is |
|---|---|
| `cad/current/scope_phone_shelf.py` | Parametric CadQuery model. `pip install cadquery`, then `python scope_phone_shelf.py` writes STL and STEP files to `out/`. |
| `cad/current/phone-holder-2-parts.3mf` | Print plate: frame + carriage |
| `cad/current/phone-holder-assembly.step` | Assembled model for Onshape or Fusion |
| `cad/current/sizing-rings.3mf` | Eyepiece fit test |
| `cad/history/` | Models from earlier iterations that were kept |
| `docs/iterations.md` | Every design iteration and the decision behind it |
| `docs/images/` | Original side-view sketch, eyepiece photo, in-use photos, renders |
