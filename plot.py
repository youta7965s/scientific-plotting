import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit 

# 基本設定
plt.rcParams["figure.figsize"] = [10.0, 5.0]  # 図のサイズ(inch)
plt.rcParams["figure.dpi"] = 150  # 解像度(dpi)
plt.rcParams["figure.subplot.left"] = 0.14  # 余白
plt.rcParams["figure.subplot.bottom"] = 0.14  # 余白
plt.rcParams["figure.subplot.right"] = 0.90  # 余白
plt.rcParams["figure.subplot.top"] = 0.90  # 余白
plt.rcParams['font.family'] = 'Times New Roman'  # メインフォント
plt.rcParams['mathtext.fontset'] = 'stix'  # 数式フォント
plt.rcParams["font.size"] = 16  # 基本のフォントサイズ
plt.rcParams['xtick.labelsize'] = 12  # 軸のフォントサイズ
plt.rcParams['ytick.labelsize'] = 12  # 軸のフォントサイズ
plt.rcParams['xtick.direction'] = 'in'  # 目盛の方向
plt.rcParams['ytick.direction'] = 'in'  # 目盛の方向
plt.rcParams["xtick.top"] = True  # 目盛の両側表示
plt.rcParams["ytick.right"] = True  # 目盛の両側表示
plt.rcParams["xtick.minor.visible"] = True  # 補助目盛の有無
plt.rcParams["ytick.minor.visible"] = True  # 補助目盛の有無

# 複数図の場合の設定
plt.rcParams["figure.figsize"] = [10.0, 5.0]  # 図のリサイズ(inch)
plt.rcParams["figure.subplot.wspace"] = 0.35  # 複数枚図での左右余白
plt.rcParams["figure.subplot.hspace"] = 0.20  # 複数枚図での上下余白

# ===================================================================

# データ読み込み（CSV, TSV）
X, Y1 = np.loadtxt("./data/sample.csv", usecols=(0,1), unpack=True)
X, Y2 = np.loadtxt("./data/sample.csv", usecols=(0,2), unpack=True)
X, Z = np.loadtxt("./data/sample.csv", usecols=(0,3), unpack=True)

# フレーム生成とプロット
fig = plt.figure()
ax1 = fig.add_subplot(1, 2, 1)
ax1.scatter(X, Y1, s=100, marker=".", label="Y1 points")
ax1.scatter(X, Y2, s=100, marker="+", label="Y2 points")
ax1.legend()
ax1.set_xlabel(r"value: $x$ (-)")
ax1.set_ylabel(r"value: $y$ (-)")
# ax1.set_xlim(-3, 3)
# ax1.set_ylim(-1, 1)
# ax1.set_xticks([-3, 0, 3])
# ax1.set_yticks([-3, 0, 3])
# ax1.set_xscale('log')
# ax1.set_yscale('log')

# プロットの追加
ax2 = fig.add_subplot(1, 2, 2)
ax2.scatter(X, Z, label="Z points")
ax2.legend()
ax2.set_xlabel(r"value: $x$ (-)")
ax2.set_ylabel(r"value: $z$ (-)")

# 線形関数
def linear_fit(x, a, b):
    return a * x + b

# ガウス関数
def gaussian_fit(x, A, mu, sigma):
    return A * np.exp(-(x - mu)**2 / (2 * sigma**2))

# フィッティング実行
fit_func = linear_fit
data_x, data_y = X, Y1
param_int = None
param_opt, cov = curve_fit(fit_func, data_x, data_y, param_int)
err = np.sqrt(np.diag(cov))
print ("Fitted a =", param_opt[0], "+/-", err[0])
print ("Fitted b =", param_opt[1], "+/-", err[1])
X_fit = np.linspace(min(data_x), max(data_x), 200)
Y_fit = fit_func(X_fit, *param_opt)
ax1.plot(X_fit, Y_fit, "-", label="fitting")
ax1.legend()

# ===================================================================

# 読み込むデータファイルが複雑な構造をもつ場合
# 例）QuantumESPRESSOバンド計算結果の描画：このセクションを有効化

# def read_qe_band_file(filename):
#     with open(filename, 'r') as f:
#         lines = f.readlines()
#     kpoints = []
#     energies = []
#     for i, line in enumerate(lines):
#         if line.strip().startswith("&plot"):
#             continue
#         parts = line.split()
#         if len(parts) == 3:
#             kpoints.append(len(kpoints))
#             band_values = []
#             j = i + 1
#             while j < len(lines):
#                 subparts = lines[j].split()
#                 if len(subparts) == 3:
#                     break
#                 band_values.extend([float(val) for val in subparts])
#                 j += 1
#             energies.append(band_values)
#     return np.array(kpoints), np.array(energies)

# fig = plt.figure()
# ax1 = fig.add_subplot(1, 1, 1)
# kpoints, bands = read_qe_band_file("./data/bands.out")
# for band in bands.T:
#     ax1.plot(kpoints, band, color='black', linewidth=1)
# ax1.set_xticks([0, 10, 20, 30, 40, 50, 60, 70, 80, 90])
# ax1.set_xticklabels(["Γ", "X", "S", "Y", "Γ", "Z", "U", "R", "T", "Z"])
# ax1.set_xlim(0, 10)
# ax1.set_ylim(0, 0.5)

# ===================================================================

# グラフ保存
plt.savefig("./graph/sample.png")
plt.savefig("./graph/sample.eps")
plt.show()

