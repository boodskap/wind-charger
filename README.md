# Wind Charger

A small plug-in windmill that helps to keep a LoRa sensor's battery charged. A standard DC motor works as the generator, and a small booster board turns its few tenths of a volt into something the battery can use. It plugs into the sensor's solar socket, instead of the solar panel or together with it. The sensors send their readings to a [home receiver](https://github.com/boodskap/lora-receiver) or a LoRaWAN gateway, and on to [Boodskap](https://boodskap.io), an IoT platform.

<img src="docs/images/hero.png" alt="The wind charger: an orange rotor of six stacked stages on a white mast, on a steel pole" width="420">

> [!IMPORTANT]
> This is a proof of concept. It has been designed, calculated and simulated on a computer only. Nothing has been printed, wired or tried in wind. Have someone qualified check the design, the mounting and the circuit before you put it up. Never mount it above a place where people walk, sit or park. Companies are welcome to take it further: see [To make this a product](#to-make-this-a-product).

## Will it work where you live?

One of our sensors needs about **0.5 mW** all day long (3 mAh a day, by calculation). This is what we expect the wind charger to put into the battery, on average over a month:

| Average wind at the rotor | Typical place | Into the battery | Enough? |
|---|---|---|---|
| 1.5 m/s (5 km/h) | Yard or balcony between houses | 0.1 to 0.5 mW | **Usually not** |
| 2 m/s (7 km/h) | Low roof with trees around | 0.9 to 1.9 mW | Perhaps |
| 2.5 m/s (9 km/h) | Open flat roof | 2 to 4 mW | Yes, by calculation |
| 4 m/s (14 km/h) | Coast, hilltop, open field | 8 to 13 mW | Yes, by calculation |

**These are calculations, not measurements, and the true figures may be half of these or less**, because friction in the bearings counts for a lot in light wind. The rotor will probably need 2.5 to 3 m/s to start turning, and about 4 m/s for some minutes to wake up an empty booster board.

**If you have sun, a solar panel is better.** The usual 5 V, 60 mA panel costs about ₹75 and gives many times more energy. The wind charger makes sense where the panel gets little sun, through weeks of monsoon cloud, or as a second source beside a panel.

**Measure before you build.** The weather report's wind is measured at 10 m over open ground, and a garden often gets less than half of it. Our [wind meter](https://github.com/boodskap/wind-meter) can tell you in a week or two.

## Contents

[How it fits together](#how-it-fits-together) · [How it works](#how-it-works) · [Parts and cost](#parts-and-cost) · [Printing](#printing) · [Wiring](#wiring) · [Circuit board](#circuit-board) · [Try the motor first](#try-the-motor-first) · [Assembly](#assembly) · [Where to put it](#where-to-put-it) · [Safety](#safety) · [What was checked](#what-was-checked) · [Packaging](#packaging) · [To make this a product](#to-make-this-a-product)

## How it fits together

![Cutaway of the wind charger with its parts named](docs/images/cutaway.png)

![Exploded view of the wind charger with every part named](docs/images/exploded.png)

The pictures are drawn from the 3D model. The board is simplified, and the small screws and cables are not shown.

## How it works

- **The rotor** is a Savonius rotor: curved blades that catch wind from any side. It gives less power than a propeller of the same size, but it needs no tail and no sliding contacts, and it turns more slowly. It is made of six equal stages, each turned 30° against the one below, so that some blade always faces the wind. It turns **anticlockwise, seen from above**. It is 140 mm across and 155 mm high.
- **The motor** is only turned, not loaded. The weight and the push of the wind go through an M8 steel rod and two ball bearings.
- **The booster** (TI BQ25570) takes the motor's 0.3 V and more, draws about half of the motor's open voltage, which gets the most power out of a DC motor, and fills two small supercapacitors.
- **The burst.** When the capacitors reach about 4.8 V, they are switched to the sensor until about 4.5 V are left. The sensor's own charger is therefore only awake for a second or two at a time. A steady trickle would be lost in the charger itself.
- **Storm protection.** In a storm the motor alone could reach about 20 V. A 4.3 V clamp diode and a resettable fuse keep that away from the booster.
- **The sensor's own protection stays in use.** The current goes through its solar socket, so the heat switch still stops charging when the battery is hot.

No program needs to change.

## Parts and cost

About **₹3,000**, most of it estimated. Prices are from December 2026, before delivery.

| Part | Qty | About ₹ |
|---|---|---|
| DC motor RF-500TB-12560: 32 mm across, 19.4 mm long, 2 mm shaft, 6 V 2700 rpm. We found it only with sellers abroad | 1 | 300 (est.) |
| BQ25570RGRR booster chip | 1 | 895 |
| Supercapacitor 0.47 F, 2.7 V, 8 mm across, legs 3.5 mm apart, at most 13.5 mm tall | 2 | 200 (est.) |
| Circuit board and its other small parts: [list](hardware/pcb/fabrication/wind_charger_parts_list.csv) | 1 | 400 (est.) |
| Ball bearings 608ZZ | 2 | 40 |
| M8 threaded rod, stainless A2-70, 240 mm | 1 | 100 (est.) |
| M8 locking nuts with nylon ring (DIN 985), stainless | 3 | 45 (est.) |
| M8 plain nut and two wide washers 24 mm (DIN 9021), stainless | | 30 (est.) |
| ASA filament, about 820 g, and 10 g of PETG | | 800 |
| Two M2.5 × 16 mm self-tapping screws, M4 × 70 mm bolt with locking nut, epoxy, outdoor cable, JST XH plugs, foam, silicone, lacquer | | 250 (est.) |

A 1 inch steel pipe (33.7 mm outside) for the pole is extra.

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

![Wiring: the motor, the optional solar panel and the sensor, all joined to the booster board](docs/images/wiring.png)

The diagram is also in [a PDF](docs/wiring_diagram.pdf) for printing.

| Socket on the board | What goes in |
|---|---|
| MOTOR, two solder holes | The motor's wires. **Find plus with a meter first**: see [assembly](#assembly) |
| SENSOR, JST XH 4-pin | The cable to the sensor, on the two outer pins. Its other end has the plug that fits the sensor's **SOLAR** socket |
| PANEL, JST XH 2-pin | The solar panel, if you use one. It passes straight through to the sensor |

If your sensor is hand-wired, use the same type of plug as its panel. Leave the battery unplugged while you change plugs, and never plug the wind charger into the battery's socket.

With the panel plugged in here, its current passes one more diode, so the battery may fill a little less than before.

> [!CAUTION]
> **Never connect the motor straight to the sensor.** In light wind nothing would happen, and in a storm it could destroy the sensor.

## Circuit board

![Top and bottom of the circuit board](docs/images/pcb.png)

![The circuit board at an angle](docs/images/pcb_assembled.png)

The board is 26 × 48 mm and hangs inside the mast.

> [!IMPORTANT]
> This board has been designed and checked on a computer only. Nobody has made or tested one. Have someone qualified review it before you order it.

**Files** in [`hardware/pcb`](hardware/pcb): the KiCad 9 project, a 3D model, and in `fabrication` the files for the board maker (`wind_charger_gerbers.zip`), the parts list, the placement file, the [schematic](hardware/pcb/fabrication/wind_charger_schematic.pdf) and an assembly drawing. The parts list has no shop numbers yet, so whoever orders must fill them in and check each part's direction.

**To order:** 2 layers, 1.6 mm thick, lead-free finish. Let the board maker fit the small parts, because the booster chip has no legs and is hard to solder by hand.

| Voltage | Set by | Value |
|---|---|---|
| Capacitors full | R1, R2 | 5.12 V |
| Burst to the sensor starts | R3, R4, R5 | 4.84 V |
| Burst stops | R4, R5 | 4.52 V |
| Highest voltage at the booster | D1 | 4.3 V clamp; the chip's limit is 5.1 V |

The settings follow the formulas in [TI's datasheet](https://www.ti.com/lit/ds/symlink/bq25570.pdf). The resistors are very large, so **finger marks, flux or damp on the board change these voltages**. Clean it well, and coat it with clear circuit board lacquer, but keep the lacquer out of the sockets.

**To check on the first board:**

- The voltage across D1 with 0.3 A through it. It must stay below 5.1 V.
- The booster's second converter is not used here. The datasheet does not say how to leave its pins. We grounded VOUT_EN and VOUT_SET and left VOUT and LBUCK open. Ask TI, or measure.
- How well the sensor's charger takes the short bursts.
- That each capacitor stays below 2.7 V.

**No board yet?** A bought BQ25570 module can show whether the idea works, but the ones on sale are often set for a lower voltage and have no storm protection. Use one only on the table.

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
10. **Find plus.** Turn the rotor anticlockwise, seen from above, with a meter on the two wires. Mark the wire that reads plus. Lead the wires through the motor clamp, and solder that wire to MOTOR + and the other to MOTOR −.
11. **Clamp the motor.** Put a 3 mm foam ring behind it, press the clamp up and fasten it with the two M2.5 × 16 mm screws from outside. Shorter ones do not reach through the wall. The rotor must still spin freely.
12. **Board.** Push its upper edge into the clamp's slot, parts toward the cable hole. Put a 10 mm foam pad between the board's back and the mast. Plug in the cable, lead it out through the hole, and seal the hole with silicone.
13. **Test it on the table.** Turn the rotor by hand or with a fan. The two outer pins of the cable should show a few volts in short bursts after some minutes. Only then plug it into the sensor.
14. **Pole.** Drill through mast and pipe together, 4.5 mm, 15 mm above the mast's lower end. Fit the M4 bolt and its locking nut.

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
- **Lightning.** A metal pole on a roof can attract it. Do not make it the highest metal there, and ask an electrician about earthing. The board has no lightning protection.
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
| Parts fit each other, board fits the mast | No clashes in the 3D model |
| Circuit board | Electrical and design rule checks pass without errors or warnings |

The rotor's top speed is a guess: we took the blade tips to move at 1.3 times the wind. Not checked: years of shaking, sunlight on the plastic, glue, screws, ice, salt air, and the life of the motor's brushes. The rotor check is in [`hardware/strength`](hardware/strength).

## Packaging

![The open box from above, with the plug-in windmill and its parts in their thermocol pockets](docs/images/packaging_open.png)

A snug cardboard box, 190 x 190 x 435 mm inside, with pockets cut from flat thermocol (EPS) sheets. [`packaging`](packaging) has the cutting files, full-size paper patterns and a packing guide. It is a design: nothing has been cut or drop-tested yet.

## To make this a product

- **Measure it.** Power against wind speed in a wind tunnel, then a month outdoors beside a wind meter.
- **A better generator.** A brushless motor with a low speed for its voltage, or one wound for this, has no brushes to wear and starts more easily.
- **A storm-proof rotor:** moulded in glass-filled or UV-stable plastic in one or two pieces, tested by spinning it until it breaks, with a brake or a catch for broken parts.
- **A better booster:** adjusting to the wind instead of a fixed half voltage, tests for damp, heat and lightning surges, and approval for electromagnetic interference.
- **Sealing and life tests:** salt, sun, rain and several million turns.
- **One mount** for the sensor, the panel and the rotor.

## Licence

[MIT](LICENSE). Use it, change it and sell it. The 3D models of standard parts on the circuit board come from KiCad's library (CC BY-SA 4.0 with an exception for designs).
