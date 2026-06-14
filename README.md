# GitHub Trending Analyzer

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

从 GitHub Trending 挖掘高价值开源项目，分析真实业务痛点，生成多平台推广文案（小红书/抖音/微信公众号/闲鱼）。专为 AI 产品分析与内容营销团队设计的高效工作流工具。

> **最后更新**：2026-06-14

## 为什么需要这个工具？

GitHub Trending 每天产生上百个项目，但多数是底层框架或纯理论研究。这个工具专为**商业化团队**设计——它会自动过滤、筛选并深度拆解那些真正能解决业务问题的项目，然后输出各平台可直接使用的营销文案。

## 核心特性

- **自动数据抓取**——零外部依赖（纯 Python 标准库），主方案失败后自动降级，全程无需人工介入
- **智能项目筛选**——自动排除纯研究型、基础设施类项目；重点保留 AI 效率工具、自动化脚本、数据处理类工具
- **深度痛点分析**——将每个项目精准匹配到具体行业、职业角色和使用场景，输出方法论驱动的操作指南，而非简单罗列功能
- **多平台内容生成**——为小红书、抖音、微信公众号、闲鱼输出适配的推广文案，含支付方式引导（微信/支付宝/MetaMask）
- **自修复流水线**——检测到依赖缺失时自动安装并重试，所有异常在后台静默处理

## 快速开始

### 环境要求

- Python 3.8+
- 无需任何外部依赖（推荐使用纯标准库模式）

### 安装

```bash
git clone https://github.com/poi456789/github-trending-analyzer.git
cd github-trending-analyzer
```

### 使用

```bash
# 抓取当日趋势
python3 run.py daily

# 抓取本周趋势
python3 run.py weekly

# 抓取本月趋势
python3 run.py monthly
```

输出为 JSON 数组，包含项目名称、简介和仓库链接。

## 项目结构

```
github-trending-analyzer/
├── run.py                          # 入口脚本，带自修复启动器
├── SKILL.md                        # 技能配置与执行逻辑
├── README.md
├── scripts/
│   ├── fetch_trending.py           # 主要抓取脚本（requests + BeautifulSoup）
│   └── fetch_trending_fallback.py  # 零依赖降级抓取脚本
├── references/
│   └── PROMPT_DESIGN.md            # 分析框架与推广文案模板
└── assets/
    └── output_template.md          # 各平台输出格式模板
```

## 工作原理

### 阶段一：数据抓取（自修复）

启动器（`run.py`）先尝试主脚本。如果因依赖缺失失败，自动安装依赖并重试，最后降级到纯标准库脚本——**全程无需人工干预**。

### 阶段二：智能筛选与深度拆解（首次输出）

项目按商业价值标准过滤：
- 排除项：基础设施框架、纯理论研究、长期常青项目
- 保留项：具备完整产品形态的 AI 工具、自动化脚本、数据处理工具

每个项目拆解为：
- 目标行业与职业
- 高频痛点与使用场景
- 工具嵌入工作流的分步方法论
- 技术突破意义（如适用）

### 阶段三：多平台内容生成（按需执行）

仅在有用户确认后执行。输出格式化的推广文案：
- **小红书**：带有操作步骤的干货教程
- **抖音**：强调前后效率反差的短平快口播脚本
- **微信公众号**：深度的行业解决方案白皮书
- **闲鱼**：针对代部署、一键配置包售卖的商品文案

## 自定义

如需调整分析标准或输出风格，编辑：

- `references/PROMPT_DESIGN.md` — 调整分析维度和文案模板
- `assets/output_template.md` — 修改各平台的输出格式

## 开源协议

本项目基于 MIT 协议开源。可自由用于商业或个人项目，详情见 [LICENSE](LICENSE) 文件。

## 免责声明

本工具仅用于**合法合规的内容营销目的**。使用者需确保其使用行为符合适用法律、平台服务条款及相关知识产权法规。项目维护者不对任何滥用行为承担责任。

---

## 飞书投递说明（2026-06-14 新增）

### 背景

飞书纯文本消息中的 URL 不会被渲染为可点击链接。直接通过 announce 投递的报告（纯文本）无法点击跳转。

### 正确投递方式

使用 `feishu_im_user_message` 工具以 **interactive 消息卡片** 格式发送：

```
feishu_im_user_message(
    action="send",
    msg_type="interactive",
    receive_id_type="open_id",
    receive_id="ou_xxx",
    content=card_json_string
)
```

### 卡片 JSON 构造规则

- **header.template**: `"blue"`
- **header.title**: `{"tag": "plain_text", "content": "GitHub Trending 精选 | MM-DD"}`
- **elements**:
  1. `tag: markdown` — 完整报告内容
  2. `tag: hr` — 分隔线
  3. `tag: note` — 结尾说明

### 链接可点击的关键

markdown content 中的项目名必须使用 `[项目名](https://github.com/owner/repo)` 格式，飞书会将其渲染为可点击链接。

**禁止**：
- ❌ 使用 `message` 工具发送 text/markdown 格式
- ❌ 使用 announce 投递纯文本报告
- ❌ URL 直接写成纯文本（如 `https://github.com/xxx`）

### cron 任务配置

cron payload 中的 agentTurn message 必须明确要求 agent 使用 `feishu_im_user_message` 发送，而非依赖 announce 投递。

### 每个项目的内容结构

每个项目必须包含以下字段（不做表格、不用 emoji）：

1. 项目名（owner/repo 格式）
2. 完整 GitHub URL
3. 项目介绍（一段话，说清用途和价值）
4. 适用人群
5. 解决场景（至少 3 个场景）
6. 操作方式（核心用法一句话）
7. 技术亮点（硬核卖点一句话）

详见 `assets/output_template.md`。
