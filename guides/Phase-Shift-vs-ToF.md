# Phase shift vs pulsed time of flight

Both approaches estimate how long light takes to travel to a target and back. This guide uses “pulsed ToF” for systems that time a returned pulse.

## How the distance is derived

**Phase shift.** The transmitter modulates light at a known frequency. The receiver compares the returned modulation with the transmitted reference. A full cycle repeats the same phase, so the system needs to resolve which cycle contains the target.

**Pulsed ToF.** The instrument measures the round-trip delay of a pulse. Distance is approximately the speed of light in the medium multiplied by that delay and divided by two. A 1 m change in distance changes the round-trip delay by about 6.7 ns in air.

## Match the method to the job

| Requirement | Starting point | Qualification question |
|---|---|---|
| Millimetre-scale distance checks | [LDL-T phase measurement module](https://lasersensor.net/en/product/ldl-t-laser-distance-measuring-sensor/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=phase_shift_vs_tof) | What accuracy is sustained at the required update rate? |
| Distance feedback to a current input | [LDL-T analog output model](https://lasersensor.net/en/product/analog-output-laser-distance-sensor-4-20ma/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=phase_shift_vs_tof) | How much error does the PLC channel add across the span? |
| Compact long-range measurement | [TS1224 pulsed rangefinder](https://lasersensor.net/en/product/ts1224-2000m-tof-laser-distance-sensor/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=phase_shift_vs_tof) | How large and reflective is the distant target? |
| Longer outdoor baseline | [PTFG 905 nm rangefinder](https://lasersensor.net/en/product/ptfg-laser-rangefinder-module-arduino/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=phase_shift_vs_tof) | How often does the device return a valid result at the limit? |

## Compare results fairly

Use the same reference positions within both devices’ operating ranges. Measure signed error, spread, invalid readings and latency separately. Keep any filtering settings with the results.

For example, a carriage travelling at 1 m/s moves 50 mm during 50 ms of latency. Even a perfectly accurate historical reading can be too old for the control loop. Check timestamps before attributing a moving-target error to the optical method.

Continue to the [selection guide](Sensor-Selection-Guide.md).

[Back to the repository overview](../README.md)
