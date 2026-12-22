Meskernel TS1224 rangefinder evaluation
=======================================

.. warning::

   Vendor evaluation draft. ArduPilot compatibility has not been demonstrated.
   No flight configuration or wiring has been validated. Use this checklist
   for bench evaluation only.

Scope
-----

The `TS1224 2000 m laser rangefinder <https://lasersensor.net/en/product/ts1224-2000m-tof-laser-distance-sensor/>`__
is a 905 nm pulsed module. Its product page lists a UART interface at
115200 bit/s by default. A matching baud rate alone cannot establish
that a flight controller understands the module's messages.

Identify the module
-------------------

Record the full order code, hardware revision and firmware version.
Use the Technical Specifications table on the linked product page
for the 2000 m variant. The listed values are manufacturer specifications.

* Range at 70% reflectivity is 3 to 2000 m, with a 3 m blind zone.
* The listed absolute accuracy is ±1 m and the resolution is 0.1 m.
* The maximum single measurement time is approximately one second.
  Measure continuous output timing separately.
* Confirm supply limits, logic levels, connector orientation and current
  demand before wiring. Record a known-good exchange using the vendor
  test utility. Include a valid reading, a no-return response and units.
* Identify the exact ArduPilot release and backend that decode this
  exchange. If translation is needed, document the translator and its
  version separately from the module.

Check a proposed MAVLink interface
----------------------------------

These checks apply only to a proposed bridge using
`DISTANCE_SENSOR <https://mavlink.io/en/messages/common.html#DISTANCE_SENSOR>`__.
Native MAVLink output from the TS1224 has not been established.

* **Distance encoding.** The maximum and current distance fields use
  unsigned 16-bit centimetres. The largest representable value is
  65535 cm (655.35 m). A 2000 m reading would require 200000 cm.
  Never wrap, clip or relabel such a reading as valid. Test how the
  bridge flags unsupported distances and how the receiver handles them.
* **Timing.** The reviewed `MAVLink backend header <https://github.com/ArduPilot/ardupilot/blob/1f8b59ae9aeab615c82e8e3aeec49f348ceced1b/libraries/AP_RangeFinder/AP_RangeFinder_MAVLink.h>`__
  defines a 500 ms timeout. If valid readings arrive one second
  apart, the timeout can expire before the next reading. The single-shot
  timing specification does not establish the continuous update rate.
  Verify the target firmware and measure actual intervals. Do not
  replay old samples to conceal missing measurements.

Bench evidence for a setup guide
--------------------------------

Use a stationary, disarmed controller with propulsion disconnected.
Save the board model, firmware build, interface configuration and
time-aligned sensor and controller logs for each test.

.. list-table:: Evidence checklist
   :header-rows: 1
   :widths: 30 70

   * - Test
     - Evidence to retain
   * - Known distances
     - Compare raw frames, decoded metres and logged readings at three measured positions.
   * - Target loss
     - Remove the target and record invalid status, elapsed time to data loss and recovery.
   * - Stream interruption
     - Stop updates and verify that a stale value cannot appear as a fresh measurement.
   * - Encoding boundary
     - Use simulated inputs below, at and above 655.35 m and check for false near readings.
   * - Timing
     - Log the longest gap between fresh valid samples for each mode and target surface.

Before proposing a supported-device page, attach a verified wiring
diagram, reproducible configuration, tested operating limits and a
log showing successful decoding and fault handling. Follow the
`ArduPilot rangefinder guidance <https://ardupilot.org/copter/docs/common-rangefinder-landingpage.html>`__
when reviewing the tested limits.
