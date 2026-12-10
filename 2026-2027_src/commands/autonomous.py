import commands2

class AutonomousCommand(commands2.Command):

    def __init__(self, drivetrain):

        super().__init__()
        self.drivetrain = drivetrain
        self.addRequirements(drivetrain)
        #code here

        

    def initialize(self):

        pass

    def execute():

        pass

    def isFinished():

        pass

    def end():

        pass

    
