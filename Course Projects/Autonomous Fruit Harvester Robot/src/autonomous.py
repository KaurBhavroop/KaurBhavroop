#region VEXcode Generated Robot Configuration
from vex import *
import urandom
import math

# Brain should be defined by default
brain=Brain()

# Robot configuration code
vibe_control = Inertial(Ports.PORT3)
right_motor = Motor(Ports.PORT1, GearSetting.RATIO_18_1, False)
left_motor = Motor(Ports.PORT2, GearSetting.RATIO_18_1, True)
line_left = Line(brain.three_wire_port.h)
line_right = Line(brain.three_wire_port.a)
army_ranger = Sonar(brain.three_wire_port.e)
arm = Motor(Ports.PORT7, GearSetting.RATIO_18_1, True)
# AI Vision Color Descriptions
ai__Grape = Colordesc(1, 127, 103, 176, 40, 0.2)
ai__Lime = Colordesc(2, 108, 255, 207, 10, 0.2)
ai__Orang = Colordesc(3, 205, 86, 59, 11, 0.34)
ai__Orange = Colordesc(4, 171, 65, 44, 6, 0.86)
# AI Vision Code Descriptions
ai = AiVision(Ports.PORT15, ai__Grape, ai__Lime, ai__Orang, ai__Orange, AiVision.ALL_TAGS)


# wait for rotation sensor to fully initialize
wait(30, MSEC)


# Make random actually random
def initializeRandomSeed():
    wait(100, MSEC)
    random = brain.battery.voltage(MV) + brain.battery.current(CurrentUnits.AMP) * 100 + brain.timer.system_high_res()
    urandom.seed(int(random))
      
# Set random seed 
initializeRandomSeed()


def play_vexcode_sound(sound_name):
    # Helper to make playing sounds from the V5 in VEXcode easier and
    # keeps the code cleaner by making it clear what is happening.
    print("VEXPlaySound:" + sound_name)
    wait(5, MSEC)

# add a small delay to make sure we don't print in the middle of the REPL header
wait(200, MSEC)
# clear the console to make sure we don't have the REPL in the console
print("\033[2J")

#endregion VEXcode Generated Robot Configuration

# ------------------------------------------
# 
# Project:      VEXcode Project
#	Author:       Group 8 D26
#	Created:      April 20, 2026
# Last Edited:  April 28, 2026
#	Description:  RBE1001 Auto Code
# 
# ------------------------------------------

# Library imports
from vex import *
IDLE = 0
RAMP_DRIVE = 1
SEARCHING = 2
APPROACHING = 3
HARVESTING = 4
AVOID_DANGER = 5
FIND_WALL = 6
PANIC = 7
DELIVERING = 8
FIND_LINE = 9
LINE_FOLLOWING = 10
DEPOSIT_RESET = 11
FRUIT_NAVIGATION = 12
AUTO_RESET = 20
DEBUG = -500

TYPE_FRUIT = "orange" #varied

def get_range():
    return army_ranger.distance(MM)
def get_roll():
    return vibe_control.orientation(OrientationType.ROLL,DEGREES)

def get_vibe():
    return vibe_control.rotation(DEGREES)

def arm_rest():
    arm.spin_to_position(690, DEGREES)

def arm_deposit():
    arm.spin_to_position(840, DEGREES)

def line_track():
    THRESHOLD = 80
    BASE_SPEED = 65
    CORRECTION_SPEED = 15

    left = line_left.reflectivity(PERCENT)
    right = line_right.reflectivity(PERCENT)
        
    if left > THRESHOLD:
        left_motor.spin(FORWARD, CORRECTION_SPEED, PERCENT)
        right_motor.spin(FORWARD, BASE_SPEED, PERCENT)

    elif right > THRESHOLD:
        left_motor.spin(FORWARD, BASE_SPEED, PERCENT)
        right_motor.spin(FORWARD, CORRECTION_SPEED, PERCENT)

    elif left > THRESHOLD and right > THRESHOLD:
        right_motor.spin(FORWARD)
        left_motor.spin(FORWARD)
        
    else:
        left_motor.spin(FORWARD, BASE_SPEED, PERCENT)
        right_motor.spin(FORWARD, BASE_SPEED, PERCENT)

    wait(10, MSEC)

def __init__(self, distance, heading):
        # initialize everything, set 0s
        timer.clear()
        # set gain constants
        self.kP, self.kI, self.kD = 5, 0.03, 85 #31.425
        self.kP_steer = 0.1
        self.slewRate = 0.05
        self.heading = heading
        
        # reset motors
        left_motor_1.set_position(0, DEGREES)
        left_motor_2.set_position(0, DEGREES)
        right_motor_1.set_position(0, DEGREES)
        right_motor_2.set_position(0, DEGREES)

        # convert distance in cm to degrees to be rotated
        motor_rotations = (distance / CIRCUMFERENCE) * GEAR_RATIO
        self.desiredDistance = motor_rotations * 360
        
        # set initial values for each of the terms
        self.currentHeading = imu.rotation(DEGREES)
        self.fruitError = 0
        self.error = 0
        self.integral = 0
        self.derivative = 0
        self.prevError = 0
        self.motorPower = 0
        self.prevMotorPower = 0
        self.completed = False

def up_da_ramp():
    vibe_control.calibrate()
    get_roll
    while vibe_control.is_calibrating():
        wait(50, MSEC)
    while (get_roll() < 20):
        line_track()
    while (get_roll() > 1):
        line_track()
    for i in range (25):
        line_track()
        wait(100,MSEC)
        i += 1
    right_motor.stop()
    left_motor.stop()

def turn_left():
    brain.screen.print("left")
    brain.screen.next_row()
    vibe_control.calibrate()
    while vibe_control.is_calibrating():
        wait(50, MSEC)
    vibe_control.set_rotation(0, DEGREES)
    while (vibe_control.rotation(DEGREES) >= -90):
        left_motor.spin(REVERSE)
        right_motor.spin(FORWARD)
    right_motor.stop()
    left_motor.stop()

def turn_right():
    brain.screen.print("right")
    brain.screen.next_row()
    vibe_control.calibrate()
    while vibe_control.is_calibrating():
        wait(50, MSEC)
    vibe_control.set_rotation(0, DEGREES)
    while (vibe_control.rotation(DEGREES) <= 90):
        left_motor.spin(FORWARD)
        right_motor.spin(REVERSE) 
    right_motor.stop()
    left_motor.stop()

def docking():
    global TYPE_FRUIT
    orange = ai.take_snapshot(ai__Orange)
    grape = ai.take_snapshot(ai__Grape)
    lime = ai.take_snapshot(ai__Lime)
    if orange[0].score >= 90: 
        side = orange[0].centerX
        TYPE_FRUIT = "orange"
    elif grape[0].score >= 90:
        side = grape[0].centerX
        TYPE_FRUIT = "grape"
    elif lime[0].score >= 90:
        side = lime[0].centerX
        TYPE_FRUIT = "lime"
    else:
        side = 160

    THRESHOLD = 160
    BASE_SPEED = 40
    CORRECTION_SPEED = 0.5

    if side > THRESHOLD:
        
        left_motor.spin(REVERSE, CORRECTION_SPEED, PERCENT)
        right_motor.spin(REVERSE, BASE_SPEED, PERCENT)
        
 
    elif side < THRESHOLD:
        left_motor.spin(REVERSE, BASE_SPEED, PERCENT)
        right_motor.spin(REVERSE, CORRECTION_SPEED, PERCENT)
        
    else:
        left_motor.spin(REVERSE, BASE_SPEED, PERCENT)
        right_motor.spin(REVERSE, BASE_SPEED, PERCENT)
    
    wait(20, MSEC)

def get_ai_width():
    orange = ai.take_snapshot(ai__Orang)
    grape = ai.take_snapshot(ai__Grape)
    lime = ai.take_snapshot(ai__Lime)
    brain.screen.print(lime)
    brain.screen.next_row()
    if grape[0].score >= 100:
        return grape[0].width
        
    elif orange[0].score >= 100:
        return orange[0].width
        
    elif lime[0].score >= 100:
        return lime[0].width 
        
    else:
        side = 160
        return 0

def harvest_fruit():
    arm.spin_to_position(800, DEGREES) # push down so that they can go forward
    brain.screen.print("second position")

    left_motor.spin(REVERSE) # get under the fruit
    right_motor.spin(REVERSE)
    wait(2.9,SECONDS)
    right_motor.stop()
    left_motor.stop()

    arm.spin_to_position(670, DEGREES)
    
    left_motor.spin(FORWARD, 05.0,VOLT) # away from tree
    right_motor.spin(FORWARD,05.0,VOLT)
    wait(2,SECONDS)

def main(): # we can continue having this here
    
    up_da_ramp()
    turn_right()
    wait(1,SECONDS)
    
    arm_rest()
    brain.screen.print(get_ai_width)
    brain.screen.next_row()
    while (get_ai_width() < 225 and get_ai_width() > 10):
        docking()

    brain.screen.print("we outtie")
    brain.screen.next_row()
    right_motor.stop()
    left_motor.stop()
    wait(1,SECONDS)
    brain.screen.print("we harvest")
    brain.screen.next_row()
    harvest_fruit()

    while (get_range() > 100): 
        left_motor.spin(FORWARD, 05.0,VOLT) # away from tree
        right_motor.spin(FORWARD,05.0,VOLT)
    right_motor.stop()
    left_motor.stop()
def path():
    turn_left()
    arm_rest()
    while (get_ai_width() < 225 and get_ai_width() > 10):
        docking()
    right_motor.stop()
    left_motor.stop()

    harvest_fruit()
    x=0
    while (x<3):
        if get_roll() < -100:
            left_motor.spin(FORWARD, 05.0,VOLT)
            right_motor.spin(FORWARD,06.0,VOLT)

        if get_roll() > -80:
            left_motor.spin(FORWARD, 06.0, VOLT)
            right_motor.spin(FORWARD, 05.0, VOLT)
            brain
        wait(1,SECONDS)
        x=x+1
        
    deposit_1()
    
    right_motor.stop()
    left_motor.stop()

def april():
    global TYPE_FRUIT
    ai_objects = ai.take_snapshot(AiVision.ALL_TAGS)
    THRESHOLD = 133
    BASE_SPEED = 40
    CORRECTION_SPEED = 0.5
    side = ai_objects[0].centerX
    if side > THRESHOLD:
        left_motor.spin_for(REVERSE, CORRECTION_SPEED, PERCENT)
        right_motor.spin_for(REVERSE, BASE_SPEED, PERCENT)
        
 
    elif side < THRESHOLD:
        left_motor.spin_for(REVERSE, BASE_SPEED, PERCENT)
        right_motor.spin_for(REVERSE, CORRECTION_SPEED, PERCENT)
        
    else:
        left_motor.spin_for(REVERSE, BASE_SPEED, PERCENT)
        right_motor.spin_for(REVERSE, BASE_SPEED, PERCENT)
    
    wait(20, MSEC)

def deposit_1():
    global TYPE_FRUIT 
    global box_distance
    if TYPE_FRUIT == "orange":
        box_distance = 1884
        brain.screen.print("we going to orange")

    if TYPE_FRUIT == "lime":
        box_distance = 800
        brain.screen.print("we going to lime")

    if TYPE_FRUIT == "grape":
        box_distance = 400
        brain.screen.print("we going to grape")

    while (get_range() < box_distance):
        brain.screen.print(get_range())
        brain.screen.next_row()
        while get_roll() != -90:
            april()
        right_motor.spin(REVERSE)
        left_motor.spin(REVERSE)
    right_motor.stop()
    left_motor.stop()
    turn_right()
    ai_objects = ai.take_snapshot(AiVision.ALL_TAGS)
    ai_objects[0].id == whats_that_pokemon()   #taking out the if becuse we dont have corrent measurements 
    brain.screen.print("see")                   #will take out and put in later
    brain.screen.next_row()
    left_motor.spin(REVERSE)
    right_motor.spin(REVERSE)
    wait(1,SECONDS)
    right_motor.stop()
    left_motor.stop()
        
    arm_deposit()


def whats_that_pokemon():
    if (TYPE_FRUIT == "orange"):
        return 20
    elif(TYPE_FRUIT == "grape"):
        return 23
    elif (TYPE_FRUIT == "lime"):
        return 22
    else:
        return 0 

def realign():
    while line_left.reflectivity(PERCENT) < 30 and line_right.reflectivity(PERCENT) < 30:
        left_motor.spin(FORWARD)
        right_motor.spin(FORWARD)

    right_motor.stop()
    left_motor.stop()


path()
