# torch: CUDA and MPS, float32

ILK has no Python tier kind (a `.py` here would be read as a Core ML graph builder), so the code lives in [`proto/amtflow/solver.py`](../../../amtflow/solver.py). `solver.columns()` exposes one function per column of [`spec.ilk`](../../spec.ilk), and [`check.py`](../../../amtflow/check.py) runs the `\ev` lines against the float64 laws.

- **State:** the truncated velocity spectrum in compact form, 30 % of the full half spectrum.
- **Step:** rotational form u × ω, nine 3D FFTs per stage, RK4 with the viscous term as an integrating factor.
- **Batch:** every run has its own ν, dt and clock.
- **MPS** has no float64. The laws always run in float64 NumPy on the CPU.
