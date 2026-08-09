# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概述

GlassMon（内部名 SystemMonitor）：Windows 专属的 PySide6 半透明悬浮系统监控小部件，实时显示 CPU / GPU / 内存 / 磁盘 / 网络。无边框、始终置顶、可拖动、可折叠、系统托盘、开机自启。公开仓库：f25h-233/glassmon。

## 常用命令

```bash
pip install -r requirements.txt   # 依赖：psutil、nvidia-ml-py（NVML）、PySide6
start.bat                         # 正式启动：仅前端，无终端窗口（pythonw）
[dev]start.bat                    # 开发启动：前端 + 终端日志（python）
python main.py --minimized        # 启动即隐藏到系统托盘
```

没有测试套件，也没有 lint / type 检查配置。**仅支持 Windows**——代码大量依赖 `winreg`、`ctypes.windll`（IP Helper API）、PowerShell WMI，不要引入跨平台抽象。

## 架构

单向数据流：每个 collector 在独立 daemon 线程轮询硬件 → 写入 `DataStore` → GUI 侧 1s QTimer 读取快照渲染。

- `main.py` — 入口，组装一切：`ConfigManager` → `DataStore` → `CollectorOrchestrator` → `MonitorWindow` → `TrayManager`；退出时 `orchestrator.stop()` + `window._save_window_state()`
- `app/monitors/base.py` — 基础设施：
  - 快照 dataclass（`CPUSnapshot`、`GPUSnapshot`、…、`SystemSnapshot`）
  - `DataStore`：单写多读，`RLock` 保护；`read_snapshot()` 返回 **deepcopy**，保证 GUI 读到时间上一致的快照
  - `BaseCollector` ABC：`_run_loop` 按 `interval` 调用 `collect()`，`setup()`/`teardown()` 生命周期钩子，异常只记日志不中断循环
- `app/monitors/collector.py` — `CollectorOrchestrator` 启动 5 个 collector（CPU / GPU / Memory / Network / Disk），间隔取自 `config.monitor`
- `app/monitors/` — 各硬件采集器：
  - `gpu.py`：NVML；无 NVIDIA 卡时 `setup()` 失败 → `available=False`，GUI 自动隐藏该区块
  - `network.py`：psutil 计数器差分算总带宽（`delta_t > 0.5s` 才计算，避免首读尖峰）；per-process 用 ctypes 调 Windows IP Helper API（`GetExtendedTcpTable`/`GetExtendedUdpTable`），按连接数近似活跃度，bps 字段恒为 0
- `app/utils/temp_sensors.py` — CPU / 磁盘温度多级回退链（LHM DLL → LHM WMI → WMI ACPI；磁盘 LHM → SMART）。**首次探测成功后用模块级全局缓存所选方法**，之后只走该通道；全部失败返回 `None` → GUI 显示 N/A
- `app/utils/config.py` — `ConfigManager` 单例。仓库根 `config.json` 是**内置默认值**；运行时读写 `%APPDATA%\SystemMonitor\config.json`（窗口位置 / 透明度等持久化到这里），仓库文件保持干净默认
- `app/utils/startup.py` — 注册表 `HKCU\...\CurrentVersion\Run` 自启；非打包模式生成 VBS 包装 `pythonw.exe` 静默启动，含 `sys.frozen` 分支兼容 PyInstaller
- `app/gui/` — `MonitorWindow`（frameless + translucent + always-on-top）、`TrayManager`、`widgets.py`（自绘仪表条 / 格式工具，paint 时读 `active_theme()`）、`themes/`（主题系统：`base.py` 数据模型（含 `ThemeParts`：自绘部件的造型参数——条型/图标字符）、`dark.py` 默认主题、`__init__.py` 注册表 + `active_theme()` + `refresh_style()`；当前注册 21 个主题，每个主题**手写独立 QSS 模板**，无共享模板）

## 关键约定

- **GUI 只读数据，collector 绝不碰 Qt**。新增监控项时照抄现有模式：定义快照 dataclass → 写 `collect()` 推入 `store` → GUI 侧从 `read_snapshot()` 渲染
- 硬件缺失必须优雅降级：GPU 不可用 → `available=False`；温度传感器缺失 → `None` / "N/A"。任何采集失败都不能中断 UI
- "尽力而为"的数据要带回退链或缓存（参考 `temp_sensors` 的方法缓存、`network` 的 PID→进程名 5s 缓存）
- 新增配置项要在两处同步：仓库根 `config.json`（默认值）+ `app/utils/config.py` 对应 dataclass
- **新增主题**：在 `app/gui/themes/xxx.py` 定义 `Theme` 实例（独立调色板 `ThemeColors` + 独立手写 QSS 模板 + `ThemeParts` 造型参数），注册进 `themes/__init__.py` 的 `REGISTRY` 即可——右键菜单切换与 widgets 自动生效，不用改其它文件。**每个主题必须手写自己的 QSS 模板**（无共享构建器）；自绘部件（仪表条形状、区块图标字符）由 `Theme.parts` 驱动。widgets 颜色一律在 paint/调用时读 `active_theme().colors`，禁止硬编码 hex。QSS 模板必须覆盖全部选择器：`mainWindow / titleBar / titleLabel / titleIcon / sectionHeader / metricLabel / metricValue / metricValueSmall / naLabel / toolbar / toolbarBtn / QScrollBar / QMenu / QToolTip`

## 运行时数据位置

- 用户配置与日志：`%APPDATA%\SystemMonitor\`（`config.json`、`logs\monitor.log`）
- 可选温度增强：`app/libs/LibreHardwareMonitorLib.dll`（pythonnet 加载；该目录当前不存在，缺失时自动回退）
