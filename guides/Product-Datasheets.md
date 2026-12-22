# Meskernel product datasheets and revision checks

Open the [Meskernel datasheet library](https://lasersensor.net/en/download/datasheet/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=datasheets) to locate available documents. The links in the first column below open product specifications. Some library entries group several hardware versions under one family name.

## Find the right document

| Product specification | Library entry to check | Confirm before use |
|---|---|---|
| [LDL-T digital sensor](https://lasersensor.net/en/product/ldl-t-laser-distance-measuring-sensor/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=product_datasheets) | LDL-T | Board revision, connector orientation, logic levels and continuous mode |
| [LDL-T 4–20 mA sensor](https://lasersensor.net/en/product/analog-output-laser-distance-sensor-4-20ma/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=product_datasheets) | LDL-T family | Request the analog wiring supplement, loop supply and configured span |
| [LDK-P4 40 m green sensor](https://lasersensor.net/en/product/industrial-grade-laser-range-sensor/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=product_datasheets) | LDK Green | Confirm P4 enclosure, supply range and cable pinout |
| [LDJG-P4 100 m green sensor](https://lasersensor.net/en/product/ldjg-p4-green-laser-distance-sensor-100m/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=product_datasheets) | LDJ Green | Confirm the green 100 m variant, dimensions and interface |
| [TS1224 2000 m module](https://lasersensor.net/en/product/ts1224-2000m-tof-laser-distance-sensor/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=product_datasheets) | TS1224 | Confirm range variant, reflectivity conditions and firmware protocol |

## Before releasing a design

- Match the complete order code on the quotation, drawing and module label.
- Check the document revision and whether the connector view faces the mating side or cable side.
- Confirm electrical limits against the exact revision before applying power. Resolve conflicting values with the manufacturer.
- Keep the dimensional drawing, communication specification and sample output with the approved parts list.

## Request a missing document

> Please send the current datasheet, mechanical drawing and connector pinout for [model and order code], hardware revision [revision], with [interface]. Our target is [material and size] at [distance range]. We require [accuracy] at [valid readings per second]. Please confirm the test conditions and provide the matching protocol or analog scaling instructions.

For a first bench test, use the [RS485 guide](RS485-Laser-Distance-Sensor.md) or [PLC current scaling example](../ldl-t/docs/analog.md).

[Back to the repository overview](../README.md)
