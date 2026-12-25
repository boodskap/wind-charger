# Packaging for the plug-in windmill

A snug cardboard box with a custom thermocol (EPS) insert, cut from flat sheets. Any box maker can make the box, and the sheets need no mould.

> **This is a design. No box or sheet has been cut, and nothing has been drop-tested.** Make one by hand from the paper patterns first, try the fit, and change what does not suit.

![The open box from above, with the plug-in windmill and its parts in their pockets](../docs/images/packaging_open.png)

![The package taken apart: top sheet, contents, pocket sheets, bottom sheet and box](../docs/images/packaging_exploded.png)

## The box

| | |
|---|---|
| Inside | 190 x 190 x 435 mm |
| Outside, about | 196 x 196 x 447 mm |
| Type | Regular slotted box, FEFCO 0201, closed with tape |
| Cardboard | 3-ply (B flute, about 3 mm) |
| Weight when packed, estimated | 1.3 kg. By volume (÷ 5000) a courier may count 3.4 kg |

[`box.dxf`](box.dxf) is the flat box for the box maker. Red is cut and blue is creased. Allowances for the creases differ between machines, so let the maker check the inside size.

## The thermocol sheets

| Sheet | Thickness | File |
|---|---|---|
| 1. Bottom sheet | 26 mm | [`1_bottom_sheet_26mm.dxf`](foam/1_bottom_sheet_26mm.dxf) |
| 2. Pocket sheet | 226 mm | [`2_pocket_sheet_226mm.dxf`](foam/2_pocket_sheet_226mm.dxf) |
| 3. Pocket sheet | 157 mm | [`3_pocket_sheet_157mm.dxf`](foam/3_pocket_sheet_157mm.dxf) |
| 4. Top sheet | 26 mm | [`4_top_sheet_26mm.dxf`](foam/4_top_sheet_26mm.dxf) |

All sheets are 190 x 190 mm, density 15 kg/m³. Sheet 1 goes in first. Each sheet is cut straight through, with a hot wire, a CNC cutter or a sharp knife. If a thickness is not sold, glue thinner sheets together with a glue made for EPS. Other glues dissolve it.

[`templates_full_size.pdf`](templates_full_size.pdf) has the box, what is printed on it, and every sheet at full size. Print it at 100 % and check the 100 mm line first. [`foam/stl`](foam/stl) has the sheets as 3D models.

The pockets follow the product with 0.5 mm of play. The wider notches are for your fingers. The holes in the top and bottom sheets are on purpose too: the product rests on the foam around them. Without them the foam would be too stiff for such a light product, so do not fill them.

## What goes in

| Pocket | Contents |
|---|---|
| Plug-in windmill | The complete unit |

The pole is not in this package.

## Before you pack

1. Test the unit, and let it dry and cool.
2. Put the unit in a thin polypropylene or paper bag, so that no foam crumbs get in. Smooth the bag flat, because the pocket is close.
3. Keep magnets away from each other, from cards and from steel parts. Put loose magnets together in pairs.
4. Hold the rotor with a strip of paper tape, so that it cannot turn.

## Packing

1. Fold the box and tape its bottom.
2. Glue sheets 1 to 3 on top of each other with a glue made for EPS. That holds narrow bridges in place and saves time later.
3. Put the glued block in, with sheet 1 at the bottom.
4. Put every part in its pocket. Do not press: if it needs force, trim the foam.
5. Lay a card on top with the first steps and a link to this repository.
6. Put in the top sheet, sheet 4. The flaps should close flat, without bulging.
7. Close the box with tape and shake it. Nothing may move.

## How well it protects

The plug-in windmill sits 25 mm or more from the cardboard on every side. In a fall from 76 cm, the usual test height for parcels under 10 kg, the plug-in windmill would feel about 80 to 110 g, by our calculation.

The calculation is for the first part in the table above alone, with foam that crushes at 100 kPa. It has not been tested. [How it was worked out](https://github.com/boodskap/lora-receiver/blob/main/packaging/COMMON.md#how-well-it-protects)

## Before you sell it

Fill in the maker's panel on the box. Check the rules for thermocol in your state, and do real drop tests. The [common packaging notes](https://github.com/boodskap/lora-receiver/blob/main/packaging/COMMON.md) cover all of this, and materials that can replace thermocol.
