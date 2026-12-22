# Water Tank Level Control Using PID Controller

## 1. Project Overview

This project implements a water tank level control system using Python and PID control.

The objective is to maintain the water level at a desired reference value by regulating the control input through a PID controller.

The project demonstrates closed-loop control system simulation and performance analysis using Python scientific computing libraries.

## 2. System Description

The water tank level is regulated using feedback control.

The controller continuously compares the desired water level (setpoint) with the measured water level and generates a control signal to minimise the error.

The PID controller consists of:

- Proportional control (P)
- Integral control (I)
- Derivative control (D)

The PID control law is:

u(t) = Kp e(t) + Ki ∫e(t)dt + Kd de(t)/dt

A derivative filter is included to improve the practical behaviour of the derivative action.

## 3. Controller Parameters

| Parameter | Value |
|---|---:|
| Proportional gain (Kp) | 2.0 |
| Integral gain (Ki) | 1.0 |
| Derivative gain (Kd) | 0.5 |
| Derivative filter (N) | 10 |
| Desired water level | 1.0 m |

## 4. Simulation Results

| Performance Parameter | Result |
|---|---:|
| Final water level | 1.0000 m |
| Rise time (10–90%) | 1.492 s |
| Settling time (2%) | 2.543 s |
| Percentage overshoot | 0.526% |
| Steady-state error | 0.000000 m |

## 5. PID Controller Response

The following figure shows the simulated closed-loop water level response.

![Water Tank PID Response](Outputs/PID_Response.png)

The response indicates that the water level reaches the desired reference value with negligible overshoot and practically zero steady-state error.

## 6. Project Structure

```text
Water_Tank_Level_Control/
│
├── Codes/
│   └── water_tank_stage8.py
│
├── Documentation/
│   └── Water_Tank_Simulation_Results.txt
│
├── Outputs/
│   └── PID_Response.png
│
└── README.md
```

## 7. Technologies Used

- Python
- NumPy
- SciPy
- Matplotlib
- Control Systems Engineering

## 8. How to Run

1. Install Python.
2. Install the required libraries:

   pip install numpy scipy matplotlib

3. Open the Python file in PyCharm or another Python IDE.
4. Run `water_tank_stage8.py`.
5. Observe the simulation output and response graph.

## 9. Conclusion

The simulation demonstrates the application of PID feedback control for water tank level regulation.

The controller successfully tracks the desired water level with a rise time of 1.492 seconds, settling time of 2.543 seconds and very low percentage overshoot.

This project demonstrates the use of Python for control system modelling, simulation and performance evaluation.
