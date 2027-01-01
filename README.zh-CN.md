# llm-price-archive

> 大模型 API 价格每日归档 —— 全厂商价格快照 + 变价追踪，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/llm-price-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

数据越积越值钱：这里是唯一的每日粒度价格历史。模型名与数据为上游原文（英文），故数据区保留原文。

## 今日价格动态

<!-- price-diff:start -->
**2027-01-01** — 5641 priced models tracked (source: litellm)
🆕 **New models: 68** · 📉 **Drops: 4** · 📈 **Increases: 38** · 🚪 Removed: 0

**New models** (top 10 shown)
- `databricks/system.ai.bge-large-en` — in $0.1 · out $0/1M
- `databricks/system.ai.claude-fable-5` — in $10 · out $50/1M
- `databricks/system.ai.claude-fable-5-1` — in $10 · out $50/1M
- `databricks/system.ai.claude-haiku-4-5` — in $1 · out $5/1M
- `databricks/system.ai.claude-haiku-5-5` — in $0.1 · out $0.5/1M
- `databricks/system.ai.claude-opus-4-1` — in $15 · out $75/1M
- `databricks/system.ai.claude-opus-4-5` — in $5 · out $25/1M
- `databricks/system.ai.claude-opus-4-6` — in $5 · out $25/1M
- `databricks/system.ai.claude-opus-4-7` — in $5 · out $25/1M
- `databricks/system.ai.claude-opus-4-8` — in $5 · out $25/1M

**Price drops**
- `databricks/databricks-claude-opus-4` — out $75.0001→$75/1M · −0.0%
- `databricks/databricks-claude-opus-4-1` — out $75.0001→$75/1M · −0.0%
- `databricks/databricks-gpt-5-5-pro` — out $180.0001→$180/1M · −0.0%
- `databricks/databricks-gpt-5-4-pro` — out $180.0001→$180/1M · −0.0%

**Price increases** (top 10 by relative change)
- `perplexity_orchestrator/perplexity/glm-5.3-flash` — in $0→$0.15/1M · out $0→$0.5/1M · +100.0%
- `gemini-3.8-flash` — in $0.75→$1.5/1M · out $3.75→$7.5/1M · +100.0%
- `gemini/gemini-flash-latest` — in $0.75→$1.5/1M · out $3.75→$7.5/1M · +100.0%
- `typesafe/jev-1.16.0` — in $0.021→$0.042/1M · +100.0%
- `vercel_ai_gateway/typesafe-ai/jev-1.16.0` — in $0.021→$0.042/1M · +100.0%
- `gemini/gemini-3.8-flash` — in $0.75→$1.5/1M · out $3.75→$7.5/1M · +100.0%
- `vertex_ai/gemini-3.6-flash` — in $0.75→$1.5/1M · out $3.75→$7.5/1M · +100.0%
- `vertex_ai/gemini-3.7-flash` — in $0.75→$1.5/1M · out $3.75→$7.5/1M · +100.0%
- `vertex_ai/gemini-robotics-er-2-streaming-preview` — in $1→$2/1M · out $5→$10/1M · +100.0%
- `gemini-3.6-flash` — in $0.75→$1.5/1M · out $3.75→$7.5/1M · +100.0%
<!-- price-diff:end -->

> 规则：[LiteLLM 社区价格文件](https://github.com/BerriAI/litellm/blob/main/model_prices_and_context_window.json)（5000+ 型号，覆盖全部主流厂商）每日快照，与上一快照比对。
> 备源：[OpenRouter 公开 API](https://openrouter.ai/api/v1/models)。两源均免凭证——无审批、无密钥、无供应商锁定。价格为**每 1M tokens** 牌价（文本输入/输出）。

## 为什么存在

- **价格历史本身就是资产**：「某模型半年降了 40%」这种故事，只有有人每天记录才讲得出来。本仓每天存一份 JSON 快照到 [data/](data/)，任何 JSON 工具都能查。
- **变价当天可见**：新模型上架与静默调价，一天内出现在 README 的 diff 里。
- **零维护**：一个纯标准库 Python 脚本，零依赖、零密钥；快照连续 3 天中断会自动开 issue 报警。

## 数据格式

- `data/YYYY-MM/DD.json` —— `{"source": "litellm", "models": {"<模型id>": {"i": <每token输入价>, "o": <每token输出价>}}}`；一天一文件，git 增量压缩。
- 单价为上游文件的每 token 浮点数；×1,000,000 换算 $/1M tokens。

## 用法

```bash
# clone 一次，之后任意查某天的价格：
python -c "import json; d=json.load(open('data/2026-12/16.json')); print(len(d['models']), '个模型')"
```

## 相关项目（与本项目差异）

- [AgentOps-AI/tokencost](https://github.com/AgentOps-AI/tokencost) —— token 成本**计算库**，不是每日归档。
- [bytedoger/awesome-OpenPrice](https://github.com/bytedoger/awesome-OpenPrice) —— **静态清单**，无历史、无 diff。
- 本仓 —— 全模型空间的**每日快照 + diff + 趋势历史**。

## License

MIT
