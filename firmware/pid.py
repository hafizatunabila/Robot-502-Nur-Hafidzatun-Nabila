class PID:
    def __init__(self, kp, ki, kd, integral_limit=50.0):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.integral_limit = integral_limit
        self.integral = 0.0
        self.prev_error = 0.0

    def update(self, setpoint, measured, dt):
        error = setpoint - measured
        self.integral += error * dt
        # anti-windup: batasi nilai integral
        self.integral = max(-self.integral_limit, min(self.integral_limit, self.integral))
        derivative = (error - self.prev_error) / dt
        self.prev_error = error
        return self.kp * error + self.ki * self.integral + self.kd * derivative


if __name__ == "__main__":
    pid = PID(kp=1.2, ki=0.4, kd=0.05)
    posisi = 0.0
    target = 100.0
    for langkah in range(10):
        output = pid.update(target, posisi, dt=0.1)
        posisi += output * 0.1
        print(f"langkah {langkah}: posisi = {posisi:.2f}")