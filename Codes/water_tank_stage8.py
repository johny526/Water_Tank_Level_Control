
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# ------------------------------------------
# WATER TANK PID CONTROLLER
# ------------------------------------------

print("WATER TANK LEVEL CONTROL - PID CONTROLLER")
print("------------------------------------------")

# 1. Controller parameters

Kp = 2.0
Ki = 1.0
Kd = 0.5
N = 10.0

setpoint = 1.0

print("\nPID Controller Parameters")
print(f"Kp = {Kp}")
print(f"Ki = {Ki}")
print(f"Kd = {Kd}")
print(f"Derivative Filter N = {N}")

# 2. Plant transfer function
# Gp(s) = 2 / (2s + 1)

# 3. Closed-loop transfer function
# Gcl(s) = Numerator / Denominator

num = [
    2 * (Kp + Kd * N),
    2 * (Kp * N + Ki),
    2 * Ki * N
]

den = [
    2,
    2 * N + 1 + 2 * Kp + 2 * Kd * N,
    N + 2 * Kp * N + 2 * Ki,
    2 * Ki * N
]

pid_system = signal.TransferFunction(num, den)

print("\nClosed Loop Transfer Function:")
print(pid_system)

# 4. Time vector

t = np.linspace(0, 10, 10001)

# 5. Step response

t, y = signal.step(pid_system, T=t)

# 6. Performance calculations

# Final value from DC gain
final_level = num[-1] / den[-1]

# Steady-state error
steady_state_error = abs(setpoint - final_level)

# Rise time (10% to 90%)
t10 = t[np.where(y >= 0.1 * setpoint)[0][0]]
t90 = t[np.where(y >= 0.9 * setpoint)[0][0]]

rise_time = t90 - t10

# Percentage overshoot
overshoot = max(
    0,
    (np.max(y) - setpoint) / setpoint * 100
)

# Settling time (2% criterion)
upper_limit = 1.02 * setpoint
lower_limit = 0.98 * setpoint

outside = np.where(
    (y < lower_limit) | (y > upper_limit)
)[0]

if len(outside) > 0 and outside[-1] + 1 < len(t):
    settling_time = t[outside[-1] + 1]
else:
    settling_time = 0.0

# 7. Display results

print("\nPID CONTROLLER PERFORMANCE")
print("---------------------------")

print(f"Expected Final Level = {setpoint:.3f} m")
print(f"Final Water Level = {final_level:.4f} m")
print(f"Rise Time (10-90%) = {rise_time:.3f} s")
print(f"Settling Time (2%) = {settling_time:.3f} s")
print(f"Percentage Overshoot = {overshoot:.3f} %")
print(f"Steady State Error = {steady_state_error:.6f} m")

# 8. Plot response

plt.figure(figsize=(10, 6))

plt.plot(
    t, y,
    linewidth=2,
    label="PID Controlled Water Level"
)

plt.axhline(
    setpoint,
    color="red",
    linestyle="--",
    label="Desired Water Level"
)

plt.axhline(
    upper_limit,
    color="green",
    linestyle=":",
    label="2% Upper Limit"
)

plt.axhline(
    lower_limit,
    color="green",
    linestyle=":",
    label="2% Lower Limit"
)

plt.axvline(
    settling_time,
    color="purple",
    linestyle="-.",
    label="Settling Time"
)

plt.xlabel("Time (seconds)")
plt.ylabel("Water Level (m)")

plt.title("Water Tank Level Control - PID Controller")

plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
