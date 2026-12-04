---
id: embedded-control-loops
title: Embedded control loops
domain: Mechatronics
status: outline
blurb: Implementing sampled feedback on embedded hardware with explicit timing and
  signal constraints.
tags:
- embedded
- digital-control
methodologies:
- feedback-control
- computational-workflow
requires:
- pid-control
- sensors-actuators
- python-basics
equations:
- eq.controls.pid_controller
- eq.controls.first_order_plant
- eq.mechatronics.motor_torque
- eq.mechatronics.pwm_duty
- eq.mechatronics.adc_resolution
- eq.controls.pid_parallel
- eq.mechatronics.encoder_resolution
- eq.mechatronics.servo_error
- eq.mechatronics.pwm_average
- eq.mechatronics.h_bridge_duty
concepts:
- concept.feedback_loop
citations:
- cite.mechatronics-microchip-sensor-acquisition
---

# Embedded control loops

An embedded controller measures a physical process, computes a command, and applies it through real hardware. Unlike an ideal continuous-time diagram, a microcontroller executes in finite time: sensor conversion, computation, communication, and actuator updates all consume time and may be affected by jitter, quantization, saturation, or missed deadlines. This topic builds on the [PID controller](topic.html?id=pid-control) and [sensors and actuators](topic.html?id=sensors-actuators).

## Sample, compute, update

A typical loop samples one or more signals, checks or filters them, computes a control action, and updates an output. The sample period determines how frequently new information enters the controller; the full timing budget must also include conversion, scheduling, calculation, and output transfer. A controller whose update occasionally arrives late is not behaving like a perfectly periodic controller, even if its average rate seems adequate.

For example, suppose a temperature control task is scheduled every 10 ms. If sensor conversion takes 1 ms and the control calculation and output update take 2 ms in the worst case, those steps use 3 ms of the interval, leaving nominal time for other work. This simple budget is only useful if interrupt handling, communication, worst-case execution time, and scheduling conflicts are also accounted for. A missed update, stale measurement, or incorrectly scaled ADC value can change system behavior even when the control law is mathematically sound.

## Design and implementation checks

Choose the sample rate in light of the plant dynamics and required response; a simple linear plant reference is `eq.controls.first_order_plant`, while faster sampling is not automatically better if sensor noise, actuator limits, or computational burden dominate. Specify units and numerical scaling at every interface. Bound outputs, handle sensor faults, and consider what the plant does during startup, reset, communication loss, or a processor fault. The PID record `eq.controls.pid_controller` is the governing relation; any discrete implementation must state how its integral and derivative terms are approximated and how saturation is handled.

Microchip’s sensor acquisition application note describes analog measurement and conversion issues that arise at the hardware boundary (`cite.mechatronics-microchip-sensor-acquisition`). Its device-specific details should not be generalized to every MCU.

## Limitations

Simulation can expose timing and control-design problems, but it cannot replace measurements on the target hardware. Verify the actual loop period and execution-time margin, inspect sensor and actuator behavior under realistic loads, and test safe responses to faults. This page is an introduction, not a safety certification method. For signal conversion see [sensors and actuators](topic.html?id=sensors-actuators); for the integrated physical system see [mechatronics](topic.html?id=mechatronics-overview).

