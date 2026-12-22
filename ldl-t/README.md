# Meskernel LDL-T laser distance sensor

Use this guide to choose an LDL-T interface, estimate how often a moving target needs to be measured, and check linear 4–20 mA scaling before configuring a PLC.

| Integration | Product and specifications | Check before ordering |
| --- | --- | --- |
| Microcontroller, PC or serial PLC | [LDL-T laser distance measuring sensor](https://lasersensor.net/en/product/ldl-t-laser-distance-measuring-sensor/?utm_source=github&utm_medium=referral&utm_campaign=ldlt_integration) | Specify TTL, RS232 or RS485 and request the matching protocol. |
| PLC current input | [LDL-T 4–20 mA analog laser distance sensor](https://lasersensor.net/en/product/analog-output-laser-distance-sensor-4-20ma/?utm_source=github&utm_medium=referral&utm_campaign=ldlt_integration) | Confirm the distances assigned to 4 mA and 20 mA, loop wiring and response time. |

The digital product page lists a 0.03–100 m range, typical accuracy of ±1 mm and a maximum measurement frequency of 100 Hz. Verify performance at your working distance, target reflectance and ambient light. These figures describe separate characteristics.

## Quick start

Use Python 3.9 or newer. No hardware or additional packages are required.

At 0.5 m/s, how fast must a sensor report to sample every 10 mm or less?

~~~sh
python ldlt.py rate 0.5 10 100
~~~

The minimum is 50 Hz. A sustained 100 Hz gives 5 mm of travel between readings. This spacing describes target motion along the belt. The sensor measures distance along its beam.

What distance does 12 mA represent if a PLC uses 0.2 m at 4 mA and 8.2 m at 20 mA?

~~~sh
python ldlt.py loop 12 0.2 8.2
~~~

The result is 4.2 m. These endpoints are illustrative. Replace them with your configured values.

## Technical notes

- [Serial integration and first measurement](docs/serial.md) covers interface selection, capture and troubleshooting.
- [PLC scaling and commissioning](docs/analog.md) includes a three-point check and reversed scaling.
- [Bench test log](bench.csv) records timing and distance errors. The file contains column headings only.

Run the offline checks with `python -m unittest -v`. The calculations do not communicate with a sensor. For hardware testing, obtain the pinout and protocol for the exact module revision.
