"""Universal charger: one board for the solar panel and the windmill, charging the sensor's cell directly.
It is stuck under the roof of the sensor's hood with its parts hanging down. The drawing shows the side with the parts,
so x here is the case's x mirrored: x = -(case x), y = case y. The hole at 0, 0 is where the panel's wires come in."""
import json
import boardkit
from boardkit import Board, run

# The chips get their supply through a fuse, a coil or a diode, which KiCad's check can't follow: treat those pins as ordinary ones.
# The CN3065 is not in KiCad's library. It has the same eight pins as its sister, the CN3063 (compared with both datasheets' pin tables)
_symbol = boardkit.symbol
def symbol(lib_id):
    if "BQ25570" not in lib_id and "CN3065" not in lib_id: return _symbol(lib_id)
    s = json.dumps(_symbol(lib_id.replace("CN3065", "CN3063"))).replace('"power_in"', '"passive"').replace('"power_out"', '"passive"').replace('"open_collector"', '"passive"')
    return json.loads(s.replace("CN3063", "CN3065"))
boardkit.symbol = symbol

# Short straight tracks from the booster's ground pins to the pad under it, and vias from both chips' pads to the ground on the back
_stitch = boardkit.stitch
def stitch(path, b):
    import pcbnew
    mm = pcbnew.FromMM; brd = pcbnew.LoadBoard(path); gnd = brd.FindNet("GND"); u1 = brd.FindFootprintByReference("U1"); c = u1.GetPosition()
    for pad in u1.Pads():
        if pad.GetNetname() != "GND" or pad.GetNumber() in ("", "21"): continue
        p = pad.GetPosition(); dx, dy = p.x - c.x, p.y - c.y
        near = lambda v: max(-mm(0.8), min(mm(0.8), v))
        if pad.GetNumber() in ("1", "15"):      # beside a corner: pass 0.06 mm nearer to the middle, clear of the pin round the corner
            y = c.y + dy - (mm(0.06) if dy > 0 else -mm(0.06)); way, w = [(p.x, p.y), (c.x + dx * 0.74, y), (c.x + near(dx), y)], 0.2
        else: way, w = [(p.x, p.y), (c.x + near(dx), p.y) if abs(dx) > abs(dy) else (p.x, c.y + near(dy))], 0.25
        for q, r in zip(way, way[1:]):
            t = pcbnew.PCB_TRACK(brd); t.SetWidth(mm(w)); t.SetLayer(pcbnew.F_Cu); t.SetNet(gnd); t.SetStart(pcbnew.VECTOR2I(int(q[0]), int(q[1]))); t.SetEnd(pcbnew.VECTOR2I(int(r[0]), int(r[1]))); brd.Add(t)
    for ref, spots in (("U1", ((-.55, -.55), (.55, -.55), (-.55, .55), (.55, .55))), ("U2", ((-.4, -.7), (.4, -.7), (-.4, .7), (.4, .7)))):
        c = brd.FindFootprintByReference(ref).GetPosition()
        for x, y in spots:
            v = pcbnew.PCB_VIA(brd); v.SetPosition(pcbnew.VECTOR2I(c.x + mm(x), c.y + mm(y))); v.SetWidth(mm(0.6)); v.SetDrill(mm(0.3)); v.SetNet(gnd); brd.Add(v)
    for d in brd.GetDrawings():             # the kit does not see the hole when it places this word
        if d.GetClass() == "PCB_TEXT" and d.GetText() == "PANEL": d.SetTextAngleDegrees(0); d.SetTextSize(pcbnew.VECTOR2I(mm(.8), mm(.8))); d.SetPosition(pcbnew.VECTOR2I(mm(150 - 5.5), mm(100 + 3.2)))
    for r in ("J1", "J2"): brd.FindFootprintByReference(r).Reference().SetVisible(False)      # their titles are enough
    pcbnew.SaveBoard(path, brd); _stitch(path, b)
boardkit.stitch = stitch

b = Board("universal_charger", "Solar and wind charger", version="0.2", date="2026-12-26",
          outline=[(-8, -18.4), (23, -18.4), (23, 18), (-8, 18)], cutouts=[[(-2.5, -2.5, 2.4), (2.5, -2.5, 2.4), (2.5, 2.5, 2.4), (-2.5, 2.5, 2.4)]],
          texts=[("v HEAT SW v", 16.6, 6.35, {"size": 0.8}), ("MOTOR", 10.4, -11.45, {"size": 0.8, "rot": 90}), ("+", 10.4, -15.2), ("-", 10.4, -7.7), ("+", 16.6, 13.8, {"size": 0.8}), ("-", 19.14, 13.8, {"size": 0.8}), ("-", 13.6, 11.1),
                 ("+", -7.2, 1.27, {"size": 0.8}), ("-", -7.2, -1.27, {"size": 0.8})],
          notes=["Both chargers feed CHARGE. Only the heat switch joins CHARGE to the cell, so a hot cell is not charged from either source.",
                 "U2 stops at 4.20 V, U1 at 4.07 V. Use a cell with its own protection circuit. Someone who knows lithium charging must review this.",
                 "The motor's voltage follows the wind, up to about 20 V in a storm. F1 and D1 keep it at about 4 V at the chip."])

B = "Cell, protected against a reversed plug"
SIDE = lambda kind, n: f"Connector_JST:JST_PH_S{n}B-PH-K_1x0{n}_P2.00mm_Horizontal" if kind == "PH" else f"Connector_JST:JST_XH_S{n}B-XH-A_1x0{n}_P2.50mm_Horizontal"
def socket(ref, kind, n, value, nets, at, names, block):
    b.add(ref, f"Connector_Generic:Conn_01x0{n}", SIDE(kind, n), value, nets, at, 90, f"S{n}B-PH-K-S" if kind == "PH" else f"S{n}B-XH-A", f"JST {kind} socket, {n} pins, lying", block, names)
socket("J1", "PH", 2, "CELL", {1: "BAT_IN", 2: "GND"}, (16.4, 9.1), {1: "+"}, B)
b.add("Q1", "Transistor_FET:AO3401A", "Package_TO_SOT_SMD:SOT-23", "AO3401A", {1: "BAT_GATE", 2: "BAT+", 3: "BAT_IN"}, (11.4, 10.4), 0, "AO3401A", "P-channel MOSFET, SOT-23", B)
b.res("R1", "100k", {1: "BAT_GATE", 2: "GND"}, (11.0, 13.4), 180, block=B, ref_at=(3.0, 0.5))
b.wires("J5", 2, "SENSOR", {1: "BAT+", 2: "GND"}, (16.6, 15.7), 90, {}, B)

B = "Heat switch: joins both chargers to the cell"
socket("J3", "XH", 3, "HEAT SW", {1: "CHARGE", 2: None, 3: "BAT+"}, (13.4, -1.75), {}, B)
b.cap("C7", "100uF", {1: "CHARGE", 2: "GND"}, (7.4, 6.7), 0, "1206", "X5R 6.3 V", B, ref_at=(-3.5, 0))

B = "Solar charger, stops at 4.2 V"
b.wires("J2", 2, "PANEL", {1: "PANEL+", 2: "GND"}, (-5.2, 1.27), 0, {}, B)
b.add("D3", "Diode:1N5819", "Diode_SMD:D_SMA", "SS14", {1: "SUN", 2: "PANEL+"}, (-5.6, 6.6), 270, "SS14", "Schottky diode 40 V 1 A, SMA", B)
b.add("D4", "Diode:1N47xxA", "Diode_SMD:D_SMB", "5.6V 3W", {1: "SUN", 2: "GND"}, (-3.8, 15.6), 0, "1SMB5919BT3G", "Zener diode 5.6 V 3 W, SMB", B)
b.cap("C5", "22uF", {1: "SUN", 2: "GND"}, (-1.4, 8.6), 180, "0805", "X5R 16 V", B, ref_at=(0, -1.5))
b.add("U2", "Battery_Management:CN3065", "Package_DFN_QFN:DFN-8-1EP_3x3mm_P0.5mm_EP1.65x2.38mm", "CN3065",
      {1: "GND", 2: "ISET", 3: "GND", 4: "SUN", 5: "CHARGE", 6: "GND", 7: "CHRG", 8: "CHARGE", 9: "GND"}, (2.9, 10.6), 0, "CN3065", "Solar lithium charger, DFN-8 3 x 3 mm", B, ref_at=(0, 2.4))
b.res("R9", "18k", {1: "ISET", 2: "GND"}, (-1.4, 11.2), 180, block=B, ref_at=(0, 1.5))
b.cap("C6", "10uF", {1: "CHARGE", 2: "GND"}, (7.0, 9.4), 0, "0805", "X7R 10 V", B, ref_at=(0, 1.5))
b.add("D5", "Device:LED", "LED_SMD:LED_0805_2012Metric", "green", {1: "LED_K", 2: "SUN"}, (3.4, 15.9), 0, "Green, 0805", "Light: the sun is charging", B, ref_at=(0, -1.7))
b.res("R10", "4.7k", {1: "CHRG", 2: "LED_K"}, (7.6, 15.9), 180, block=B, ref_at=(0, -1.5))

B = "Motor input, protected against a storm"
socket("J4", "XH", 4, "MOTOR", {1: "MOTOR_PWR", 2: None, 3: None, 4: "GND"}, (13.4, -15.2), {}, B)
b.add("F1", "Device:Polyfuse", "Fuse:Fuse_1812_4532Metric", "0.14A 60V", {1: "WIND", 2: "MOTOR_PWR"}, (6.9, -1.05), 0, "MF-MSMF014-2", "Resettable fuse, 0.14 A hold, 60 V, 1812", B)
b.add("D1", "Diode:1N47xxA", "Diode_SMD:D_SMB", "3.9V 3W", {1: "WIND", 2: "GND"}, (6.9, 3.25), 0, "1SMB5915BT3G", "Zener diode 3.9 V 3 W, SMB", B, ref_at=(-4.8, -0.05))
b.add("D2", "Diode:1N5819", "Diode_SMD:D_SOD-123", "B5819W", {1: "WIND", 2: "GND"}, (0.4, 5.0), 180, "B5819W", "Schottky diode, SOD-123, in case the motor is wired backwards", B, ref_at=(-3.0, -1.6))

B = "Wind booster, stops at 4.07 V, takes half the motor's open voltage"
X, Y = 1.5, -11.5                       # the chip; its parts are placed round it
b.add("U1", "Battery_Management:BQ25570", "Package_DFN_QFN:QFN-20-1EP_3.5x3.5mm_P0.5mm_EP2x2mm", "BQ25570",
      {1: "GND", 2: "WIND", 3: "GND", 4: "VREF", 5: "GND", 6: "GND", 7: "OV_SET", 8: "VRDIV", 9: "GND", 10: "OK_HIGH", 11: "OK_LOW", 12: "GND", 13: None,
       14: None, 15: "GND", 16: None, 17: "GND", 18: "CHARGE", 19: "VSTOR", 20: "COIL", 21: "GND"}, (X, Y), 180, "BQ25570RGRR", "Energy harvesting booster, QFN-20", B, ref_at=(-3.5, -2.5))
b.add("L1", "Device:L", "Inductor_SMD:L_Bourns-SRN4018", "22uH", {1: "WIND", 2: "COIL"}, (X + 6.0, Y - 4.0), 180, "SRN4018-220M", "Coil 22 uH, 4 x 4 mm, more than 0.3 A", B)
b.cap("C1", "10uF", {1: "WIND", 2: "GND"}, (X + 6.4, Y - 0.2), 0, "0805", "X7R 10 V", B, ref_at=(-3.05, 0))
b.cap("C2", "10nF", {1: "VREF", 2: "GND"}, (X + 5.2, Y + 2.2), 0, "0805", "C0G or X7R 25 V", B, ref_at=(2.55, 0.5))
b.cap("C3", "100nF", {1: "VSTOR", 2: "GND"}, (X - 0.4, Y - 4.2), 180, "0603", "X7R 16 V", B, ref_at=(0, -1.3))
b.cap("C4", "10uF", {1: "VSTOR", 2: "GND"}, (X - 4.6, Y - 4.6), 180, "0805", "X7R 10 V", B, ref_at=(0, -1.5))
for ref, val, n1, n2, x in (("R2", "5.76M", "OV_SET", "GND", 6.0), ("R3", "7.15M", "VRDIV", "OV_SET", 3.0), ("R4", "1.05M", "VRDIV", "OK_HIGH", 0.0),
                            ("R5", "7.68M", "OK_HIGH", "OK_LOW", -3.0), ("R6", "4.42M", "OK_LOW", "GND", -6.0)):
    b.res(ref, val, {1: n1, 2: n2}, (X + x, Y + 6.1), 270, block=B, ref_at=(0, -2.4))
run(b)
