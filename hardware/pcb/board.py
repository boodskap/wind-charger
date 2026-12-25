"""Booster board of the plug-in wind charger. It hangs upright in the mast: x runs across, y = 0 is the upper edge."""
import json
import boardkit
from boardkit import Board, run

# The chip gets its supply through a fuse and a coil, which KiCad's check can't follow: treat those pins as ordinary ones
_symbol = boardkit.symbol
def symbol(lib_id):
    s = _symbol(lib_id)
    return json.loads(json.dumps(s).replace('"power_in"', '"passive"').replace('"power_out"', '"passive"')) if "BQ25570" in lib_id else s
boardkit.symbol = symbol

# Short straight tracks from the chip's ground pins to the pad under it, and four vias from there to the ground on the back
_stitch = boardkit.stitch
def stitch(path, b):
    import pcbnew
    mm = pcbnew.FromMM; brd = pcbnew.LoadBoard(path); u1 = brd.FindFootprintByReference("U1"); gnd = brd.FindNet("GND"); c = u1.GetPosition()
    for pad in u1.Pads():
        if pad.GetNetname() != "GND" or pad.GetNumber() in ("", "21"): continue
        p = pad.GetPosition(); dx, dy = p.x - c.x, p.y - c.y
        near = lambda v: max(-mm(0.8), min(mm(0.8), v))
        if pad.GetNumber() in ("1", "15"):      # beside a corner: pass 0.06 mm nearer to the middle, clear of the pin round the corner
            y = c.y + dy - (mm(0.06) if dy > 0 else -mm(0.06)); way, w = [(p.x, p.y), (c.x + dx * 0.74, y), (c.x + near(dx), y)], 0.2
        else: way, w = [(p.x, p.y), (c.x + near(dx), p.y) if abs(dx) > abs(dy) else (p.x, c.y + near(dy))], 0.25
        for q, r in zip(way, way[1:]):
            t = pcbnew.PCB_TRACK(brd); t.SetWidth(mm(w)); t.SetLayer(pcbnew.F_Cu); t.SetNet(gnd); t.SetStart(pcbnew.VECTOR2I(int(q[0]), int(q[1]))); t.SetEnd(pcbnew.VECTOR2I(int(r[0]), int(r[1]))); brd.Add(t)
    for x, y in ((-.55, -.55), (.55, -.55), (-.55, .55), (.55, .55)):
        v = pcbnew.PCB_VIA(brd); v.SetPosition(pcbnew.VECTOR2I(c.x + mm(x), c.y + mm(y))); v.SetWidth(mm(0.6)); v.SetDrill(mm(0.3)); v.SetNet(gnd); brd.Add(v)
    pcbnew.SaveBoard(path, brd); _stitch(path, b)
boardkit.stitch = stitch

b = Board("wind_charger", "Wind charger booster",
          outline=[(-13, -48), (13, -48), (13, 0), (-13, 0)],
          texts=[("SENSOR", 5.35, -38.4, {"size": 0.8}), ("Wind charger booster v0.1", 0, -11, {"back": True}), ("PROTOTYPE, NOT TESTED", 0, -14, {"back": True}), ("github.com/boodskap", 0, -17, {"back": True})],
          notes=["The motor's voltage follows the wind: 0.3 V in a breeze, up to about 20 V in a storm. F1 and D1 keep it below 5.1 V at the chip.",
                 "C6 and C7 fill slowly. At 4.8 V, Q1 passes the charge on to the sensor in a burst, until 4.5 V are left."])

B = "Motor input, protected against a storm"
b.wires("J1", 2, "MOTOR", {1: "MOTOR_PWR", 2: "GND"}, (-11.0, -4.6), 90, {1: "+", 2: "-"}, B)
b.add("F1", "Device:Polyfuse", "Fuse:Fuse_1812_4532Metric", "0.14A 60V", {1: "MOTOR_PWR", 2: "WIND"}, (-3.2, -5.0), 0, "MF-MSMF014-2", "Resettable fuse, 0.14 A hold, 60 V, 1812", B)
b.add("D1", "Diode:1N47xxA", "Diode_SMD:D_SMB", "4.3V 3W", {1: "WIND", 2: "GND"}, (4.0, -5.0), 0, "1SMB5916BT3G", "Zener diode 4.3 V 3 W, SMB", B)
b.add("D2", "Diode:1N5819", "Diode_SMD:D_SOD-123", "B5819W", {1: "WIND", 2: "GND"}, (10.6, -5.0), 90, "B5819W", "Schottky diode, SOD-123, in case the motor is wired backwards", B)

B = "Booster, takes half the motor's open voltage"
b.add("U1", "Battery_Management:BQ25570", "Package_DFN_QFN:QFN-20-1EP_3.5x3.5mm_P0.5mm_EP2x2mm", "BQ25570",
      {1: "GND", 2: "WIND", 3: "GND", 4: "VREF", 5: "GND", 6: "GND", 7: "OV_SET", 8: "VRDIV", 9: "GND", 10: "OK_HIGH", 11: "OK_LOW", 12: "GND", 13: "FULL",
       14: None, 15: "GND", 16: None, 17: "GND", 18: "STORE", 19: "VSTOR", 20: "COIL", 21: "GND"}, (0, -15.6), 0, "BQ25570RGRR", "Energy harvesting booster, QFN-20", B, ref_at=(3.5, 2.5))
b.add("L1", "Device:L", "Inductor_SMD:L_Bourns-SRN4018", "22uH", {1: "WIND", 2: "COIL"}, (-6.6, -11.6), 0, "SRN4018-220M", "Coil 22 uH, 4 x 4 mm, more than 0.3 A", B)
b.cap("C1", "10uF", {1: "WIND", 2: "GND"}, (-6.0, -15.4), 180, "0805", "X7R 10 V", B)
b.cap("C2", "10nF", {1: "VREF", 2: "GND"}, (-5.2, -17.8), 180, "0805", "C0G or X7R 25 V", B)
b.cap("C3", "100nF", {1: "VSTOR", 2: "GND"}, (0.4, -11.4), 0, "0603", "X7R 16 V", B)
b.cap("C4", "10uF", {1: "VSTOR", 2: "GND"}, (4.6, -11.0), 0, "0805", "X7R 10 V", B)

B = "Start and stop voltages"
for ref, val, n1, n2, x in (("R1", "4.53M", "OV_SET", "GND", -6.0), ("R2", "8.25M", "VRDIV", "OV_SET", -3.0), ("R3", "845k", "VRDIV", "OK_HIGH", 0.0),
                            ("R4", "8.87M", "OK_HIGH", "OK_LOW", 3.0), ("R5", "3.24M", "OK_LOW", "GND", 6.0)):
    b.res(ref, val, {1: n1, 2: n2}, (x, -21.7), 90, block=B, ref_at=(0, 2.35))

B = "Store: two supercapacitors in a row"
for ref, plus, minus, x in (("C6", "STORE", "MIDDLE", -7.0), ("C7", "MIDDLE", "GND", 3.5)):
    b.add(ref, "Device:C_Polarized", "Capacitor_THT:CP_Radial_D8.0mm_P3.50mm", "0.47F 2.7V", {1: plus, 2: minus}, (x, -28.8), 0, "0.47 F 2.7 V, 8 mm, legs 3.5 mm",
          "Supercapacitor 0.47 F 2.7 V, 8 mm across, at most 13.5 mm tall", B)
b.res("R6", "1M", {1: "STORE", 2: "MIDDLE"}, (-11.2, -24.6), 90, block=B)
b.res("R7", "1M", {1: "MIDDLE", 2: "GND"}, (11.2, -24.6), 90, block=B)

B = "Switch and output to the sensor's SOLAR socket"
b.add("Q2", "Transistor_FET:2N7002", "Package_TO_SOT_SMD:SOT-23", "2N7002", {1: "FULL", 2: "GND", 3: "GATE"}, (9.0, -16.4), 180, "2N7002", "N-channel MOSFET, SOT-23", B)
b.res("R8", "1M", {1: "VSTOR", 2: "GATE"}, (10.6, -12.2), 0, block=B)
b.add("Q1", "Transistor_FET:AO3401A", "Package_TO_SOT_SMD:SOT-23", "AO3401A", {1: "GATE", 2: "VSTOR", 3: "BURST_PWR"}, (9.4, -35.4), 270, "AO3401A", "P-channel MOSFET, SOT-23", B)
b.add("D3", "Diode:1N5819", "Diode_SMD:D_SMA", "SS14", {1: "OUT_PWR", 2: "BURST_PWR"}, (2.6, -35.6), 0, "SS14", "Schottky diode 40 V 1 A, SMA", B)
b.add("D4", "Diode:1N5819", "Diode_SMD:D_SMA", "SS14", {1: "OUT_PWR", 2: "PANEL+"}, (-6.4, -35.6), 0, "SS14", "Schottky diode 40 V 1 A, SMA", B)
b.jst("J2", "XH", 2, "PANEL", {1: "PANEL+", 2: "GND"}, (-9.9, -42.6), 0, {1: "+", 2: "-"}, B)
b.jst("J3", "XH", 4, "OUT", {1: "OUT_PWR", 2: None, 3: None, 4: "GND"}, (1.6, -42.6), 0, {1: "+", 4: "-"}, B)
run(b)
