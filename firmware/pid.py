class PID:
    def __init__(self, kp):
        self.kp = kp

    def update(self, setpoint, measured):
        error = setpoint - measured
        return self.kp * error
    