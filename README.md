# Wind Charger

A small plug-in windmill that helps to keep a LoRa sensor's battery charged. A standard DC motor works as the generator. **One charger board takes both the solar panel and the windmill** and charges the sensor's battery from whichever gives power. The board also works with the panel alone or the windmill alone. The sensors send their readings to a [home receiver](https://github.com/boodskap/lora-receiver) or a LoRaWAN gateway, and on to [Boodskap](https://boodskap.io), an IoT platform.

<img src="docs/images/hero.png" alt="The wind charger: an orange rotor of six stacked stages on a white mast, on a steel pole" width="420">

![Both sides of the circuit board](docs/images/pcb.png)

![The circuit board at an angle](docs/images/pcb_assembled.png)

> [!NOTE]
> This is an open-source prototype, shared for you to build, learn from and improve. The design is calculated and simulated on a computer, and trying it in real wind is the next step. Please review the design for your own needs and use it at your own discretion. If you build one, we'd love to hear how it goes. Companies are welcome to take it further: see [To make this a product](#to-make-this-a-product).
>
> Have someone qualified check the mounting and the circuit before you put it up. Never mount it above a place where people walk, sit or park.

## Will it work where you live?

One of our sensors needs about **0.5 mW** all day long (3 mAh a day, by calculation). This is what we expect the wind charger to put into the battery, on average over a month:

| Average wind at the rotor | Typical place | Into the battery | Enough? |
|---|---|---|---|
| 1.5 m/s (5 km/h) | Yard or balcony between houses | 0.1 to 0.5 mW | **Usually not** |
| 2 m/s (7 km/h) | Low roof with trees around | 0.9 to 1.9 mW | Perhaps |
| 2.5 m/s (9 km/h) | Open flat roof | 2 to 4 mW | Yes, by calculation |
| 4 m/s (14 km/h) | Coast, hilltop, open field | 8 to 13 mW | Yes, by calculation |

**These are calculations, not measurements, and the true figures may be half of these or less**, because friction in the bearings counts for a lot in light wind. The rotor will probably need 2.5 to 3 m/s to start turning. The table was worked out for our first board, which passed the energy on through the sensor's own charger. This board skips that step, so it should lose less, but we have not worked out new figures.

**If you have sun, a solar panel is better.** The usual 5 V, 60 mA panel costs about ₹75 and gives many times more energy. The wind charger makes sense where the panel gets little sun, through weeks of monsoon cloud, or as a second source beside a panel. That is what this board is for.

**Measure before you build.** The weather report's wind is measured at 10 m over open ground, and a garden often gets less than half of it. Our [wind meter](https://github.com/boodskap/wind-meter) can tell you in a week or two.

## Contents

[How it fits together](#how-it-fits-together) · [How it works](#how-it-works) · [Parts and cost](#parts-and-cost) · [Printing](#printing) · [Wiring](#wiring) · [Circuit board](#circuit-board) · [Try the motor first](#try-the-motor-first) · [Assembly](#assembly) · [Where to put it](#where-to-put-it) · [Safety](#safety) · [What was checked](#what-was-checked) · [Packaging](#packaging) · [To make this a product](#to-make-this-a-product)

## How it fits together

![Cutaway of the wind charger with its parts named](docs/images/cutaway.png)

![Exploded view of the wind charger with every part named](docs/images/exploded.png)

![Cutaway of a solar sensor with the charger board under the roof of its hood](docs/images/charger_in_sensor.png)

The pictures are drawn from the 3D models. The boards are simplified, and the small screws and cables are not shown.

## How it works

- **The rotor** is a Savonius rotor: curved blades that catch wind from any side. It gives less power than a propeller of the same size, but it needs no tail and no sliding contacts, and it turns more slowly. It is made of six equal stages, each turned 30° against the one below, so that some blade always faces the wind. It turns **anticlockwise, seen from above**. It is 140 mm across and 155 mm high.
- **The motor** is only turned, not loaded. The weight and the push of the wind go through an M8 steel rod and two ball bearings.
- **The charger board** sits inside the sensor, between the battery and the sensor's own board. It has two chargers that work side by side:
  - **Solar:** a CN3065 charges the cell from a 5 V panel and stops at 4.2 V. It takes as much as the panel can give, up to 0.1 A.
  - **Wind:** a BQ25570 lifts the motor's 0.1 V and more to the battery's voltage and stops at 4.07 V. It draws about half of the motor's open voltage, which gets the most power out of a DC motor.
- **One heat switch stops both.** Only the heat switch joins the chargers to the cell. When the battery reaches about 40 °C, nothing from the sun or the wind gets in.
- **Storm protection.** In a storm the motor alone could reach about 20 V. A 3.9 V clamp diode and a resettable fuse keep that away from the booster.
- **The USB part can sleep.** The sensor sees only a battery. No 5 V from the panel reaches its processor board, so its USB part does not wake up in sunshine.

No program needs to change. Two things look different: the sensor's report always says "not charging", because its own charger is no longer used by sun and wind, while the battery voltage and the low battery warning work as before. Charging the sensor by USB still works, but the heat switch does not stop that.

## Parts and cost

About **₹2,900**, most of it estimated. Prices are from December 2026, before delivery.

| Part | Qty | About ₹ |
|---|---|---|
| DC motor RF-500TB-12560: 32 mm across, 19.4 mm long, 2 mm shaft, 6 V 2700 rpm. We found it only with sellers abroad | 1 | 300 (est.) |
| BQ25570RGRR booster chip | 1 | 895 |
| CN3065 solar charger chip, DFN-8 | 1 | 60 (est.) |
| Circuit board and its other small parts: [list](hardware/pcb/fabrication/universal_charger_parts_list.csv) | 1 | 400 (est.) |
| Ball bearings 608ZZ | 2 | 40 |
| M8 threaded rod, stainless A2-70, 240 mm | 1 | 100 (est.) |
| M8 locking nuts with nylon ring (DIN 985), stainless | 3 | 45 (est.) |
| M8 plain nut and two wide washers 24 mm (DIN 9021), stainless | | 30 (est.) |
| ASA filament, about 820 g, and 10 g of PETG | | 800 |
| Two M2.5 × 16 mm self-tapping screws, M4 × 70 mm bolt with locking nut, epoxy, outdoor cable, JST XH 4-pin plug, short lead with a JST PH 2-pin plug, 2 mm double-sided foam tape, silicone, lacquer | | 250 (est.) |

A 1 inch steel pipe (33.7 mm outside) for the pole is extra. The panel, the battery and the heat switch come from the sensor. For **solar only**, you need just the board, without its wind parts if you like: U1, L1, F1, D1, D2, C1 to C4, R2 to R6 and J4. That saves about ₹1,000.

**Another motor?** Many small DC motors work as a generator. Look for a **low speed for its voltage** (450 rpm for each volt is good, 1,200 is about the most) and a shaft that turns very easily with your fingers. The 24 mm RF-300 motor from old DVD players costs about ₹30 in India and should give roughly half the energy. It needs a ring to fill its seat, or a mast with a smaller `motor_d`. Hobby car motors ("130" size, 10,000 rpm and more) and geared motors will not work here.

## Printing

The STL files in [`hardware/stl`](hardware/stl) lie the right way up and need no supports, by our check. The 3MF files in [`hardware`](hardware) are ready plates for a 256 mm bed. [`wind_charger.step`](hardware/wind_charger.step) is for changes in CAD, and [`hardware/source`](hardware/source) has the design as text.

| File | Copies | Material | |
|---|---|---|---|
| `rotor_stage_print_6` | **6** | ASA | **Solid: 4 walls, 100% infill.** 78 g each |
| `top_disc` | 1 | ASA | Solid: 4 walls, 100% infill |
| `mast` | 1 | ASA | **Solid: 6 walls, 100% infill.** 213 mm tall, 261 g |
| `rain_skirt`, `motor_clamp` | 1 each | ASA | Solid: 4 walls, 100% infill |
| `drive_cup`, `motor_hub`, `bearing_spacer` | 1 each | PETG | Solid: 4 walls, 100% infill |

Use a 0.4 mm nozzle, 0.2 mm layers and dry ASA in a closed printer, so that the layers bond well. PLA and PETG are too weak in the heat for the rotor and the mast.

## Wiring

![Wiring: panel and motor on the left of the charger board, battery, heat switch and sensor on the right](docs/images/wiring.png)

The diagram is also in [a PDF](docs/wiring_diagram.pdf) for printing.

| On the board | What goes in |
|---|---|
| PANEL, two solder holes | The solar panel's wires, straight through the hole in the hood's roof and the hole in the board |
| MOTOR, JST XH 4-pin | The windmill's cable, on the two outer pins. **Find plus with a meter first**: see [assembly](#assembly) |
| HEAT SW, JST XH 3-pin | The sensor's heat switch, on the two outer pins. **Without it nothing charges.** Never bridge it |
| CELL, JST PH 2-pin | The battery |
| SENSOR, two solder holes | A short lead with a JST PH 2-pin plug, for the sensor's **BATTERY** socket |

The sensor's own SOLAR and HEAT SW sockets stay empty.

> [!CAUTION]
> **Check plus and minus of the battery and of the SENSOR lead with a meter before you plug them in.** JST plugs are sold with either wire order. A reversed cell can destroy the board or catch fire. Use only a cell with its own protection circuit.
>
> **Never connect the motor or the panel straight to the battery.**

## Circuit board

The pictures of the board are [at the top of this page](#wind-charger).

The board is 31 × 36.4 mm. It is stuck under the roof of the sensor's hood with its parts hanging down, so the case keeps its size.

> [!IMPORTANT]
> This board has been designed and checked on a computer only. Nobody has made or tested one. **It charges a lithium cell directly, so someone who knows lithium charging must review it before you order it.**

**Try its shape on paper first.** Print the [paper template](hardware/pcb/fabrication/universal_charger_paper_template.pdf) on A4 at 100 % ("Actual size"), check its rulers, stick it on card, cut it out and lay it in the printed case. It shows the outline, the screw holes and the height, not the circuit.

**Will it fit?** We put the board into the 3D models of 18 solar sensors that have a circuit board:

| Sensors | |
|---|---|
| Balcony, compost, dust, flood, flow, gate, plant waterer, pressure, rain, snapshot camera, soil, sun, vehicle, weather station, wind meter | Fits with its sockets |
| Tank, well, pump | **Leave out the three sockets** and solder the wires into their holes. Put a plug into each of these wires, so that the hood still comes off |

Real wires and plugs take more room than a model shows. Close the hood by hand first, and never press it shut.

**Files** in [`hardware/pcb`](hardware/pcb): the KiCad 9 project, a 3D model, and in `fabrication` the files for the board maker (`universal_charger_gerbers.zip`), the parts list, the placement file, the [schematic](hardware/pcb/fabrication/universal_charger_schematic.pdf) and an assembly drawing. The parts list has no shop numbers yet, so whoever orders must fill them in and check each part's direction.

**To order:** 2 layers, 1.6 mm thick, lead-free finish. Let the board maker fit the small parts, because the two chips have no legs and are hard to solder by hand.

| Setting | Set by | Value |
|---|---|---|
| Solar charging stops | CN3065, fixed | 4.20 V, 1% |
| Wind charging stops | R2, R3 | 4.07 V, at most about 4.19 V with all tolerances |
| Largest solar charging current | R9 | 0.1 A. This is for the 500 mAh cell. For a smaller cell use a larger resistor: 1800 ÷ amperes |
| Highest voltage at the booster | D1 | 3.9 V clamp; the chip's limit is 5.1 V |
| Highest voltage at the solar charger | D4 | 5.6 V clamp; the chip's limit is 6 V. Use a 5 V panel of 1 W at most |
| Current to the sensor | Q1, plugs | We suggest 1 A at most |

The settings follow the datasheets of the [BQ25570](https://www.ti.com/lit/ds/symlink/bq25570.pdf) and the [CN3065](https://files.seeedstudio.com/wiki/Seeeduino_Stalker_V3_1/resources/DSE-CN3065.pdf). The resistors at the booster are very large, so **finger marks, flux or damp on the board change its voltage**. Clean it well, and coat it with clear circuit board lacquer, but keep the lacquer out of the sockets.

**To check on the first board, before a battery goes near it:**

1. Put a 1000 µF capacitor in place of the cell and bridge HEAT SW for this test only.
2. Feed 5 V, limited to 0.1 A, into PANEL. The capacitor must stop at 4.16 to 4.24 V.
3. Take that away and feed 1 V through 22 Ω into MOTOR. The capacitor must stop at 4.0 to 4.19 V.
4. Open HEAT SW: the capacitor's voltage must no longer rise with either source.
5. Put 0.3 A through D1. Its voltage must stay below 5.1 V.
6. The booster's second converter is not used. The datasheet does not say how to leave its pins. We grounded VOUT_EN and VOUT_SET and left VOUT and LBUCK open. Ask TI, or measure.

The light D5 is on while the sun charges. It is for the workbench and can't be seen in the closed case.

## Try the motor first

Do this before you order the board or print the mast. It tells you more than our calculation.

1. Check that the shaft turns very easily by hand.
2. Spin the shaft with a drill at a known speed, about 300 rpm, and measure the open voltage. **0.6 V at 300 rpm** is what this design counts on.
3. Put a 22 Ω resistor across the motor. At the same speed you should still see about 0.3 V.
4. When the rotor and the mast are printed, put them in front of a fan and measure the voltage across the 22 Ω resistor. Power in mW = volts × volts ÷ 22 × 1000. About half of that would reach the battery.

## Assembly

1. **Bearings.** Wash the grease out and add a drop of light machine oil. Press one into the mast from above. From below, push in the printed spacer and then the second bearing, up to its shoulder.
2. **Rod.** Screw a locking nut on until its lower side is 60 mm from the rod's lower end. Add a wide washer and the rain skirt, with its open side down.
3. **Rotor.** Put thin epoxy in the grooves under a stage, then lower it over the blade tops of the one below. The grooves turn each stage 30° by themselves. The top disc goes last. **Do not leave the glue out:** by our calculation, blades with loose tops can break in a storm.
4. **Clamp it** with the second washer and locking nut, until no stage can turn on the rod. Let the glue set for a day and tighten once more.
5. **Pull-test the rotor.** Work near the floor, wear eye protection and stand to the side. Hold the rod, put a wide strap round the middle of a blade and pull straight out with **20 kg** on a luggage scale. Do this with all twelve blades. That is about one and a half times the force that we calculate at 120 km/h. Throw the rotor away if it cracks, creaks or turns white.
6. **Join them.** Put the rod through the mast from above. Screw the third locking nut on from below with a 13 mm socket on a long extension, until the play is gone and the rotor still spins freely. Then pull the rotor up hard. It must not come out.
7. **Balance it.** Hold the mast level, so that the rotor turns like a wheel. If one side always swings to the bottom, bond a little epoxy or a small washer under the opposite edge of the top disc. Repeat until the rotor stays wherever you leave it.
8. **Drive cup.** Screw the plain nut on, tight against the locking nut. Press the cup over it with a little epoxy, slot facing down. Keep glue off the bearing.
9. **Motor.** Solder 15 cm of thin wire to each tab and press the hub onto the shaft. Push the motor up into the mast and turn it until the hub drops into the cup's slot.
10. **Find plus.** Turn the rotor anticlockwise, seen from above, with a meter on the two wires. Mark the wire that reads plus. Lead the wires through the motor clamp.
11. **Clamp the motor.** Put a 3 mm foam ring behind it, press the clamp up and fasten it with the two M2.5 × 16 mm screws from outside. Shorter ones do not reach through the wall. The rotor must still spin freely.
12. **Cable.** Lead a two-wire outdoor cable in through the hole in the mast and put a cable tie round it inside, so that it can't be pulled out. Solder it to the motor's wires, cover each joint with heat-shrink tube, and use the marked wire for plus. Seal the hole with silicone.
13. **Test it on the table.** Turn the rotor by hand or with a fan. The cable's two wires should show a few tenths of a volt or more, with plus on the marked wire.
14. **Pole.** Drill through mast and pipe together, 4.5 mm, 15 mm above the mast's lower end. Fit the M4 bolt and its locking nut.

**Then the charger board, in the sensor.** Unplug the battery and cover the panel first, and finish all soldering before the battery goes back.

15. **Panel.** Cut off the plug of the panel's wires. Solder a short lead with a PH plug to SENSOR, plus to plus.
16. **Stick the board.** Trim the soldered pins on the back to 1 mm. Stick 2 mm double-sided foam tape that does not conduct over the whole back, except the round hole. Lead the panel's wires through the hole and press the board under the hood's roof: the hole goes under the hole in the roof, and the sockets face the end **away from the radio**. Solder the panel's wires to PANEL and seal the roof's hole with silicone.
17. **Windmill cable.** Drill a 5 mm hole low in the hood's end wall, away from the radio. Lead the cable in from below with a small loop outside, tie a cable tie round it inside, and seal the hole. Only then fit the XH 4-pin plug, on the two outer pins.
18. **Plug in,** in this order: heat switch, sensor lead, battery, windmill. The heat switch must stay taped to the battery. Close the hood without pinching a wire, then uncover the panel.

## Where to put it

- **High and open.** Twice the wind gives up to eight times the power. A yard between houses is usually not enough.
- **North of the solar panel** in India, so that it does not shade it.
- **A short, stiff pole.** Fix the pipe at two points, and let as little as you can stand free above the upper one: **0.5 m is good, 1.5 m is the most**. By our rough sum, a 1.5 m pole starts to shake in step with the rotor in an everyday wind of about 17 km/h, a 1 m pole at about 30 km/h, and a 0.5 m pole only near 90 km/h. If it buzzes or shakes, shorten or stiffen it.
- **Let the cable hang in a small loop** below the hole, so that rain drips off.

## Safety

- **Take the rotor in before a cyclone, or whenever 120 km/h or more is forecast.** We calculate that the rotor holds at 120 km/h, but it **may break at 180 km/h**, even if it is printed well. A loose piece can fly far. **Nothing catches it.**
- **Not above people,** paths, seats or cars, and out of children's reach. Do not touch it while it turns.
- **Look at it after every storm** and twice a year. Look for cracks, white marks and play. Replace the rotor every two years. That interval is our guess, not a tested life.
- **Power lines can kill.** Keep every line farther away than the whole length of the pole plus 3 m.
- **Lightning.** A metal pole on a roof can attract it. Do not make it the highest metal there, and ask an electrician about earthing. Neither the windmill nor the charger board has lightning protection.
- **Lithium battery.** The board charges the cell directly. Use an undamaged cell with its own protection circuit, never bridge the heat switch, and do not use the board below 0 °C, because it does not stop for cold.
- **Work at height is dangerous.** Do it on a calm, dry day with a second person.

## What was checked

All of this is calculation and simulation, with ASA at 60 °C. Nothing was tested.

| Check | Result |
|---|---|
| Mast, gust of 180 km/h from two directions, with an allowance for shaking | Holds 2.0 and 2.1 times the load. A **poorly bonded print would break** at about 0.6 times |
| Rotor spinning free at 120 km/h, tops bonded | About 2.7 times, across the layers |
| Rotor spinning free at 180 km/h | Only 1.2 to 1.5 times: **not enough** |
| M8 rod at 180 km/h | About 2 times (hand calculation) |
| Pole, 1.5 m free, at 180 km/h | About 2.3 times (hand calculation, without its brackets) |
| Parts fit each other | No clashes in the 3D model |
| Charger board in 18 solar sensors | Fits 15 with its sockets, and tank, well and pump with soldered wires. Plugs and wires are not in the models |
| Circuit board | Electrical and design rule checks pass without errors or warnings |

The rotor's top speed is a guess: we took the blade tips to move at 1.3 times the wind. Not checked: years of shaking, sunlight on the plastic, glue, screws, ice, salt air, and the life of the motor's brushes. The rotor check is in [`hardware/strength`](hardware/strength).

## Packaging

![The open box from above, with the plug-in windmill and its parts in their thermocol pockets](docs/images/packaging_open.png)

A snug cardboard box, 190 x 190 x 435 mm inside, with pockets cut from flat thermocol (EPS) sheets. [`packaging`](packaging) has the cutting files, full-size paper patterns and a packing guide. It is a design: nothing has been cut or drop-tested yet.

## To make this a product

- **Measure it.** Power against wind speed in a wind tunnel, then a month outdoors beside a wind meter.
- **A better generator.** A brushless motor with a low speed for its voltage, or one wound for this, has no brushes to wear and starts more easily.
- **A storm-proof rotor:** moulded in glass-filled or UV-stable plastic in one or two pieces, tested by spinning it until it breaks, with a brake or a catch for broken parts.
- **Approve the charger:** a review and tests by a lithium battery laboratory, a sensor that also stops charging in the cold, and a second, independent limit against overcharging.
- **A better booster:** adjusting to the wind instead of a fixed half voltage, tests for damp, heat and lightning surges, and approval for electromagnetic interference.
- **Sealing and life tests:** salt, sun, rain and several million turns.
- **One mount** for the sensor, the panel and the rotor.

## Licence

[MIT](LICENSE). Use it, change it and sell it. The 3D models of standard parts on the circuit board come from KiCad's library (CC BY-SA 4.0 with an exception for designs).
