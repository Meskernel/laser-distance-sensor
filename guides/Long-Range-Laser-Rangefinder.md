# Long-range laser rangefinder module selection

A 2 km requirement needs a target description. A large reference panel and a small dark object at the same distance can return very different signals.

## Compare the published specifications

| Parameter | [TS1224 2000 m module](https://lasersensor.net/en/product/ts1224-2000m-tof-laser-distance-sensor/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=long_range_laser_rangefinder) | [PTFG 3000 m module](https://lasersensor.net/en/product/ptfg-laser-rangefinder-module-arduino/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=long_range_laser_rangefinder) |
|---|---|---|
| Listed range | 3–2,000 m at 70% reflectivity | 5–3,000 m |
| Published accuracy | ±1 m | ±1 m |
| Resolution | 0.1 m | 0.1 m |
| Wavelength | 905 nm | 905 nm |
| Approximate dimensions | 26 × 24.6 × 11.4 mm | 92 × 54 × 33 mm |

The TS1224 listing specifies a reflectivity condition. Ask for the equivalent PTFG test conditions before comparing maximum distances. A 0.1 m output step can coexist with ±1 m absolute accuracy.

## Plan a field trial

1. Define the smallest target, its material and its expected angle. Obtain reflectance near 905 nm if available.
2. Select known reference distances near the minimum, near normal operation and near the required limit. Use a reference with smaller uncertainty than the acceptance tolerance.
3. Record target dimensions, background, visibility and sun direction. Test through the intended protective window as well as without it.
4. At each station record attempts, valid returns, signed errors and longest interval without a valid reading. Identify readings that correspond to the background.
5. Repeat at the same stations under the most demanding expected conditions.

## Decide whether the module fits

Set limits before testing. A project requiring ±0.2 m absolute accuracy cannot be qualified from either published ±1 m figure alone. If the near target is 4 m away, the PTFG minimum range also rules out that part of the operating envelope.

See the [documentation index](Product-Datasheets.md) for revision checks.

[Back to the repository overview](../README.md)
