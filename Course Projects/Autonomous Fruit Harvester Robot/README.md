# Fruit Harvester Robot

## Overview

This project was created at Worcester Polytechnic Institute for RBE1001: Introduction to Robotics with a 3-person team. The goal was to design, build, and program a robot that could travel through an orchard-based field, harvest fruit from different heights, and then discard the fruit on different sides of the field based on its color, using AprilTags.

The final robot had a four-wheel drivetrain, a 3D-printed hopper to harvest and store fruit, reflectance sensors, a vision camera, an inertial sensor, and bumper sensing.

My primary contributions were the robot's autonomous software, control system, and design. I wrote most, if not all, of the software behind this project, including calculations, PID tuning and control, swing-turn motion, and the state machine architecture.

**Course:** RBE1001 - Introduction to Robotics \
**Institution:** Worcester Polytechnic Institute \
**Project Date:** March 2026 – May 2026
<p align="center">
  <img src="images/finalRobot.jpg" width="550">
</p>

<p align="center"><em>Final autonomous fruit-harvesting robot.</em></p>

---

# Design Objectives

This project was designed to complete several major objectives.

- Navigate autonomously through a field
- Detect fruit, color and location through vision
- Harvest fruit from different heights
- Store fruit when traveling
- Travel to correct delivery location per color
- Follow field markings and avoid obstacles
- Climb a field ramp (32°)
- Perform all tasks autonomously in harvest-and-delivery cycle

To accomplish these objectives, our team needed to tightly integrate the robot's sensors, controls, mechanisms, and autonomous software so they worked together as one reliable system. We aimed for full autonomy with little to no dead reckoning.

---

# Mechanical Systems

The project evolved through several rounds of design planning and iteration. We started from the course base bot and built on it using our goals and what we learned in labs.

## Harvester Prototypes

We rapid-prototyped two harvesting mechanisms to prove each concept before committing to one.

**Chain Jail** wrapped an open chain under the fruit and tightened it with a sprocket, mounted on two racks (one driven, one passive).

<p align="center">
  <img src="images/chain-jail-prototype.jpg" width="400">
  <img src="images/chain-jail-lift.jpg" width="400">
</p>

**Basket** mounted to the end of the base bot's arm. The robot drives past the fruit, then backs up with the basket underneath so a plate knocks the fruit loose.

<p align="center">
  <img src="images/basket-sketch.jpg" width="400">
</p>

## Choosing a Design

We listed pros, cons, and possible changes for each prototype, rated each from 1 to 5 by impact, then added the pros and subtracted the cons. The basket scored higher thanks to its simplicity and functionality.

<p align="center">
  <img src="images/decision-matrix.jpg" width="500">
</p>

## Final Basket Design

The final design is a fully 3D-printed basket with an AI vision sensor on its front plate.

- A printed plate kept the fruit's magnet from attaching to the box.
- Small fruit fell out, so we added metal beams to each side of the top of the basket.
- The protruding beams then caught on trees, so we designed printed end caps.

<p align="center">
  <img src="images/cad-basket.png" width="32%">
  <img src="images/cad-plate.png" width="32%">
  <img src="images/cad-end-cap.jpg" width="32%">
</p>

<p align="center"><em>CAD models of the basket, plate, and end cap.</em></p>

<p align="center">
  <img src="images/robot-side.jpg" width="400">
  <img src="images/basket-extended.jpg" width="400">
</p>

## Drivetrain

The four-wheel drivetrain uses traction wheels on one axle and omni wheels on the other, with a 1:5 gear ratio that had more than enough torque for the ramp.

---

# Autonomous Software

The autonomous program joins separate behaviors (driving, fruit detection, harvesting, and delivery) into one continuous sequence, built around a state machine.

<!-- Add your states and what triggers each transition -->

- Climbing the ramp using the inertial sensor
- Recognizing fruit and docking to it with the AI vision sensor
- Harvesting, including from the tall tree
- Moving from one fruit to the next
- Following field lines
- Delivering fruit to its basket

<p align="center">
  <img src="images/planned-path.jpg" width="200">
</p>

<p align="center"><em>Our planned path through the field.</em></p>

## Motion Control

I used PID control and swing turns to move the robot.

<!-- Add which motions use PID, the sensor feedback for each, and how you tuned them -->

## Delivery

We planned to identify each basket by its AprilTag, but the camera couldn't reliably see the tags. The main autonomous routine instead matched each fruit to an ultrasonic rangefinder distance to estimate its basket's position. We wrote AprilTag code that worked, but it was not included in the main routine.

---

# Results and Future Improvements

The robot could harvest fruit, but not always consistently. Our next improvements would be:

- **Docking:** stay locked on the target fruit without being distracted by others.
- **Smoother approach:** reduce jitter when driving toward fruit or AprilTags.
- **Reverse line following:** improve accuracy and speed when backing along lines.
- **AprilTag delivery:** fix the camera issues and add the tag code to the main routine.
- **Drivetrain speed:** try a different ratio, such as 1:3.
- **Basket:** try other materials or flexible pieces at the front and backstop to secure falling fruit.

---

# Source Code

<!-- Add your code to the repo and link it here, e.g. [View the code](src/main.py) -->
