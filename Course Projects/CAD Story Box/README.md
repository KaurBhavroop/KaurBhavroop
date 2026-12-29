# CAD Story Box

## Overview

This project was created at Worcester Polytechnic Institute for ES1310 - Introduction to Computer Aided Design (CAD) with a 3 person
team. The goal was to design and prototype a story box that uses a single external hand crank to animate a scene
highlighting one of the following areas:

• What engineering means to you
• The impacts you want to make on the world as an engineer
• Your favorite historical engineer/innovator
• Your inspiration for becoming an engineer

At the end of the term, we ended with a fully modeled mockup of the desgin with motors and a physically working box that moved
all the pieces together when cranked. For this assignment, we used Fusion360. 

My primary contributions were designing the crank slider, implimenting the overal story with mechanisms, and modeling these subparts
in CAD. As we worked in a group of 3, we were closly working with each other and assisting each other in our designs. 

**Course:** ES1310 - Introduction to Computer Aided Design \
**Institution:** Worcester Polytechnic Institute \
**Project Date:** January 2026 – March 2026


add image here
---

# Design Objectives

This ES1310 term project involved designing and prototyping a story box, where a single external hand crank animates a scene 
connected to engineering. The project had several major objectives:

- Design a scene that tells a story about engineering
- Animate the scene using one external hand crank
- Highlight each team member's personal connection to the theme
- Model a required mechanical subassembly, along with custom parts, in CAD
- Develop the concept through a storyboard and low-fidelity prototype
- Combine each member's subassembly into one final assembly
- Create an ANSI standard drawing
- Present the final design as a physical prototype or CAD video

---

# Design Process

My group and I had 3 different majors: Robotics Engineering, Fire Protection Engineering, and Mechanical Engineering. 


<p align="center">
  <img src="images/story1.jpg" width="400">
</p>
Together, we decided to tell a story of a robot who was extinguishing a fire and there was smoke coming out from the
top. The robot represented the robotics and mechanical, and the act of extinguishing showcased protection from fire and
how to be same around the fire. 


<p align="center">
  <img src="images/story2.jpg" width="400">
  <img src="images/story3.jpg" width="400">
</p>

Here, the robot looks at the fire and sees that theres no one to put it out, so the robot will slide forward, mechanicallly 
using the **crank slide** to showcase that movement. Next to the robot water is moving rotationally to indicate the water power
from the robot, mechanically done with **bevel gears **. 

<p align="center">
  <img src="images/story5.jpg" width="400">
  <img src="images/story6.jpg" width="400">
</p>
**
On the otherside of the box, the **cam box** mimics the fire in its movement of up and down, and the smoke is arising from the 
smoke, moving from a **pulley system** that is behind the cam box.**
---
## Modeling the Story 

# Crank Slider Subassembly

The crank slider turns the rotation of the hand crank into back-and-forth motion to move a robot through the scene. The crank spins 
an off-center pin, and a connecting rod links that pin to a guided slider carrying the robot.

The lengths have to be accurate. The crank radius and rod length set how far the robot travels and where it stops, and the wrong 
lengths can cause the mechanism to lock or hit the frame. The crank supports (1.09 in) also sit 0.30 in higher than the slider guides 
(0.79 in), making this an offset crank slider.

I modeled the base in CAD and documented it in a dimensioned drawing. It is 6.78 in long with 0.10 in walls and 0.27 in holes, which need
to stay aligned so the slider doesn't bind.

<p align="center">
    <img src="images/basedrawing.jpg" width="400">

</p>

<p align="center"><em>Crank slider base drawing.</em></p>

----

# Putting the Mechanisms Together

After we each designed our individual subassemblies, we exported our work from Fusion 360 as zip files, imported them into one shared 
design, and fit them all inside the story box. This was the stage where separate mechanisms had to become one working system.

We then added gears around the story box to connect the subassemblies, so that turning a single hand crank drives every mechanism at
the same time. The gears carry the crank's rotation to each part of the box, where each subassembly turns it into its own type of motion:

- **Bevel gears** transfer rotation between shafts that sit at an angle to each other.
- **Crank slider** turns rotation into straight back-and-forth motion, moving the robot through the scene.
- **Cam** uses the shape of a rotating profile to push a follower up and down.
- **Pulley system** uses a belt to carry rotation from one shaft to another.

Bringing everything together meant each subassembly had to fit within the box, line up with its connecting gears and shafts, and have 
enough room to move without interfering with the others. The result is a single assembly where one input creates several coordinated motions.


<video src="path/to/video.mp4" width="320" height="240" controls></video>

----
## Engineering Takeaways

This project strengthened my understanding of how to model gears and moving mechanisms in CAD. Designing parts that move meant thinking beyond their individual shapes to how they fit, connect, and work together. Seeing four subassemblies run from a single crank showed how much each part of a system depends on the others.

I came into the project with experience from FRC in high school and was able to build on that foundation with new skills. I have since carried this experience into making combat robots.

The project also gave me the chance to learn how to manufacture in a new space and to use CAD for storytelling. Instead of only asking whether a mechanism worked, I also had to consider how its motion could help depict a scene.

One of my biggest areas of growth was technical drawing. My drawings became much more professional as I learned to communicate a part's dimensions and features clearly, a skill I hadn't developed before this project.
