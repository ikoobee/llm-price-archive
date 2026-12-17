# llm-price-archive

> 大模型 API 价格每日归档 —— 全厂商价格快照 + 变价追踪，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/llm-price-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

数据越积越值钱：这里是唯一的每日粒度价格历史。模型名与数据为上游原文（英文），故数据区保留原文。

## 今日价格动态

<!-- price-diff:start -->
**2026-12-17** — 5264 priced models tracked (source: litellm)
🆕 **New models: 59** · 📉 **Drops: 15** · 📈 **Increases: 30** · 🚪 Removed: 2

**New models** (top 10 shown)
- `anthropic_google_cloud/claude-fable-5` — in $10 · out $50/1M
- `anthropic_google_cloud/claude-fable-5-1` — in $10 · out $50/1M
- `anthropic_google_cloud/claude-fable-5-2` — in $8 · out $40/1M
- `anthropic_google_cloud/claude-haiku-4-5-20251001` — in $1 · out $5/1M
- `anthropic_google_cloud/claude-haiku-5-5` — in $0.1 · out $0.5/1M
- `anthropic_google_cloud/claude-mythos-5` — in $10 · out $50/1M
- `anthropic_google_cloud/claude-mythos-5-1` — in $10 · out $50/1M
- `anthropic_google_cloud/claude-mythos-5-2` — in $8 · out $40/1M
- `anthropic_google_cloud/claude-opus-4-5-20251101` — in $5 · out $25/1M
- `anthropic_google_cloud/claude-opus-4-6` — in $5 · out $25/1M

**Price drops** (top 10 by relative change)
- `empiriolabs/nova-pro-1-0` — in $2.4→$0.9/1M · out $9.6→$3.6/1M · −62.5%
- `empiriolabs/qwen3-5-omni-plus` — in $2.8→$1.4/1M · out $16.6→$8.3/1M · −50.0%
- `typesafe/jev-preview` — in $0.042→$0.021/1M · −50.0%
- `empiriolabs/qwen3-8-omni-flash` — in $0.3→$0.15/1M · out $0.94→$0.47/1M · −50.0%
- `empiriolabs/qwen3-5-omni-flash` — in $0.8→$0.4/1M · out $4.4→$2.2/1M · −50.0%
- `empiriolabs/skylark-embedding-vision` — in $0.25→$0.16/1M · −36.0%
- `empiriolabs/fugu-ultra-v1-0` — in $7.5→$5/1M · out $45→$30/1M · −33.3%
- `sail/moonshotai/Kimi-K3` — in $2.5→$1.5/1M · out $12.5→$10/1M · −20.0%
- `baseten/deepseek-ai/DeepSeek-V4.1-Flash-1214` — in $0.3→$0.25/1M · out $1.2→$1/1M · −16.7%
- `empiriolabs/seed-2-0-lite` — in $0.31→$0.27/1M · out $2.5→$2.15/1M · −12.9%

**Price increases** (top 10 by relative change)
- `meta/muse-ember-1.1` — in $0→$0.07/1M · out $0→$0.35/1M · +100.0%
- `empiriolabs/qwen3-5-27b` — in $0.086→$0.13/1M · out $0.688→$1/1M · +51.2%
- `empiriolabs/qwen3-5-122b-a10b` — in $0.115→$0.17/1M · out $0.917→$1.35/1M · +47.8%
- `empiriolabs/qwen3-5-397b-a17b` — in $0.172→$0.25/1M · out $1.032→$1.5/1M · +45.3%
- `sail/zai-org/GLM-5.3-Flash` — out $0.35→$0.5/1M · +42.9%
- `empiriolabs/seed-2-0-code` — in $0.4→$0.55/1M · out $2.4→$3.3/1M · +37.5%
- `empiriolabs/text-embedding-v4` — in $0.07→$0.088/1M · +25.7%
- `empiriolabs/tongyi-embedding-vision-plus` — in $0.09→$0.113/1M · +25.6%
- `empiriolabs/tongyi-embedding-vision-flash` — in $0.09→$0.113/1M · +25.6%
- `empiriolabs/mistral-small-4` — in $0.15→$0.188/1M · out $0.6→$0.75/1M · +25.3%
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
