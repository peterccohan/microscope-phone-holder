# Design iterations

16 iterations so far. Each one starts from a decision about what to change.

Volumes are the total printed plastic for that version (PETG is about 1.27 g/cm³). A dash means the number wasn't recorded. Iterations 1 to 7 used a guessed 33 mm eyepiece diameter; iteration 8 replaced it with measured values. CAD for iterations 6, 8, 12, 13, 14, 15 and 16 is in `cad/`; the other versions were overwritten as the design changed.

## Starting point

Reference photos of the Swift M7000D binocular head, with a pen for scale:

![Swift M7000D eyepieces](images/m7000d-eyepieces-front.jpg)

## 1. Two-eyepiece yoke with a phone shelf

**Decision:** loop over both eyepieces at a fixed spacing instead of clamping one, because two loops are more secure. Make the phone mount a shelf the phone can slide left and right on.

**Result:** two rings joined by a flat deck. The phone lay in landscape against an adjustable fence, with an adjustable back rail, both held by M3 screws in slots.

## 2. Full-length sleeves and beams

**Decision:** cover each whole eyepiece and extend beams out to hold the shelf, as in this side-view sketch:

![Original side-view sketch](images/sketch-side-view.jpg)

**Result:** sleeves running the full eyepiece length, with a beam on the outer side of each sleeve up to the shelf. On the left (diopter) eyepiece, a relief keeps the sleeve from jamming the diopter ring.

## 3. Bedside-stand phone position

**Decision:** hold the phone the way a bedside charger stand does, upright rather than flat.

**Result:** the phone stands in portrait in a hooked cradle, camera end down, with a fixed back rail. The phone's angle is set by the eyepiece axis, so on the inclined head it already leans like a stand.

## 4. Remove the deck plate (about 68 cm³, down from about 128)

**Decision:** too much material; the model no longer matched the approved drawing.

**Result:** the large deck plate was removed. All that's left is the sleeves, the beams, two thin side strips, the cradle, and the rail.

## 5. Stop the phone sliding out

**Decision:** the phone looked like it would slide off.

**Result:** checked the design at the real head tilt, where gravity pushes the phone into the cradle. Added end stops to the cradle so the phone can't slide out sideways.

## 6. One print plate, sized for the iPhone 18 Pro (about 71 cm³)

**Decision:** export all parts as .3mf on one plate, and make sure it fits the iPhone 18 Pro.

**Result:** the 18 Pro's full-width camera plateau didn't fit under the old hook. The cradle got taller, and the back rail got taller so the phone stays square to the eyepiece. CAD: `cad/history/v06-iphone18-bolt-on/`.

## 7. Print in place (about 123 cm³)

**Decision:** one print, no assembly. Of three options (snap-fit, fixed one-piece, one piece with a captive slider), chose the captive slider to keep the camera adjustment.

**Result:** the cradle prints already trapped on 45° dovetail rails, with a flex tab that clicks into 1.5 mm detents. Full-height walls hold everything up during printing.

## 8. Real measurements (about 157 cm³)

**Decision:** measured the eyepieces: 25 mm OD at the top, 30 mm max on the left, 52.5 mm long.

**Result:** the sleeves were rebuilt to those sizes and became taller. A six-ring sizing test (25 mm and 30 mm, each at −0.4, 0 and +0.4 mm) was added to confirm the fit before printing the full part. CAD: `cad/history/v08-measured-one-piece/`.

## 9. Bare bones (about 87 cm³)

**Decision:** cut filament as much as possible.

**Result:** thinner walls; the walls below the track became open pointed arches; windows were cut in the sleeves; the frame got shorter front to back.

## 10. Remove the arch roofs (about 80 cm³)

**Decision:** the pointed tops over the windows are unnecessary.

**Result:** square windows; the band above each window now prints as a bridge.

## 11. Remove the center spokes (about 74 cm³)

**Decision:** the center wall and the tie between the sleeves aren't needed.

**Result:** both removed; the cradle bar and back rail now bridge during printing.

## 12. Target about 50 g; larger sleeve on the left (about 36 cm³, about 46 g)

**Decision:** give up some stiffness to get near 50 g. Make sure the larger (30 mm) sleeve is on the left eyepiece.

**Result:** found and fixed a mirror error: earlier versions put the larger sleeve on the user's right. The sleeves became open cages of 4 mm struts, and the cradle walls went to 2.5 mm with windows and a segmented hook. CAD: `cad/history/v12-one-piece-46g/`.

## 13. Two parts (about 31.6 cm³, about 40 g)

**Decision:** split it into two parts, so nothing is printed only to hold the part up during printing.

**Result:** the frame prints upside down, so its walls no longer reach down to the bed. The back rail moved onto the cradle, which became a sliding carriage, printed on its back. The carriage drops onto the back of the track and slides forward. CAD: `cad/history/v13-two-part/`.

**First print test, on the microscope:** with some parts broken off and adjusted by hand, it worked: the phone's camera got an image through the eyepiece. Findings:

- Both sleeves were too tight.
- The wide part of the left sleeve, which was built for 30 mm, fit the right eyepiece perfectly. So the right eyepiece is about 30 mm, and the earlier 25 mm top measurement was off.
- The phone was used in landscape in its case, with its long edge in the cradle. In that orientation it's longer than the gap between the cradle's end stops.

![v13 mounted on the microscope](images/v13-mounted.jpg)
![v13 side view on the eyepiece](images/v13-mounted-side.jpg)

## 14. Resized from the print test (about 37 cm³, about 48 g)

**Decision:** keep the design and scale it to fit what the print test showed.

**Result:**
- Both sleeves are sized for a 30 mm eyepiece top.
- The left sleeve grips the top 30 mm of the eyepiece, then opens to about 38 mm so it clears the knurled diopter ring.
- The cradle's end stops were removed, so the cased phone can sit in landscape.
- The sizing rings are now 30 mm and 37.5 mm.

CAD: `cad/history/v14-two-part-resized/`.

## 15. Back to one part (about 43 cm³, about 54 g)

**Decision:** one part, no assembly.

**Result:** v14's sizes, in the v12 print-in-place layout. The cradle prints already trapped on the dovetail track, with the flex detent tab and the back rail fixed to the frame. The side walls go down to the bed again so nothing prints over open air; that is where the extra 6 g over v14 comes from. There are no end stops on the cradle, for the cased phone in landscape. CAD: `cad/history/v15-one-piece/`.

## 16. Buckle-style lock (about 51 cm³, about 64 g)

**Decision:** the click positions weren't really working. Replace them with something like a side-release buckle, which is easier to print and easier to reach, but keep the front-to-back adjustment.

**Result:**
- Each side of the frame got an outer rail with square notches every 2 mm, held off the wall by fins with 45° gussets.
- Each cradle leg got a spring arm rooted at its bottom, with three square teeth that sit in the notches and a thumb button through a window in the rail. The button sits 1.2 mm outside the rail, which is its press travel.
- Squeezing the buttons about 0.9 mm lifts the teeth out of the notches; letting go locks the cradle again.
- Square teeth hold the cradle against the phone's weight by their shape, where the old 1.5 mm V-teeth relied on spring force.
- Checked in the model: clear at every step, blocked between steps, free to slide with the teeth pressed in, and trapped on the track.

Follow-up fix: the back rail had been 4.5 mm taller than the cradle's foot. That height suited the upright phone, whose camera plateau sat on the foot. In landscape, the foot and the rail both touch the case's back, so the taller rail would tip the phone about 4° off the eyepiece axis. The rail is now the same height as the foot.

Follow-up fix: Bambu Studio said the print needed supports. The cause was three tiny crush ribs in the left sleeve. They started where the bore narrows from 38 mm to 30 mm, so their first layers printed in midair. They now start above the taper. A layer-by-layer check of the model shows no floating islands and no overhang reaching more than 1.5 mm past its support; everything left is a bridge supported at both ends.

Follow-up: the cradle bar and back rail each bridged about 100 mm, which PETG prints with noticeable sag. Two free-standing breakaway posts now sit under the middle of each, with a 0.2 mm gap on top and a 1.5 mm neck to snap at. That halves each span for about 2 g of plastic, against an estimated 8–20 g for supports under every overhang. A bridge-tuned Bambu process preset is included.

Renders (eyepieces and head are simplified stand-ins):

![v16 mounted with the phone](images/v16-render-mounted-with-phone.png)
![v16 from behind](images/v16-render-from-behind.png)
![v16 buckle lock close-up](images/v16-render-lock-closeup.png)

CAD: `cad/history/v16-one-piece-buckle/`.

## 17. Two parts again, sturdier (about 93 g with posts)

**Decision:** print-in-place really wasn't working, and the part felt flimsy. Make it sturdier and print it as two pieces.

**Result:**
- **Frame:** sleeve walls 2.4 mm (were 1.8), side bands 4 mm (were 3). Each band carries a 24 mm deep U-channel with a floor, end walls and a ribbed outer wall: a box beam instead of a free-standing rail. A cross tie behind the sleeves closes the two back strips into a frame; before, they hung off one end and flexed about 2 mm under a light tap.
- **Carriage:** cradle plate 4 mm, a continuous hook, three runners, and a back rail with a stiffening rib.
- **Lock:** a snap-in buckle. Spring arms on the carriage legs carry three teeth with 45° lead-ins and flat tops. Pushing down cams the arms in until the teeth click into notches every 2 mm; the flat tops stop the carriage from lifting. Squeezing the finger pads 2.2 mm (about 12 N per side) pulls the teeth 1.45 mm, 0.5 mm more than they need to clear.
- **Checked in the model:** no interference anywhere from 7 to 31 mm of travel, jammed between steps, held against lifting, free to slide and lift out with the teeth retracted. Both parts are single watertight solids with no floating islands and no overhang over 1.5 mm in their print orientations.
- Built by splitting the frame and carriage between two parallel CAD passes against one shared dimension file, then having each pass review the other part. The reviews caught a collision at the far end of travel, too little release margin, 0.75 mm notch ridges (now 1 mm), the floppy back strips, and breakaway posts too thin to stand 50 mm tall.

![v17 parts](images/render-v17-two-parts.png)

CAD: `cad/history/v17-two-part-buckle/`. Never printed: replaced by v18 the same day.

## 18. Bolt-on clamp (about 76 g with fins)

**Decision:** the printed v16 fit the microscope well, but it was flimsy and the holding mechanism didn't really hold. Keep v16's fit, keep two parts, and hold the carriage with an M3 × 10 mm bolt instead of a printed spring lock.

**Result:**
- Sleeve bores and spacing are the same as v16. The walls are thicker, 2.4 mm against 1.8, with the extra on the outside only.
- Each frame side band is 5 mm thick, with a 12 mm deep clamp zone carrying 45° serrations, a bolt hole and a trapped-nut pocket. The two back strips are tied together behind the sleeves.
- Each carriage side has a 4 mm skirt with matching serrations and a 24 mm slot. Tightening the bolt meshes the serrations, so position is held by their shape in 1 mm steps, not by friction or a printed spring.
- Checked in the model: clear at every whole-mm position from 7 to 31, blocked at half-steps, the bolt clear of both parts across the full slot, and the nut fits its pocket. Both parts print with no supports.
- 17 g lighter than v17, because the U-channel and spring arms are gone.

![v18 parts](images/render-v18-two-parts.png)

CAD: `cad/current/` (v18 print file kept in `cad/history/v18-two-part-bolt/`).

## 18.2. Slightly tighter sleeves

**Decision:** v18 printed and worked well; the sleeves just sat a little loose. A 1.25 mm tighter version was drafted first, then cut back to 0.5 mm.

**Result:** every sleeve bore is 0.5 mm smaller in diameter: tops and the right sleeve 29.8 mm (crush ribs 29.0), the left sleeve's lower section 37.3 mm (ribs 36.5). Nothing else changed. Fit, lock, bolt and print checks re-run and passed.

Follow-up: "M7000D" is engraved 0.6 mm deep on the underside of both side bands' clamp zones (the face that points up on the print bed), so each frame shows which microscope it fits.
