# Green laser distance sensors for alignment

A visible spot helps an installer position a target. The receiver still needs enough returned light for a valid measurement. Evaluate spot visibility and measurement quality separately.

## Compare two green configurations

| Model | Listed working range | Published wavelength | Housing |
|---|---|---|---|
| [LDK-P4 green laser sensor](https://lasersensor.net/en/product/industrial-grade-laser-range-sensor/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=green_laser_distance_sensor) | 0.03–40 m | 510–530 nm | IP54 |
| [LDJG-P4 green laser sensor](https://lasersensor.net/en/product/ldjg-p4-green-laser-distance-sensor-100m/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=green_laser_distance_sensor) | 0.03–100 m | 510–530 nm | IP54 |

For a 25 m installation both models cover the nominal distance. At 60 m only the second model covers it on paper. Test at the actual distance before selecting the enclosure and bracket.

## Compare surfaces under controlled conditions

Keep the mounting position, reference distance and acquisition mode fixed. Collect 100 attempts per condition and count timeouts as failed attempts. If the unit streams continuously, use a fixed observation window and record the gaps between valid frames.

| Trial | Change one variable | Record |
|---|---|---|
| Baseline | Matte reference plate | Median error and valid count |
| Production material | Substitute the real part | Shift from the baseline |
| Lighting | Switch on the brightest normal work lights | Lost readings and longest gap |
| Angle | Rotate the part through its expected tilt | Sudden changes or missing returns |

For example, 97 valid readings from 100 attempts yield a 97% valid rate. Report the three failures alongside the median error. A tight cluster of valid readings can hide an intermittent problem.

Use the [installation guide](Industrial-Laser-Range-Sensor.md) to check target margins.

[Back to the repository overview](../README.md)
