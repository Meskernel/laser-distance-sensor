# Laser distance sensor selection guide

Start with the smallest change the controller must detect and the time available to detect it. A sensor can meet the range requirement and still miss the part moving past it.

## Choose a starting point

| Measurement task | Candidate | First check |
|---|---|---|
| Track a moving surface with a serial controller | [LDL-T digital laser distance sensor](https://lasersensor.net/en/product/ldl-t-laser-distance-measuring-sensor/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=sensor_selection_guide) | Verify the sustained valid output rate on the darkest target. |
| Feed a PLC current input | [LDL-T 4–20 mA transmitter](https://lasersensor.net/en/product/analog-output-laser-distance-sensor-4-20ma/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=sensor_selection_guide) | Match the current endpoints to the working span. |
| Align an enclosed green sensor across a machine | [LDK-P4 40 m sensor](https://lasersensor.net/en/product/industrial-grade-laser-range-sensor/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=sensor_selection_guide) | Check the spot at both ends of travel. |
| Measure across a longer indoor aisle | [LDJG-P4 100 m sensor](https://lasersensor.net/en/product/ldjg-p4-green-laser-distance-sensor-100m/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=sensor_selection_guide) | Test the far target under working lights. |
| Measure a distant outdoor reference | [TS1224 905 nm rangefinder](https://lasersensor.net/en/product/ts1224-2000m-tof-laser-distance-sensor/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=sensor_selection_guide) | Confirm that metre-scale error is acceptable and test reflectivity. |

## Work through a conveyor example

At 0.8 m/s a belt moves 800 mm per second. For readings at most 10 mm apart, the minimum sustained rate is 800 ÷ 10 = **80 Hz**. At 100 Hz the nominal spacing is 8 mm. One missed update doubles that gap to 16 mm.

The application therefore allows at most 12.5 ms between valid readings. Log the longest gap as well as the average rate. Include the controller scan and filtering delays when checking the time available to act.

## Send a useful test request

Include near and far distances, allowable error, maximum gap, target size and finish, ambient lighting, mounting limits and controller input. Ask which settings meet all of those requirements simultaneously.

Try the [offline sampling calculator](../ldl-t/README.md) or compare [phase and pulsed measurements](Phase-Shift-vs-ToF.md).

[Back to the repository overview](../README.md)
