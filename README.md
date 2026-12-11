# Microscope Phone Holder

## Workshop Instagram: [@petercohanlab](https://instagram.com/petercohanlab)

A 3D-printed mount that holds an iPhone over the eyepiece of a binocular biology microscope, so the phone's camera can photograph what's on the slide.

![First print in use: the phone's camera seeing through the eyepiece](docs/images/v13-in-use-camera-view.jpg)

## The problem

The biology lab uses Swift M7000D binocular microscopes. Recording data from them means holding a phone up to an eyepiece by hand, which is hard to line up and hard to keep steady. The camera has to sit square to the eyepiece, close to it, and within about a millimeter of its center line, or the image vignettes into a small circle or misses entirely.

## How it works (current version, v16)

- **Two sleeves** slide over both eyepieces at a fixed spacing. Crush ribs and a slit in each sleeve give a snug fit without tools. The left sleeve opens up at the bottom to clear the diopter ring.
- **A track band** on each side carries a 45° dovetail rail the cradle slides on.
- **A buckle-style lock** holds the cradle's position. Each side of the frame has an outer rail with square notches every 2 mm. A spring arm on each side of the cradle carries teeth that sit in those notches, plus a thumb button that sticks out through a window in the rail. Squeeze both buttons to slide the cradle, and let go to lock it.
- **The cradle** holds the phone, in a case, in landscape: the phone's long edge sits in the hooked cradle and its back rests on a fixed back rail. The cradle slides front to back to center the camera and locks in 2 mm steps. The phone slides left and right in the cradle to put the camera over an eyepiece.
- **One part, printed in place, no hardware.** The cradle prints already trapped on its track. Push it firmly once from each end after printing to break it free. The side walls run down to the bed so the cradle and back rail have something to print on.

![v16 mounted on the microscope with a cased phone in landscape](docs/images/v16-render-mounted-with-phone.png)

![v16 without the phone](docs/images/v16-render-mounted-no-phone.png)

![v16, one piece as printed](docs/images/v16-render.png)

![Cross-section through the buckle lock](docs/images/v16-lock-section.png)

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
- **v16:** the old detent replaced with a squeeze-to-release buckle lock; not yet printed.

Still to confirm:

- the ring size that fits each eyepiece snugly
- the left diopter ring's size and position
- the eyepiece-spacing (interpupillary) setting, set to 64 mm for now

## Printing

Intended setup: Bambu P1S, PETG, no supports.

1. Print `cad/current/sizing-rings.3mf` first (about 20 minutes). It holds three 30 mm rings and three 37.5 mm rings. Rim notches mark the size: 1 = 0.4 mm under nominal, 2 = nominal, 3 = 0.4 mm over. Use the ring that slides on snug without forcing.
2. Print `cad/current/phone-holder-one-piece.3mf`, sleeves down on the bed as oriented. About 50 cm³, roughly 63 g, plus about 2 g of breakaway posts. Then break the cradle free and squeeze-and-slide it a few times.
3. Supports off. Two breakaway posts in the file hold up the middle of the two longest bridges, under the cradle bar and the back rail, which cuts each span to about 50 mm. Snap them off at their thin neck after printing (about 2 g).
4. Bridge settings: import `cad/current/bambu-process-bridges-petg.json` in Bambu Studio (File > Import > Import Configs), or set bridge speed 25 mm/s, bridge flow 0.9, thick bridges on, and keep the part fan at 100% for overhangs.

![Print plate with the two breakaway posts in orange](docs/images/v16-print-with-posts.png)

## Files

| Path | What it is |
|---|---|
| `cad/current/scope_phone_shelf.py` | Parametric CadQuery model. `pip install cadquery`, then `python scope_phone_shelf.py` writes STL and STEP files to `out/`. |
| `cad/current/phone-holder-one-piece.3mf` | Print file: one piece, print in place |
| `cad/current/phone-holder-assembly.step` | Assembled model for Onshape or Fusion |
| `cad/current/sizing-rings.3mf` | Eyepiece fit test |
| `cad/history/` | Models from earlier iterations that were kept |
| `docs/iterations.md` | Every design iteration and the decision behind it |
| `docs/images/` | Original side-view sketch, eyepiece photo, in-use photos, renders |
