# Differential Drive Robot

## Overview

This was the final project for ES3011: Control Engineering (B-term 2026) at Worcester Polytechnic Institute, with a 3 person team. We assembled and programmed a differential-drive robot to smoothly follow a simple trajectory with minimal error while carrying a single vertical stack of wooden blocks.

We wrote two versions of the routine, one using **position control** and one using **velocity control**, and compared how they performed.

**Course:** ES3011 - Control Engineering \
**Institution:** Worcester Polytechnic Institute \
**Project Date:** October 2026 – December 2026
<p align="center">
  <img src="" width="550">
</p>

<p align="center"><em>Our robot.</em></p>

---

## Objectives

- Drive 1 m forward, turn 180°, and return to the starting position
- Travel as fast as possible without significant deviation from the path
- Tune the PID controllers to minimize overshoot and steady-state error
- Carry as many 5 cm wooden cube blocks as possible in one stack
- Minimize completion time and final position error
- Modify the robot to improve function, appearance, or usability

---

## Hardware

- **Controller:** Elegoo Uno R3 with an Arduino shield
- **Motors:** two SmartMotors, daisy-chained and addressed over I2C
- **Drive:** two 70 mm Pololu wheels and a steel caster wheel
- **Power:** 7.4 V, 2000 mAh battery
- **Structure:** chassis and block platform

---

## Process

### Position Control

We converted the target distance into a wheel angle and commanded each motor to it using its own position PID controller. Even with the same target, the motors behaved differently and the robot drifted, so we tuned each one separately:

| Gain | Left motor | Right motor |
|---|---|---|
| kP | 0.0475 | 0.0500 |
| kI | 0.0049 | 0.0065 |
| kD | 0.0008 | 0.0003 |

**Heading correction:** if the wheel positions differed by more than 100°, both motors were commanded to a shared point 200° past the leading wheel. The program waited until both were within 30° of it before continuing.

**Turning:** we switched to a separate set of gains (kP = 0.3, kI = 0.07, kD = 0) for the 180° turn, then restored the driving gains. For the return trip, we shortened the left and right targets by the equivalent of 50° and 25° of wheel rotation to adjust the finish.

Adding blocks changed the robot's behavior. Using our no-block tuning, position control could not accurately follow a straight path.

### Velocity Control

With velocity control, we tracked distance by adding up velocity × time every loop. Keeping the wheel velocities matched held the heading much more consistently. We used the same method on each wheel to complete the 180° turn, then re-homed and drove the meter back.

A PI controller was enough at low speeds. At higher speeds, the sudden starts and stops threatened the block stack, so we added **quasi-trapezoidal profiling**:

- Ramp up over the first 1000 ms
- Hold the target speed
- Ramp down over the last 15% of the distance
- Keep a small minimum speed so the robot still reaches the end

Following this ramp required a PID controller with a fairly large integral term and a derivative term.

---

## Calculations

Our wheel diameter *D* was 0.070 m and the track width *W* in our position control code was 0.12 m (measured at about 0.116 m).

**Wheel angle to drive a distance of** *d* = 1 m:

$$\theta = \frac{d}{\pi D} \times 360^\circ = \frac{1}{\pi (0.070)} \times 360^\circ \approx 1637^\circ$$

This is about 4.55 wheel rotations.

**Wheel angle for a 180° turn in place**, with the wheels turning in opposite directions:

$$\theta_{turn} = \frac{W}{2D}
