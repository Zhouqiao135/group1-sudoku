import numpy as np

np.set_printoptions(suppress=True, precision=4)
import pandas as pd
from scipy.interpolate import PchipInterpolator
from scipy.optimize import NonlinearConstraint, minimize


class MagneticFieldSystem:
    """基于实验标定数据的四组对角线磁极磁场预测与最小功耗求解系统（支持双向电流）。"""

    def __init__(self, excel_path):
        df_sum = pd.read_excel(excel_path, sheet_name="summary", skiprows=1)
        df_sum.columns = ["_", "电流", "B_17", "B_28", "B_35", "B_46"]
        df_sum = df_sum.dropna(subset=["电流"])

        i_pos = df_sum["电流"].values.astype(float)

        # 1. 对称扩展电流到负半轴（支持双向通电/任意方向磁场）
        if i_pos[0] > 0:
            i_full = np.concatenate([-i_pos[::-1], [0.0], i_pos])
        else:
            i_full = np.concatenate([-i_pos[:0:-1], i_pos])
        self.currents_ref = i_full

        # 正四面体四个方向的单位矢量
        self.unit_dirs = {
            0: np.array([1.0, 1.0, -1.0]) / np.sqrt(3.0),
            1: np.array([-1.0, 1.0, -1.0]) / np.sqrt(3.0),
            2: np.array([1.0, -1.0, -1.0]) / np.sqrt(3.0),
            3: np.array([-1.0, -1.0, -1.0]) / np.sqrt(3.0),
        }

        col_names = ["B_17", "B_28", "B_35", "B_46"]
        self.b_magnitudes = {}  # 【修复】：在这里正确初始化 b_magnitudes 属性
        self.curves = {}

        for i, col in enumerate(col_names):
            mag_pos = df_sum[col].values.astype(float)
            # 对称扩展磁场幅值（根据物理规律：反向电流产生反向磁场，B(-I) = -B(I)）
            if i_pos[0] > 0:
                mag_full = np.concatenate([-mag_pos[::-1], [0.0], mag_pos])
            else:
                mag_full = np.concatenate([-mag_pos[:0:-1], mag_pos])

            self.b_magnitudes[i] = mag_full

            d_vec = self.unit_dirs[i]
            self.curves[i] = [
                PchipInterpolator(self.currents_ref, mag_full * d_vec[j], extrapolate=False)
                for j in range(3)
            ]

    def predict(self, currents):
        currents_arr = np.asarray(currents, dtype=float)
        if currents_arr.shape != (4,):
            raise ValueError("必须提供 4 组电流值")

        b_vec = np.zeros(3, dtype=float)
        for i in range(4):
            for j in range(3):
                val = float(self.curves[i][j](currents_arr[i]))
                if not np.isfinite(val):
                    raise ValueError(f"第 {i + 1} 组电流超出标定范围")
                b_vec[j] += val
        return b_vec


def solve_min_power(sys_model, b_target, i_max_val=80.0, tolerance=1.0, n_starts=20):
    target_arr = np.asarray(b_target, dtype=float)
    if target_arr.shape != (3,):
        raise ValueError("目标磁场必须是三维向量 [Bx, By, Bz]")
    if tolerance <= 0:
        raise ValueError("tolerance 必须为正数")

    ref_currents = np.asarray(sys_model.currents_ref, dtype=float)
    i_min = float(np.min(ref_currents))  # 允许负电流（如 -80.0）
    i_upper = float(np.min(np.array([i_max_val, np.max(ref_currents)])))
    if i_min > i_upper:
        raise ValueError("有效电流上下界冲突，请检查标定数据范围与 i_max_val")

    bounds = [(i_min, i_upper) for _ in range(4)]
    tol_sq = float(tolerance) ** 2

    # 1. 根据解析关系计算初始电流猜测值
    Bx, By, Bz = target_arr[0], target_arr[1], target_arr[2]
    b_an1 = (np.sqrt(3) / 4.0) * (Bx + By - Bz)
    b_an2 = (np.sqrt(3) / 4.0) * (-Bx + By - Bz)
    b_an3 = (np.sqrt(3) / 4.0) * (Bx - By - Bz)
    b_an4 = (np.sqrt(3) / 4.0) * (-Bx - By - Bz)
    b_analytical_vec = np.array([b_an1, b_an2, b_an3, b_an4])

    # 计算平均转换系数 k_avg
    valid_mask = ref_currents > 0
    k_avg = np.mean([
        np.mean(np.abs(sys_model.b_magnitudes[i][valid_mask]) / ref_currents[valid_mask])
        for i in range(4)
    ])

    i_guess_analytical = b_analytical_vec / k_avg
    x0_analytical = np.clip(i_guess_analytical, i_min, i_upper)

    def power_func(currents):
        arr = np.asarray(currents, dtype=float)
        return float(np.dot(arr, arr))

    def field_residual(currents):
        return sys_model.predict(currents) - target_arr

    def norm_err_sq(currents):
        res = field_residual(currents)
        return float(np.dot(res, res) / tol_sq)

    nlc = NonlinearConstraint(norm_err_sq, -np.inf, 1.0)
    rng = np.random.default_rng(42)
    candidates = []

    for start_idx in range(n_starts):
        # 第 0 个起点使用解析解初值，其余保持随机多起点防陷
        if start_idx == 0:
            x0 = x0_analytical.copy()
        else:
            x0 = np.array([rng.uniform(lo, hi) for lo, hi in bounds], dtype=float)

        opt_result = minimize(
            power_func,
            x0=x0,
            method="SLSQP",
            bounds=bounds,
            constraints=nlc,
            options={"maxiter": 1000, "ftol": 1e-10},
        )

        if opt_result.success:
            x_sol = np.clip(opt_result.x, i_min, i_upper)
            err = float(np.linalg.norm(field_residual(x_sol)))
            if err <= tolerance + 1e-6:
                candidates.append((power_func(x_sol), x_sol.copy(), err))

    if not candidates:
        raise ValueError("未找到满足磁场误差约束的解，请检查目标磁场是否可达或适当增大误差容限。")

    p_val, i_opt, err_val = min(candidates, key=lambda item: item[0])

    return {
        "currents_A": i_opt,
        "predicted_field": sys_model.predict(i_opt),
        "target_field": target_arr,
        "field_error": err_val,
        "power_W": float(p_val),
        "voltage_V": i_opt * 1.0,
    }


if __name__ == "__main__":
    excel_file = "/Users/evan/PycharmProjects/WelcomeScreen/磁极标定测试 1.xlsx"
    model = MagneticFieldSystem(excel_file)

    # 现在可以测试任意方向的磁场（包括 Z > 0 或正负交错的目标）
    target_magnetic_field = [-16.1, 86.7, 2075.8]  # 举例：把 Z 改为正向

    try:
        result_dict = solve_min_power(model, target_magnetic_field, i_max_val=80.0, tolerance=1.0)
        print("=== 求解成功 ===")
        print(f"目标磁场 (Gs): {result_dict['target_field']}")
        print(f"预测磁场 (Gs): {result_dict['predicted_field']}")
        print(f"磁场误差 (Gs): {float(result_dict['field_error']):.4f}")
        print(f"四组最优电流 (A): {result_dict['currents_A']}")
        print(f"总功耗 (W): {float(result_dict['power_W']):.2f}")
        print(f"各组电压估算 (V): {result_dict['voltage_V']}")
    except Exception as e:
        print(f"求解失败: {e}")