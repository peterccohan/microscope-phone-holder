import sys, numpy as np, trimesh, cadquery as cq
sys.path.insert(0,'.')
import v18_common as c, frame_v18 as fr, carriage_v18 as ca
def tm(w, path):
    cq.exporters.export(w, path, tolerance=0.02, angularTolerance=0.1); return trimesh.load(path)
Fp = tm(fr.frame_print(), "/tmp/fp.stl"); Cp = tm(ca.carriage_print(posts=True), "/tmp/cp.stl")
# lay out on a 256 plate: frame at back, carriage in front
def place(m, cx, cy):
    b = m.bounds; m = m.copy(); m.apply_translation([cx - (b[0][0]+b[1][0])/2, cy - (b[0][1]+b[1][1])/2, -b[0][2]]); return m
fy = Fp.extents[1]; cy_ = Cp.extents[1]; gap = 10
tot = fy + gap + cy_; y0 = 128 - tot/2
Fpl = place(Fp, 128, y0 + cy_ + gap + fy/2); Cpl = place(Cp, 128, y0 + cy_/2)
sc = trimesh.Scene(); sc.add_geometry(Fpl, node_name="frame", geom_name="frame"); sc.add_geometry(Cpl, node_name="carriage", geom_name="carriage")
sc.export("out/phone-holder-v18-two-part.3mf")
print("plate bounds", np.round(Fpl.bounds,1).tolist(), np.round(Cpl.bounds,1).tolist())
print("mass g: frame %.1f carriage+posts %.1f total %.1f" % (Fp.volume/1000*1.27, Cp.volume/1000*1.27, (Fp.volume+Cp.volume)/1000*1.27))
asm = cq.Assembly(); asm.add(fr.frame(), name="frame"); asm.add(ca.carriage(c.PRINT_F), name="carriage")
asm.save("out/phone-holder-v18-assembly.step")
tm(fr.frame(), "out/frame-v18.stl"); tm(ca.carriage(c.PRINT_F), "out/carriage-v18-at-F19.stl")
