# Scaling a 4–20 mA LDL-T on a PLC

Confirm that the ordered variant provides a linear current output. Record the distances D4 and D20 assigned to 4 and 20 mA. Use the same unit for both. Check whether the input supplies loop power, how the transmitter is powered and the allowable load in the revision-specific wiring diagram.

**Distance = D4 + (I_mA − 4) × (D20 − D4) / 16**

If the PLC reports raw counts, substitute the configured counts at 4 and 20 mA for the electrical endpoints. A channel already scaled in engineering units needs no second conversion.

| Input | Example A, 0.2 to 8.2 m | Example B, 8.2 to 0.2 m |
| --- | ---: | ---: |
| 4 mA | 0.2 m | 8.2 m |
| 12 mA | 4.2 m | 4.2 m |
| 20 mA | 8.2 m | 0.2 m |

These examples illustrate scaling directions. Check which settings your unit supports.

## Commissioning checks

1. Check the PLC channel at the two endpoints and midpoint with a compatible current source under controlled test conditions. A midpoint alone cannot reveal a reversed span.
2. Connect the sensor per its wiring diagram. Compare the PLC result with known target distances near both ends and the middle of the configured range.
3. Record out-of-span signals and channel diagnostics separately. The example program rejects currents outside 4–20 mA. Consult the device manual for actual fault behavior.
4. Verify update timing with the PLC filter enabled. The sensor measurement rate, analog response and PLC scan cycle can differ.
