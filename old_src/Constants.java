package frc.robot;

import edu.wpi.first.math.geometry.Translation2d;
import edu.wpi.first.math.kinematics.SwerveDriveKinematics;

public final class Constants {
  public static final class DriveConstants {
    public static final double kMaxSpeedMetersPerSecond = 4.8;
    public static final double kMaxAngularSpeed = 2.0 * Math.PI;

    public static final double kTrackWidth = 0.6;
    public static final double kWheelBase = 0.6;

    public static final SwerveDriveKinematics kDriveKinematics =
        new SwerveDriveKinematics(
            new Translation2d(kWheelBase / 2.0, kTrackWidth / 2.0),
            new Translation2d(kWheelBase / 2.0, -kTrackWidth / 2.0),
            new Translation2d(-kWheelBase / 2.0, kTrackWidth / 2.0),
            new Translation2d(-kWheelBase / 2.0, -kTrackWidth / 2.0));

    public static final int kFrontLeftDrivingCanId = 21;
    public static final int kFrontLeftTurningCanId = 3;

    public static final int kFrontRightDrivingCanId = 6;
    public static final int kFrontRightTurningCanId = 4;

    public static final int kRearLeftDrivingCanId = 41;
    public static final int kRearLeftTurningCanId = 2;

    public static final int kRearRightDrivingCanId = 7;
    public static final int kRearRightTurningCanId = 1;

    public static final double kFrontLeftChassisAngularOffset = 0.0;
    public static final double kFrontRightChassisAngularOffset = 0.0;
    public static final double kBackLeftChassisAngularOffset = 0.0;
    public static final double kBackRightChassisAngularOffset = 0.0;
  }

  public static final class ModuleConstants {
    public static final double kWheelDiameterMeters = 0.1016;
    public static final double kWheelCircumferenceMeters = kWheelDiameterMeters * Math.PI;

    public static final double kDrivingMotorReduction = 3.75;
    public static final double kTurningMotorReduction = 9424.0 / 203.0;

    public static final boolean kDrivingMotorInverted = false;
    public static final boolean kTurningMotorInverted = false;
    public static final boolean kTurningEncoderInverted = false;

    public static final double kDrivingEncoderPositionFactor =
        kWheelCircumferenceMeters / kDrivingMotorReduction;
    public static final double kDrivingEncoderVelocityFactor =
        kDrivingEncoderPositionFactor / 60.0;

    public static final double kTurningEncoderPositionFactor = 2.0 * Math.PI;
    public static final double kTurningEncoderVelocityFactor =
        kTurningEncoderPositionFactor / 60.0;

    public static final double kDrivingP = 0.04;
    public static final double kDrivingI = 0.0;
    public static final double kDrivingD = 0.0;
    public static final double kDrivingFF = 1.0 / DriveConstants.kMaxSpeedMetersPerSecond;
    public static final double kDrivingMinOutput = -1.0;
    public static final double kDrivingMaxOutput = 1.0;

    public static final double kTurningP = 1.0;
    public static final double kTurningI = 0.0;
    public static final double kTurningD = 0.0;
    public static final double kTurningMinOutput = -1.0;
    public static final double kTurningMaxOutput = 1.0;
  }
}
