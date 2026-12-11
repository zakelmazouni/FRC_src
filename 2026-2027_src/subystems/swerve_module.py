from wpimath.kinematics import SwerveModuleState
import rev
from constants import DriveConstants, ModuleConstants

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


    def configure_drive_motor(self):

        config = rev.SparkFlexConfig()

        config.setIdleMode(rev.SparkBaseConfig.IdleMode.kBrake)
        config.smartCurrentLimit(ModuleConstants.D_MOTOR_CURRENT_LIMIT)
        config.inverted(False)

        config.encoder.positionConversionFactor(ModuleConstants.D_ENCODER_POSITION_FACTOR)
        config.encoder.velocityConversionFactor(ModuleConstants.D_ENCODER_VELOCITY_FACTOR)

        #eventually implement PID gains, possibly output range

        self.drive_motor.configure(

            config,
            rev.ResetMode.kResetSafeParameters,
            rev.PersistMode.kNoPersistParameters

        )

        config.closedLoop.setFeedBackSensor(

            rev.FeedbackSensor.kPrimaryEncoder

        )

        config.closedLoop.pid(ModuleConstants.D_KP, ModuleConstants.D_KI, ModuleConstants.D_KD)
        config.closedLoop.outputRange(ModuleConstants.D_MIN_OUTPUT, ModuleConstants.D_MAX_OUTPUT)


    def configure_turn_motor(self):
        pass

    def get_state(self) -> SwerveModuleState:
        pass

    def set_desired_state(self, desired_state: SwerveModuleState):
        pass