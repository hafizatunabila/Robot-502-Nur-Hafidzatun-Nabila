from pid import PID


def test_proporsional():
    pid = PID(kp=2.0, ki=0.0, kd=0.0)
    assert pid.update(10.0, 0.0, 0.1) == 20.0


def test_anti_windup():
    pid = PID(kp=0.0, ki=1.0, kd=0.0, integral_limit=5.0)
    for _ in range(100):
        pid.update(100.0, 0.0, 0.1)
    assert pid.integral == 5.0