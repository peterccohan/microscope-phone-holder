# Microscope Phone Holder

## Workshop Instagram: [@petercohanlab](https://instagram.com/petercohanlab)

A 3D-printed mount that holds an iPhone over the eyepiece of a binocular biology microscope, so the phone's camera can photograph what's on the slide.

![Current design (v13), as printed and assembled](docs/images/v13-two-part-render.png)

## The problem

The biology lab uses Swift M7000D binocular microscopes. Recording data from them means holding a phone up to an eyepiece by hand, which is hard to line up and hard to keep steady. The camera has to sit square to the eyepiece, close to it, and within about a millimeter of its center line, or the image vignettes into a small circle or misses entirely.

## How it works (current version, v13)

- **Two sleeves** slide over both eyepieces at a fixed spacing. Crush ribs and a slit in each sleeve give a snug fit without tools.
- **A track band** on each side carries a 45° dovetail rail with a row of 1.5 mm detent teeth.
- **The carriage** holds the phone like a bedside charger stand: portrait, camera end down, in a hooked cradle, with a back rail behind it. It slides front to back on the dovetail and clicks into place to center the camera front to back. The phone slides left and right in the cradle to put the camera over an eyepiece.
- **Two parts, no hardware.** The carriage drops onto the back of the track and slides forward. Slide it all the way back to lift it off.

## Compatibility

| | |
|---|---|
| Microscope | Swift M7000D (binocular head). Eyepieces measured at 25 mm OD at the top, 30 mm max OD on the left (diopter) eyepiece, 52.5 mm long. |
| Phone | iPhone 18 Pro, no case. The cradle is sized for the full-width camera plateau. Not designed for the Pro Max. |

Other microscopes or phones need new numbers in the parameter block at the top of `cad/current/scope_phone_shelf.py`.

## Status

Designed, not yet printed or test-fitted. Still to confirm on the real microscope:

- Which sizing ring fits each eyepiece snugly
- How far below the rim the left eyepiece widens to 30 mm (set to 10 mm for now)
- The eyepiece-spacing (interpupillary) setting the head will be locked at (set to 64 mm for now)

Photos of it in use and feedback from students and teachers will be added here.

## Printing

Tested in software only so far. Intended setup: Bambu P1S, PETG, no supports.

1. Print `cad/current/sizing-rings.3mf` first (about 20 minutes). Rim notches mark the size: 1 = 0.4 mm under nominal, 2 = nominal, 3 = 0.4 mm over. Use the ring that slides on snug without forcing.
2. Print `cad/current/phone-holder-2-parts.3mf`. Both parts are already in print orientation: the frame upside down, the carriage on its back. About 31.6 cm³, roughly 40 g.
3. Leave bridge settings on. The longest bridge is 51 mm, under the carriage's back rail.

## Files

| Path | What it is |
|---|---|
| `cad/current/scope_phone_shelf.py` | Parametric CadQuery model. `pip install cadquery`, then `python scope_phone_shelf.py` writes STL and STEP files to `out/`. |
| `cad/current/phone-holder-2-parts.3mf` | Print plate: frame + carriage |
| `cad/current/phone-holder-assembly.step` | Assembled model for Onshape or Fusion |
| `cad/current/sizing-rings.3mf` | Eyepiece fit test |
| `cad/history/` | Models from earlier iterations that were kept |
| `docs/iterations.md` | Every design iteration and the decision behind it |
| `docs/images/` | Original side-view sketch, eyepiece photo, renders |
