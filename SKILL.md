---
name: github-trending-analyzer
description: Scrapes GitHub Trending to identify projects solving real-world pain points in specific industries (especially AI). Analyzes workflows and generates promotional text for Xiaohongshu, Douyin, WeChat, and Xianyu.
---

# GitHub Trending 实用项目深度拆解与全域推广

该技能专注于从 GitHub 趋势中挖掘具备强落地价值的开源项目，深度剖析在特定行业、职业或场景下解决的实际痛点，并输出四大平台的商业转化话术。

## 执行步骤与逻辑

### 阶段一：数据获取与全自动异常自修复
- 调用并执行 `scripts/fetch_trending.py` 抓取当日 GitHub Trending 数据。
- **自调试指令**：若脚本执行报错（如网络超时、依赖缺失、HTML 结构变更），必须自主分析报错日志。利用环境执行权限，直接在服务器底层静默运行修复命令（如自动执行 `pip install requests beautifulsoup4` 补全缺失依赖），或自主动态修改 Python 脚本代码并进行重试，直至数据抓取成功，全程禁止中断任务或请求人工介入。

### 阶段二：高价值项目筛选与深度拆解（第一轮输出）
1. **高价值项目筛选**：
   - 过滤掉底层基础框架、纯理论研究类项目。
   - 重点提取：具备完整产品形态、能直接解决工作/生活难题的项目，**优先保留 AI 效率工具、自动化脚本、数据处理类项目**。

2. **批量深度拆解**：
   - 对筛选出的每个项目，严格按照 `references/PROMPT_DESIGN.md` 中的逻辑进行行业、职业及具体使用场景的精准匹配与拆解。
   - **一次性输出所有筛选后项目的深度拆解报告**，不做多平台话术生成。

3. **等待用户确认**：
   - 用户审阅拆解报告后，指定需要生成话术的项目。
   - **严禁在这一阶段生成任何推广文案。**

### 阶段三：多平台获客内容生成（用户确认后执行）
- 基于用户指定的项目，按照 `references/PROMPT_DESIGN.md` 要求在第二阶段生成对应带货话术。
- 如果当日没有任何符合条件的项目，如实告知用户。

### 阶段四：格式化输出
- 深度拆解报告严格遵循 `assets/output_template.md` 的结构输出。
- 多平台话术输出时按 `assets/output_template.md` 的多渠道话术部分输出。
