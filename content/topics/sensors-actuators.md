---
id: sensors-actuators
title: Sensors and actuators
domain: Mechatronics
status: outline
blurb: Matching transducers and actuators to physical ranges, interfaces, and control
  objectives.
tags:
- sensors
- actuators
methodologies:
- constitutive-relations
- circuit-analysis
requires:
- mechatronics-overview
- ohms-law
citations:
- cite.mechatronics-microchip-sensor-acquisition
equations:
- eq.mechatronics.sensor_gain
- eq.mechatronics.motor_torque
- eq.mechatronics.sensor_sensitivity
- eq.mechatronics.adc_resolution
- eq.mechatronics.back_emf
- eq.mechatronics.encoder_resolution
- eq.mechatronics.gear_ratio
- eq.mechatronics.stepper_angle
---

# Sensors and actuators

Sensors and actuators connect a controller to the physical world. A sensor maps a physical quantity into an electrical or digital signal; an actuator converts a command and supplied energy into force, motion, heat, or flow. Neither is an ideal wire: range, bandwidth, noise, nonlinearities, loading, calibration, and failure behavior affect the system response. See [mechatronics](topic.html?id=mechatronics-overview) for their place in an integrated design.

## Choosing a sensor

Begin with the quantity and range to be measured, then ask about required resolution, response time, accuracy, environment, mounting, and power. An analog sensor may produce a voltage or current that must be conditioned and converted; a digital sensor may still have internal sampling delay, quantization, or protocol constraints. Calibration relates output to the measurand over a stated interval, while uncertainty describes how well that mapping is known. A nominal bit depth alone does not specify measurement accuracy.

For example, a temperature sensor connected to a microcontroller must have an output compatible with the analog input range. If the sensor’s output exceeds the input limits, it may require attenuation or another interface; if the signal is small, noise and reference stability may dominate the effective resolution. Microchip’s AN3521 discusses analog sensor measurement and acquisition in an MCU context (`cite.mechatronics-microchip-sensor-acquisition`).

## Choosing an actuator

An actuator must match the required output and duty: force or torque, speed, travel, resolution, response time, and thermal conditions. Its driver must supply the required energy and accommodate the device’s electrical characteristics. Motors, solenoids, piezo devices, and valves have different operating principles and limits. Real actuators can saturate, exhibit backlash or dead zone, and heat under sustained load; the controller must be designed with these effects in mind.

A position-feedback system illustrates the coupling: the sensor reports motion, a controller compares that reading with a target, and the actuator changes the plant. If the sensor is mounted before a compliant transmission, its reading may not equal the load’s position. An apparently adequate motor can also fail to meet the motion profile if its torque falls at the requested speed.

## Limits and next steps

Sensor and actuator specifications are conditional on installation, calibration, supply, temperature, and load. A datasheet value is not a complete uncertainty budget or proof of closed-loop performance. Test the complete signal path, include safe behavior for out-of-range readings and actuator faults, and consult [embedded control loops](topic.html?id=embedded-control-loops) when sampling and timing govern performance.
