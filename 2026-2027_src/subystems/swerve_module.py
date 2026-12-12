from wpimath.kinematics import SwerveModuleState
from wpimath.geometry import Rotation2D
from constants import DriveConstants, ModuleConstants
import rev, math

class SwerveModule:

    def __init__(self, drive_id: int, turn_id: int, angular_offset: float):

        self.drive_motor = rev.SparkFlex(

            drive_id, rev.SparkLowLevel.MotorType.kBrushless

        )

        self.turn_motor = rev.SparkMax(

            turn_id, rev.SparkLowLevel.MotorType.kBrushless

        )

        self.drive_encoder = self.drive_motor.getEncoder()
        self.turn_encoder = self.turn_motor.getAbsoluteEncoder()
        self.angular_offset = angular_offset #implement!

        self.drive_controller = self.drive_motor.getClosedLoopController()
        self.turn_controller = self.turn_motor.getClosedLoopController()

        self.configure_drive_motor()
        self.configure_turn_motor()


    def configure_drive_motor(self):

        config = rev.SparkFlexConfig()

        config.setIdleMode(rev.SparkBaseConfig.IdleMode.kBrake)
        config.smartCurrentLimit(ModuleConstants.D_MOTOR_CURRENT_LIMIT)
        config.inverted(False)

        config.encoder.positionConversionFactor(ModuleConstants.D_ENCODER_POSITION_FACTOR)
        config.encoder.velocityConversionFactor(ModuleConstants.D_ENCODER_VELOCITY_FACTOR)

        config.closedLoop.setFeedbackSensor(

            rev.FeedbackSensor.kPrimaryEncoder

        )

        config.closedLoop.pid(ModuleConstants.D_KP, ModuleConstants.D_KI, ModuleConstants.D_KD)
        config.closedLoop.outputRange(ModuleConstants.D_MIN_OUTPUT, ModuleConstants.D_MAX_OUTPUT)

        self.drive_motor.configure(
        
            config,
            rev.ResetMode.kResetSafeParameters,
            rev.PersistMode.kNoPersistParameters
        
        )


    def configure_turn_motor(self):

        config = rev.SparkMaxConfig()

        config.setIdleMode(rev.SparkBaseConfig.IdleMode.kBrake)
        config.smartCurrentLimit(ModuleConstants.T_MOTOR_CURRENT_LIMIT)
        config.inverted(False)

        config.absoluteEncoder.positionConversionFactor(ModuleConstants.T_ENCODER_POSITION_FACTOR)
        config.absoluteEncoder.velocityConversionFactor(ModuleConstants.T_ENCODER_VELOCITY_FACTOR)

        config.closedLoop.setFeedbackSensor(

            rev.FeedbackSensor.kAbsoluteEncoder

        )

        config.closedLoop.positionWrappingEnabled(True)
        config.closedLoop.positionWrappingInputRange(0, 2 * math.pi)

        config.closedLoop.pid(ModuleConstants.T_KP, ModuleConstants.T_KI, ModuleConstants.T_KD)
        config.closedLoop.outputRange(ModuleConstants.T_MIN_OUTPUT, ModuleConstants.T_MAX_OUTPUT)

        self.turn_motor.configure(

            config,
            rev.ResetMode.kResetSafeParameters,
            rev.PersistMode.kNoPersistParameters
            
        )


    def get_state(self) -> SwerveModuleState:

        speed = self.drive_encoder.getVelocity()
        angle = self.turn_encoder.getPosition()
        corrected_angle = (angle - self.angular_offset)

        return SwerveModuleState(speed, Rotation2D(corrected_angle))


    def set_desired_state(self, desired_state: SwerveModuleState):
        pass
