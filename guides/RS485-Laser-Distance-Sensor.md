# RS485 laser distance sensor integration

Before choosing a PLC driver, identify the protocol supported by the ordered unit. RS485 defines the electrical interface. A controller configured for Modbus RTU also needs a compatible device protocol and register map.

## Choose the RS485 variant

| Product | What to verify |
|---|---|
| [LDL-T serial module](https://lasersensor.net/en/product/ldl-t-laser-distance-measuring-sensor/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=rs485_laser_distance_sensor) | Check whether the supplied assembly includes the RS485 transceiver. |
| [LDK-P4 industrial sensor](https://lasersensor.net/en/product/industrial-grade-laser-range-sensor/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=rs485_laser_distance_sensor) | Match the cable drawing and serial settings to the order code. |
| [LDJG-P4 green sensor](https://lasersensor.net/en/product/ldjg-p4-green-laser-distance-sensor-100m/?utm_source=github&utm_medium=referral&utm_campaign=sensor_guides&utm_content=rs485_laser_distance_sensor) | Confirm address support before sharing a bus. |

## Bring up one sensor

1. Obtain the connector drawing, supply limits, two-wire or four-wire mode and an example exchange for the exact revision.
2. With power removed, match the differential pair by polarity using both manuals. Follow the transceiver instructions for termination, bias and reference connections.
3. Connect a single device. Set the documented baud rate, parity, stop bits and address. Use the manufacturer's read-only measurement request or documented streaming mode.
4. Record the complete response in hex. Verify frame boundaries, integrity checks, status flags, units and byte order before importing the value into the PLC.
5. Compare readings at two known distances. Add devices individually only if the protocol supports unique addresses and controlled replies.

## Estimate bus capacity

For an illustrative 8N1 link, each byte occupies ten bit times. A 12-byte request and a 20-byte response take about 33.3 ms at 9,600 bit/s. Four sequential exchanges need at least 133 ms before sensor processing, turnaround and protocol gaps. These example frame lengths are hypothetical.

If the first reply byte is missing, check when the adapter releases the bus. If failures begin with a second unit, check duplicate addresses and unsolicited streaming.

Use the [serial bench checklist](../ldl-t/docs/serial.md) to record a baseline.

[Back to the repository overview](../README.md)
