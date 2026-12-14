<div align="center">

# OpenTsumego

**19×19 局部切边交互棋盘 · Python SDK · JSON-RPC 协议 · 围棋死活黄金评测基准**

[English](./README.md) | [简体中文](./README_ZH.md)

[![在线证明演示台（2.1万题库）](https://img.shields.io/badge/⚡_%E5%9C%A8%E7%BA%BF%E8%AF%81%E6%98%8E%E6%BC%94%E7%A4%BA%E5%8F%B0_2.1%E4%B8%87%E9%A2%98-tsumegolab.com-8b5cf6?style=for-the-badge)](https://yanshuran.github.io/opentsumego/)
[![在线刷 2.1 万题](https://img.shields.io/badge/%E5%9C%A8%E7%BA%BF%E5%88%B7_21%2C000%2B_%E9%A2%98-tsumegolab.com-10b981?style=for-the-badge)](https://tsumegolab.com/zh)
[![在线证明演示台](https://img.shields.io/badge/%E5%9C%A8%E7%BA%BF%E8%AF%81%E6%98%8E%E6%BC%94%E7%A4%BA%E5%8F%B0-%2Fzh%2Fopen%2Fplayground-3b82f6?style=for-the-badge)](https://tsumegolab.com/zh/open/playground)
[![围棋死活闯关](https://img.shields.io/badge/%E6%AD%BB%E6%B4%BB%E9%97%AF%E5%85%B3%E6%B8%B8%E6%88%8F-%2Fzh%2Fgame-f59e0b?style=for-the-badge)](https://tsumegolab.com/zh/game)
[![License: MIT](https://img.shields.io/badge/License-MIT-slate.svg?style=for-the-badge)](./LICENSE)

</div>

---

**OpenTsumego** 是驱动 **[TsumegoLab.com（围棋死活实验室）](https://tsumegolab.com/zh)** 的专用围棋死活/打劫/手筋/官子证明引擎体系——为全站 **21,000+ 道 9k–9d 精选题目** 提供多分支正解树校验、双向 Glicko-2 定级与 6 语种免登录训练体验。

> **开源与闭源边界说明**
> 本仓库基于 **MIT 协议** 开源前端演示组件、SDK 协议与评测基准：
> - **Web Studio 离线交互演示台（`web_studio/`）**：零依赖 19×19 自动切边棋盘、全盘缩略图切换、AND-OR 正解/变化/失败图逐手回放、归属热力图叠加、标准 SGF 棋谱导入展示，内置 15 题黄金证明快照。
> - **Python SDK（`python/`）与 JSON-RPC 协议规范（`docs/protocol.md`）**：纯标准库无依赖类型化客户端与 SGF / JSON-RPC 接口标准。
> - **公开黄金评测基准（`benchmarks/`）**：`golden_15.json`（覆盖净活、净杀、直接提吃、7 手对杀、劫杀、劫活、转换劫、Benson 活棋）与 `endgame_suite.json`（中/日规官子先手与目数测试）。
>
> *说明：原生 C++20 核心求解引擎（NN-df-pn 证明内核）与 2.1 万题库数据保持闭源，直接服务于 **[tsumegolab.com](https://tsumegolab.com/zh)**，本仓库不包含 C++ 源码或预编译二进制文件。*

---

## 直接在线体验（零配置）

| 入口 | 内容与体验 | 链接 |
| :--- | :--- | :--- |
| **TsumegoLab 刷题库** | 21,000+ 道死活/手筋/对杀/官子题（9k–9d），游客免登录即玩 | **[tsumegolab.com/zh](https://tsumegolab.com/zh)** |
| **在线证明演示台** | 浏览器直接体验打劫证明、Benson 活棋与 7 手对杀答案树 | **[tsumegolab.com/zh/open/playground](https://tsumegolab.com/zh/open/playground)** |
| **死活闯关游戏** | 3 分钟竞速 Rush 与 3 血生存闯关挑战 | **[tsumegolab.com/zh/game](https://tsumegolab.com/zh/game)** |
| **技术白皮书与基准** | 6 阶段证明架构详解与 15/15 黄金基准报表 | **[tsumegolab.com/zh/open](https://tsumegolab.com/zh/open)** |

---

## 为什么原生全盘分析引擎跑不好死活题？

通用全盘对弈引擎为全盘胜率与目数差设计，直接跑无外框的 19×19 局部题目极易出现脱先走大场、漏算单边劫材、把双眼净活误判为双活以及胜后废棋等问题。

| 能力维度 | 原生 KataGo Analysis | OpenTsumego C++20 引擎 |
| :--- | :--- | :--- |
| **核心搜索算法** | 全盘胜率 MCTS | **批量 NN-df-pn（AND-OR 与或证明 DAG）** |
| **无外框 19×19 原盘** | 无人工外框极易脱先试探 | **动态局部锁框 + 活跃战区聚焦** |
| **打劫（Ko）证明** | 受贴目与外部劫材影响大 | **单边无限劫材双遍证劫（$\Delta \ge 7.0$ 数学证真）** |
| **无条件活棋截断** | 需大量模拟收敛 | **严格 Benson (1976) 无条件活棋直接停手** |
| **题型识别与定级** | 需外部脚本后处理 | **9 大题型 + 中/日规则官子计算 + 15K–7D 定级** |
| **Golden 15 严格测试** | ~10 / 15 | **15 / 15 (100% 满贯)** |

完整架构设计见 [`docs/architecture.md`](./docs/architecture.md) 与 [`benchmarks/README.md`](./benchmarks/README.md)。

---

## 30 秒本地启动

### 1. 直接浏览器打开 Web Studio 离线演示台

无需任何环境，直接双击打开 [`web_studio/index.html`](./web_studio/index.html)，或启动本地静态服务器：

```bash
git clone https://github.com/yanshuran/opentsumego.git
cd opentsumego
python -m http.server 8788 --directory web_studio
# 浏览器访问 http://localhost:8788
```

界面内置能力：
- **19×19 智能局部切边棋盘** + 右上角缩略图一键切换全盘视角
- **做题模式**（与证明树实时互动落子）& **研究模式**（`←` / `→` 方向键逐手回放正解、变化与失败反击）
- **摆题改棋 & SGF 导入查看**：支持粘贴任意标准 `AB[...]AW[...]PL[B/W]` SGF 并在棋盘上加载预览与导出

### 2. Python SDK 与基准校验

```bash
pip install -e ./python
python -m unittest discover -s python/tests -v
```

---

## 许可协议与致谢

- 本仓库公开代码（`web_studio/`、`python/`、`benchmarks/`、`docs/`）采用 **[MIT License](./LICENSE)** 开源。
- 驱动 **[tsumegolab.com](https://tsumegolab.com/zh)** 的自研 C++20 核心引擎使用了 David B. Benson (1976) 无条件活棋算法，并兼容 MIT 协议的开源围棋神经网络推理模块与公开神经网络权重（如 KataGo 公开权重）。
