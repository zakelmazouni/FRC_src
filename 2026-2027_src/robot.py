import wpilib
import commands2
from robotcontainer import RobotContainer

class MyRobot(commands2.TimedCommandRobot):

    def robotInit(self):

        print("!")
        self.robot_container = RobotContainer()
        self.autonomous_command = None
        
        pass

    def teleopInit(self):
        print("T")

    def disabledInit(self):
    
        print("X")

