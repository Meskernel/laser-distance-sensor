# Industrial laser range sensor installation

A warehouse carriage can move sideways as well as along the rail. A sensor aligned with the carriage at the near stop may illuminate a bracket at the far stop. Check the entire travel path before adjusting software offsets.

## Compare two installation options

The [LDK-P4 industrial laser range sensor](https://lasersensor.net/en/product/industrial-grade-laser-range-sensor/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=industrial_laser_range_sensor) is listed for distances up to 40 m. For longer aisles, evaluate the [LDJG-P4 green laser distance sensor](https://lasersensor.net/en/product/ldjg-p4-green-laser-distance-sensor-100m/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=industrial_laser_range_sensor) rated up to 100 m. Both product pages list IP54. Check exposure to water, dust buildup and condensation separately.

## Estimate alignment tolerance

For a small angular mounting error, lateral drift is approximately distance × tan(angle). At 30 m, an error of 0.1° shifts the spot by about **52 mm**. A 100 mm wide plate centered on the intended axis provides only 50 mm to either edge.

Allow additional margin for the spot radius, carriage play and vibration. Use the measured spot footprint at the far stop. A larger target may solve a problem that software averaging cannot.

## Commission the installation

| Position | Observation | Follow-up |
|---|---|---|
| Near stop | Clearance and reference offset | Check the mechanical datum and minimum range. |
| Mid travel | Sudden jumps at fixed locations | Inspect posts, cables and reflective edges. |
| Far stop | Remaining target margin | Adjust alignment or enlarge the plate. |
| Return travel | Difference at the same positions | Check backlash and bracket movement. |

Repeat with adjacent equipment running. Save raw readings before enabling filters and flag stale data explicitly in the controller.

See [application test plans](Laser-Sensor-Applications.md) for dynamic checks.

[Back to the repository overview](../README.md)
