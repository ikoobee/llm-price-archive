# llm-price-archive

> 大模型 API 价格每日归档 —— 全厂商价格快照 + 变价追踪，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/llm-price-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

数据越积越值钱：这里是唯一的每日粒度价格历史。模型名与数据为上游原文（英文），故数据区保留原文。

## 今日价格动态

<!-- price-diff:start -->
**2026-12-22** — 5333 priced models tracked (source: litellm)
🆕 **New models: 37** · 📉 **Drops: 0** · 📈 **Increases: 3** · 🚪 Removed: 1

**New models** (top 10 shown)
- `anthropic.claude-opus-5-6` — in $4 · out $20/1M
- `anthropic.claude-sonnet-5-6` — in $2 · out $10/1M
- `azure_ai/claude-opus-5-6` — in $4 · out $20/1M
- `azure_ai/claude-sonnet-5-6` — in $2 · out $10/1M
- `bedrock/claude_platform/claude-opus-5-6` — in $4 · out $20/1M
- `bedrock/claude_platform/claude-sonnet-5-6` — in $2 · out $10/1M
- `bedrock/us-gov-east-1/anthropic.claude-opus-5-6` — in $4.8 · out $24/1M
- `bedrock/us-gov-east-1/anthropic.claude-sonnet-5-6` — in $2.4 · out $12/1M
- `bedrock/us-gov-west-1/anthropic.claude-opus-5-6` — in $4.8 · out $24/1M
- `bedrock/us-gov-west-1/anthropic.claude-sonnet-5-6` — in $2.4 · out $12/1M

**Price increases**
- `fireworks_ai/accounts/fireworks/routers/glm-5p3-flash-ultrafast` — in $0.15→$0.375/1M · out $0.5→$1.25/1M · +150.0%
- `azure/eu/gpt-6.3-astra` — in $8.8→$9.6/1M · out $44→$48/1M · +9.1%
- `azure/apac/gpt-6.3-astra` — in $8.8→$9.6/1M · out $44→$48/1M · +9.1%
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
