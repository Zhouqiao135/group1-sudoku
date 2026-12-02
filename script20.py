import numpy as np
import pandas as pd
from scipy.interpolate import PchipInterpolator
from scipy.optimize import minimize


class MagneticFieldSystem:
    """基于实验标定数据的四组对角线磁极磁场预测与最小功耗求解系统。"""

    def __init__(self, excel_path):
        df_sum = pd.read_excel(excel_path, sheet_name="summary", skiprows=1)
        df_sum.columns = ["_", "电流", "B_17", "B_28", "B_35", "B_46"]
        df_sum = df_sum.dropna(subset=["电流"])
        self.currents_ref = df_sum["电流"].values.astype(float)

        self.b_magnitudes = {
            0: df_sum["B_17"].values.astype(float),
            1: df_sum["B_28"].values.astype(float),
            2: df_sum["B_35"].values.astype(float),
            3: df_sum["B_46"].values.astype(float),
        }

        self.unit_dirs = {
            0: np.array([1.0, 1.0, -1.0]) / np.sqrt(3),
            1: np.array([-1.0, 1.0, -1.0]) / np.sqrt(3),
            2: np.array([1.0, -1.0, -1.0]) / np.sqrt(3),
            3: np.array([-1.0, -1.0, -1.0]) / np.sqrt(3),
        }

        self.curves = {}
        for i in range(4):
            i_ref = self.currents_ref
            mag = self.b_magnitudes[i]
            d_vec = self.unit_dirs[i]
            self.curves[i] = [
                PchipInterpolator(i_ref, mag * d_vec[j], extrapolate=False)
                for j in range(3)
            ]

    def predict(self, currents):
        currents_arr = np.asarray(currents, dtype=float)
        if currents_arr.shape != (4,):
            raise ValueError("必须提供 4 组电流值")

        b_vec = np.zeros(3)
        for i in range(4):
            for j in range(3):
                val = float(self.curves[i][j](currents_arr[i]))
                if not np.isfinite(val):
                    raise ValueError(f"第 {i + 1} 组电流超出标定范围")
                b_vec[j] += val
        return b_vec


def solve_min_power(sys_model, b_target, i_max_val=80.0, tolerance=100.0, n_starts=20):
    target_arr = np.asarray(b_target, dtype=float)
    if target_arr.shape != (3,):
        raise ValueError("目标磁场必须是三维向量 [Bx, By, Bz]")

    i_min = max(4.0, float(np.min(sys_model.currents_ref)))
    i_upper = float(np.min([i_max_val, np.max(sys_model.currents_ref)]))
    bounds = [(i_min, i_upper) for _ in range(4)]

    def power_func(currents):
        return float(np.dot(currents, currents))

    def field_residual(currents):
        return sys_model.predict(currents) - target_arr

    def constraint_func(currents):
        res = field_residual(currents)
        return tolerance ** 2 - np.dot(res, res)

    rng = np.random.default_rng(42)
    candidates = []

    for k in range(n_starts):
        x0 = np.array([rng.uniform(b[0], b[1]) for b in bounds])

        opt_result = minimize(
            power_func,
            x0=x0,
            method="SLSQP",
            bounds=bounds,
            constraints=[{"type": "ineq", "fun": constraint_func}],
            options={"maxiter": 1000, "ftol": 1e-10}
        )

        if opt_result.success:
            err = np.linalg.norm(field_residual(opt_result.x))
            if err <= tolerance:
                candidates.append((power_func(opt_result.x), opt_result.x.copy(), err))

    if not candidates:
        raise ValueError("未找到满足磁场误差约束的解，请检查目标磁场是否可达或适当增大误差容限。")

    p_val, i_opt, err_val = min(candidates, key=lambda item: item[0])

    return {
        "currents_A": i_opt,
        "predicted_field": sys_model.predict(i_opt),
        "target_field": target_arr,
        "field_error": err_val,
        "power_W": p_val,
        "voltage_V": i_opt * 1.0,
    }


if __name__ == "__main__":
    excel_file = "/Users/evan/PycharmProjects/WelcomeScreen/磁极标定测试 1.xlsx"
    model = MagneticFieldSystem(excel_file)

    target_magnetic_field = [-12.5, 65.4, -1555.0]

    try:
        result_dict = solve_min_power(model, target_magnetic_field, i_max_val=80.0, tolerance=200.0)
        print("=== 求解成功 ===")
        print(f"目标磁场 (Gs): {result_dict['target_field']}")
        print(f"预测磁场 (Gs): {result_dict['predicted_field']}")
        print(f"磁场误差 (Gs): {result_dict['field_error']:.4f}")
        print(f"四组最优电流 (A): {result_dict['currents_A']}")
        print(f"总功耗 (W): {result_dict['power_W']:.2f}")
        print(f"各组电压估算 (V): {result_dict['voltage_V']}")
    except Exception as e:
        print(f"求解失败: {e}")