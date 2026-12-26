import math

class DriveConstants:

    """
    wheel canIDs
    basically where a wheel is plugged into PDH
    code will tell where to send power to move wheels
    
    """

    FRONT_LEFT_DRIVE_ID = 21
    FRONT_LEFT_TURN_ID = 3

    FRONT_RIGHT_DRIVE_ID = 6
    FRONT_RIGHT_TURN_ID = 4

    BACK_LEFT_DRIVE_ID = 41
    BACK_LEFT_TURN_ID = 2

    BACK_RIGHT_DRIVE_ID = 7
    BACK_RIGHT_TURN_ID = 1

    """

    chassis measurements 
    
    """

    WHEEL_BASE = 0.6604
    TRACK_WIDTH = 0.7493
    
    DRIVE_BASE_RADIUS = math.hypot(
        WHEEL_BASE / 2,
        TRACK_WIDTH / 2
    )

    MAX_LINEAR_SPEED = 4.8
    MAX_ANGULAR_SPEED = MAX_LINEAR_SPEED / DRIVE_BASE_RADIUS
    


class ModuleConstants:

    WHEEL_DIAMETER = 0.0762
    WHEEL_CIRCUMFRENCE = WHEEL_DIAMETER * math.pi

    T_GEAR_RATIO = 9424 / 203
    D_GEAR_RATIO = 3.75

    D_MOTOR_INVERTED = False
    T_MOTOR_INVERTED = False
    T_ENCODER_INVERTED = False

    D_ENCODER_POSITION_FACTOR = WHEEL_CIRCUMFRENCE / D_GEAR_RATIO
    D_ENCODER_VELOCITY_FACTOR = D_ENCODER_POSITION_FACTOR / 60
    T_ENCODER_POSITION_FACTOR = 2 * math.pi
    T_ENCODER_VELOCITY_FACTOR = T_ENCODER_POSITION_FACTOR / 60.0

    D_MOTOR_CURRENT_LIMIT = 50
    T_MOTOR_CURRENT_LIMIT = 20

    D_KP = 0.04
    D_KI = 0.0
    D_KD = 0.0
    D_KFF = 1 / DriveConstants.MAX_LINEAR_SPEED
    
    T_KP = 1.0
    T_KI = 0.0
    T_KD = 0.0

    D_MIN_OUTPUT = -1.0
    D_MAX_OUTPUT = 1.0
    T_MIN_OUTPUT = -1.0
    T_MAX_OUTPUT = 1.0


    

