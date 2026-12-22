# Laser distance sensor application test plans

These examples describe proposed acceptance tests. Set project-specific limits with the equipment owner before collecting data.

## Conveyor profile measurement

Use the [LDL-T digital sensor](https://lasersensor.net/en/product/ldl-t-laser-distance-measuring-sensor/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=laser_sensor_applications) above the belt. Measure the empty belt first. For a perpendicular beam, part height equals the empty-belt distance minus the loaded distance. Repeat at several belt positions to isolate belt runout. Check the shortest part at maximum line speed.

## Roll diameter feedback

For a PLC current input, evaluate the [LDL-T 4–20 mA model](https://lasersensor.net/en/product/analog-output-laser-distance-sensor-4-20ma/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=laser_sensor_applications). Aim through the roll axis. If the sensor datum is 750 mm from the axis and the surface is 250 mm away, diameter is 2 × (750 − 250) = **1,000 mm**. Compare a full revolution with a known diameter to reveal eccentricity.

## Warehouse carriage positioning

Mount the [LDK-P4 industrial sensor](https://lasersensor.net/en/product/industrial-grade-laser-range-sensor/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=laser_sensor_applications) on a fixed support facing a carriage plate. Approach three marked stations from both directions. A difference that changes with travel direction warrants a check of mechanical play and timing.

## Long indoor aisle alignment

Evaluate the [LDJG-P4 100 m green sensor](https://lasersensor.net/en/product/ldjg-p4-green-laser-distance-sensor-100m/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=laser_sensor_applications) at the farthest position with all work lights on. Record the distance from the edge of the spot to the nearest plate edge. Repeat after the structure reaches operating temperature.

## Outdoor reference distance

Use the [TS1224 long-range module](https://lasersensor.net/en/product/ts1224-2000m-tof-laser-distance-sensor/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=laser_sensor_applications) with a surveyed reference target. Compare a bright panel with the intended surface at the same distance. Record failed attempts as well as errors. Retain target dimensions and lighting conditions with each run.

## Record the outcome

| Condition | Reference | Median error | Largest absolute error | Valid / attempts | Longest gap | Decision |
|---|---|---|---|---|---|---|
| Normal operation | | | | | | |
| Most demanding condition | | | | | | |

Keep units consistent. The [bench log template](../ldl-t/bench.csv) uses millimetres and milliseconds.

[Back to the repository overview](../README.md)
