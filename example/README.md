# Phynectra Robotics｜Waveshare ST3025 物理资产试用包

本版更新了发行品牌。原 RobotAsset 软件复跑、BAM 参数、原作者台架记录和 Waveshare 厂商资料沿用各自原始署名与来源。

使用 Python 3.12 和 MuJoCo 3.3.7，运行同一个 ST3025 的两种公开辨识模型。M1 使用基本摩擦形式，M6 加入更丰富的负载和速度相关摩擦项。两者都来自 BAM。用户可以在同一振荡目标下比较轻载和带载响应，并复跑原作者的 P=8 留出试次。

```sh
python -m venv .venv
# Activate the environment for your shell, then run:
python -m pip install -r requirements.txt
python run.py
python run.py --fetch-holdout
```

`python run.py` 生成五秒合成任务的两组预测 CSV、网页预览所用 JSON 和两套可视化台架 MJCF。CSV 列依次为时间（秒）、目标角、M1 预测角和 M6 预测角（度）。输出 MJCF 便于查看摆臂几何。模型相关的控制和摩擦每步由 Python 驱动，通过 `run.py` 获得这里展示的轨迹。

`--fetch-holdout` 从原始发布页下载归档并检查 SHA-256，再生成逐试次的模型误差及等权平均试次误差。离线复跑可使用 `python run.py --archive path/to/waveshare_st3025_raw.zip`。每条试次按 5 ms 插值，从原记录首个角度和角速度开始，全轨迹运行一次，期间无重置，按与同一时间点的公开编码器角度计算 MAE。

## 文件与来源

| 文件 | 用途 |
| --- | --- |
| `manifest.json` | 精确型号、实验条件、单位、来源和限制 |
| `models/m1.json`、`models/m6.json` | BAM 原版 ST3025 参数。保留原始标识及 Apache-2.0 许可 |
| `run.py`、`requirements.txt` | RobotAsset 的运行和回放脚本，及已验证依赖 |
| `pendulum-*.xml`、`simulation.json` | 两种载荷的仿真台架与预测示例 |
| `verification.json` | RobotAsset 使用第三方公开记录进行的软件复跑报告 |
| `LICENSE-BAM.txt` | BAM 上游 Apache-2.0 许可证 |

- Waveshare ST3025，SKU 24702。厂商资料提供额定电气和机械规格。CAD 和机械文档可从官方资源页获取。资产包中的摆臂采用台架尺寸生成的简化几何。[厂商资料](https://www.waveshare.com/wiki/ST3025_Servo)
- BAM 参数来自固定提交 `279c4828c466e7e19b631c45203b0e3582be9869`，包括 Theo Moore-Calters 等贡献者的 ST3025 工作。[BAM 参数与源码](https://github.com/Rhoban/bam/tree/279c4828c466e7e19b631c45203b0e3582be9869/bam/params/waveshare_st3025)
- 第三方归档共 135 条记录。原作者按 P=8 留出验证。日志标头供电设定 11.8–12.2 V，位置控制 I=0、D=0，速度与加速度限制关闭。归档未列固件和硬件修订号。独立归档未标明可再分发许可，脚本从发布页按需取数。[原始记录与条件](https://github.com/i1Cps/duck_mini_pro_headless/releases/tag/st3025-bam-data-v1)

## 工程适用范围

每条回放仅验证对应台架、载荷、供电和控制条件下的单关节角度误差。整机策略迁移、功率、温升、磨损后的精度和随机化范围仍需各自验证。厂商规格、第三方测量、第三方拟合模型和 RobotAsset 软件复跑在报告中有各自来源。

## English quick start

Use Python 3.12 and install `requirements.txt`. Run `python run.py` to generate two payload rollouts. Run `python run.py --fetch-holdout` to compare the two fitted BAM models against the authors’ P=8 recordings. The raw ZIP stays at the original source and is verified from its published SHA-256 digest. Read `manifest.json` for units, fixture conditions and applicability.
