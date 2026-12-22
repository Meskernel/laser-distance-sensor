# First measurement with a serial LDL-T

## Match the hardware

Read the label and record the board revision. Obtain the connector drawing, supply requirements, logic levels and protocol for that revision before applying power.

| Port on the module | Host interface | Common mistake |
| --- | --- | --- |
| TTL UART | Compatible logic-level UART or USB–TTL adapter | Assuming the UART accepts a 5 V signal |
| RS232 | RS232 port or USB–RS232 adapter | Connecting RS232 directly to GPIO |
| RS485 | RS485 transceiver or USB–RS485 adapter | Assuming the device speaks Modbus because it uses RS485 |

For TTL, match sensor TX to host RX and sensor RX to host TX with a common reference after verifying levels. On an RS485 bus, match polarity using both device manuals and confirm the duplex mode. A USB adapter's supply pin may be unsuitable for powering the module.

## Capture a baseline

1. Secure the sensor and place a matte target perpendicular to the beam. Measure the reference distance from the documented sensor datum.
2. Set baud rate, parity, data bits and stop bits from the matching manual. Use the documented single-measurement command or vendor test utility.
3. Save the raw reply before converting units. Check frame length, status, payload byte order, scale and any integrity field specified in the protocol.
4. Log at least 100 consecutive replies in [bench.csv](../bench.csv). Use monotonic timestamps. Retain invalid frames with their status and leave the distance field empty.
5. Calculate signed error as measured distance minus reference distance. For valid readings, compare the largest time gap with the application's limit. At 0.5 m/s, a 30 ms gap leaves 15 mm between samples even if the average rate looks adequate.

## Troubleshooting

- **No bytes** — verify port selection, interface type, power, trigger mode and transmit direction.
- **Unreadable bytes** — check framing settings and inspect the raw reply in hexadecimal. Binary replies can look like corrupted text.
- **Stable but offset readings** — check units, reference datum and any configured offset before calibrating.
- **Occasional long gaps** — compare sensor timestamps, if available, with host arrival times to identify buffering. Repeat at the darkest target and highest ambient light expected in service.
