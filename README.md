<a href="https://blessedjegbefumwen.vercel.app/"><img src="assets/banner.svg" width="100%" alt="Blessed Jegbefumwen, control systems and AI engineer. I build controllers that learn, and test them until they fail."></a>

<p align="center">
  <a href="https://blessedjegbefumwen.vercel.app/"><img src="assets/button-portfolio.svg" height="36" alt="Open my portfolio"></a>&nbsp;
  <a href="https://www.linkedin.com/in/blessed-jegbefumwen"><img src="assets/button-linkedin.svg" height="36" alt="LinkedIn"></a>&nbsp;
  <a href="mailto:blessedefe4real@gmail.com"><img src="assets/button-email.svg" height="36" alt="Email blessedefe4real@gmail.com"></a>
</p>

## About

I'm a **control systems and AI engineer** in the UK, working on cars, robot arms and mobile robots. I start from a method engineers already trust, add learning where it helps, and compare the two on data neither was tuned on.

I also fix and extend the tools this field runs on, including Drake, Nav2 and acados.

- **Focus:** model predictive control, robot learning, fault detection, autonomous navigation
- **Now:** independent researcher
- **Interested in:** control, robotics and AI roles, and research collaborations

**[Drive the lead car on my portfolio](https://blessedjegbefumwen.vercel.app/)** and my neural controller will follow you, live in the browser.

## Featured projects

<p align="center">
  <a href="https://github.com/blessedefe4real/NeuroCruise"><img src="assets/neurocruise.png" width="32%" alt="NeuroCruise: chart showing the learned controller keeps a queue of cars calm at short gaps where a textbook controller amplifies braking"></a>
  <a href="https://github.com/blessedefe4real/SynapseArm"><img src="assets/synapsearm.png" width="32%" alt="SynapseArm: a drawing traced as robot pen strokes"></a>
  <a href="https://github.com/blessedefe4real/wayfinder"><img src="assets/wayfinder.png" width="32%" alt="Wayfinder: a robot building a map as it drives"></a>
</p>

| Project | What it does | Key result | Built with | Links |
|---|---|---|---|---|
| **NeuroCruise** | Adaptive cruise control that predicts what the car ahead will do. Exports to C and ROS 2. | **40% lower** worst safe-distance violation than a textbook MPC, over 30 unseen traffic runs | Python, PyTorch, OSQP, C, ROS 2 | [Code](https://github.com/blessedefe4real/NeuroCruise)<br>[Dashboard](https://neurocruise.streamlit.app)<br>[Report](https://github.com/blessedefe4real/NeuroCruise/blob/main/docs/NeuroCruise_Technical_Report.pdf) |
| **SynapseArm** | Motion solving, control and fault detection for industrial robot arms. Turns sketches into ABB programs. | **99.5%** of arm positions solved, against 38% for the classical solver from its home pose | Python, MuJoCo, scikit-learn, OpenCV, RAPID | [Code](https://github.com/blessedefe4real/SynapseArm)<br>[Try it](https://blessedefe4real.github.io/SynapseArm/) |
| **Wayfinder** | A mobile robot that navigates, builds its own map and follows a person. | **36% to 84.5%** of unseen rooms completed, from rule-based to learned navigation | Python, NumPy, SciPy, Gymnasium | [Code](https://github.com/blessedefe4real/wayfinder)<br>[Draft paper](https://github.com/blessedefe4real/wayfinder/blob/main/paper/main.pdf) |

All results are from simulation or recorded data, not hardware. Each repository also reports what did not work.

## Open source

<!-- PRS:START -->
**58 pull requests merged into 11 projects** maintained by other people, since November 2026. Each number links to the public reviews.

<img src="assets/merged.svg" width="100%" alt="Column chart of merged pull requests per week">

| Project | What it is | Merged |
|---|---|---:|
| [acados/acados](https://github.com/acados/acados) | Fast solvers for optimal control | [14](https://github.com/acados/acados/pulls?q=is%3Apr+is%3Amerged+author%3Ablessedefe4real) |
| [RobotLocomotion/drake](https://github.com/RobotLocomotion/drake) | Robot dynamics and model-based design | [10](https://github.com/RobotLocomotion/drake/pulls?q=is%3Apr+is%3Amerged+author%3Ablessedefe4real) |
| [ros-navigation/navigation2](https://github.com/ros-navigation/navigation2) | The ROS 2 navigation stack | [10](https://github.com/ros-navigation/navigation2/pulls?q=is%3Apr+is%3Amerged+author%3Ablessedefe4real) |
| [eclipse-sumo/sumo](https://github.com/eclipse-sumo/sumo) | Traffic simulation | [7](https://github.com/eclipse-sumo/sumo/pulls?q=is%3Apr+is%3Amerged+author%3Ablessedefe4real) |
| [ArduPilot/ardupilot](https://github.com/ArduPilot/ardupilot) | Autopilot for drones, rovers and boats | [4](https://github.com/ArduPilot/ardupilot/pulls?q=is%3Apr+is%3Amerged+author%3Ablessedefe4real) |
| [Farama-Foundation/Gymnasium](https://github.com/Farama-Foundation/Gymnasium) | Reinforcement learning environments | [4](https://github.com/Farama-Foundation/Gymnasium/pulls?q=is%3Apr+is%3Amerged+author%3Ablessedefe4real) |
| [Farama-Foundation/HighwayEnv](https://github.com/Farama-Foundation/HighwayEnv) | Driving environments for reinforcement learning | [3](https://github.com/Farama-Foundation/HighwayEnv/pulls?q=is%3Apr+is%3Amerged+author%3Ablessedefe4real) |
| [isaac-sim/IsaacLab](https://github.com/isaac-sim/IsaacLab) | Robot learning on NVIDIA Isaac Sim | [2](https://github.com/isaac-sim/IsaacLab/pulls?q=is%3Apr+is%3Amerged+author%3Ablessedefe4real) |
| [unit8co/darts](https://github.com/unit8co/darts) | Time-series forecasting | [2](https://github.com/unit8co/darts/pulls?q=is%3Apr+is%3Amerged+author%3Ablessedefe4real) |
| [acados/qpOASES](https://github.com/acados/qpOASES) | Quadratic programming solver | [1](https://github.com/acados/qpOASES/pulls?q=is%3Apr+is%3Amerged+author%3Ablessedefe4real) |
| [open-edge-platform/anomalib](https://github.com/open-edge-platform/anomalib) | Visual anomaly detection | [1](https://github.com/open-edge-platform/anomalib/pulls?q=is%3Apr+is%3Amerged+author%3Ablessedefe4real) |

<sub>Checked daily against the GitHub API. Latest merge: 28 Dec 2026.</sub>
<!-- PRS:END -->

**Selected work**

- **Drake:** corrected the distance gradient for shapes that touch far from the origin ([#25402](https://github.com/RobotLocomotion/drake/pull/25402)), and fixed a contact-solver crash when a constraint is attached to the world ([#25360](https://github.com/RobotLocomotion/drake/pull/25360))
- **Nav2:** kept a robot's last saved position when writing a new one fails ([#6947](https://github.com/ros-navigation/navigation2/pull/6947))
- **acados:** added custom Hessians for external costs ([#2057](https://github.com/acados/acados/pull/2057))
- **Eclipse SUMO:** made traffic signals respect the current maximum green time in free mode ([#18517](https://github.com/eclipse-sumo/sumo/pull/18517))
- **Darts:** added Bayesian linear regression to the forecasting models ([#3388](https://github.com/unit8co/darts/pull/3388))

## Recognition and research

- **Credited in release notes as @blessedefe4real:** acados [v0.6.1](https://github.com/acados/acados/releases/tag/v0.6.1) and [v0.6.2](https://github.com/acados/acados/releases/tag/v0.6.2), and HighwayEnv [v1.12.2](https://github.com/Farama-Foundation/HighwayEnv/releases/tag/v1.12.2)
- **Citable software on Zenodo:** NeuroCruise [10.5281/zenodo.25395084](https://doi.org/10.5281/zenodo.25395084) and SynapseArm [10.5281/zenodo.25395092](https://doi.org/10.5281/zenodo.25395092)
- **Draft paper, not yet peer reviewed:** [What Does a Classic Mobile-Robot Mission Need?](https://github.com/blessedefe4real/wayfinder/blob/main/paper/main.pdf)
- **MSc Advanced Control Systems,** University of Salford, with a 2025 dissertation on adaptive cruise control

## Skills

| Area | Tools and methods |
|---|---|
| **Control** | Model predictive control, PID, computed torque, Kalman filtering, stability analysis, Bayesian tuning |
| **Machine learning** | PyTorch, scikit-learn, recurrent forecasting, reinforcement and imitation learning, Gaussian processes |
| **Robotics** | ROS 2, MuJoCo, SLAM, Monte Carlo localisation, inverse kinematics, ABB RAPID |
| **Languages** | Python, C, C++, MATLAB and Simulink, JavaScript |
| **Engineering** | Docker, GitHub Actions, Linux, embedded C code generation |
| **Evaluation** | Held-out testing, bootstrap confidence intervals, ablations, robustness studies |
