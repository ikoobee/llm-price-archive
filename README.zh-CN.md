# llm-price-archive

> 大模型 API 价格每日归档 —— 全厂商价格快照 + 变价追踪，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/llm-price-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

数据越积越值钱：这里是唯一的每日粒度价格历史。模型名与数据为上游原文（英文），故数据区保留原文。

## 今日价格动态

<!-- price-diff:start -->
**2026-12-24** — 5407 priced models tracked (source: litellm)
🆕 **New models: 65** · 📉 **Drops: 6** · 📈 **Increases: 5** · 🚪 Removed: 0

**New models** (top 10 shown)
- `abliteration/abliterated-model-large-flash-v2` — in $1 · out $2/1M
- `abliteration/arlen-1` — in $3 · out $10/1M
- `coreweave/MiniMaxAI/MiniMax-M3` — in $0.23 · out $0.96/1M
- `coreweave/Qwen/Qwen3.6-35B-A3B` — in $0.1 · out $0.89/1M
- `coreweave/Qwen/Qwen3.8-27B` — in $0.2 · out $1.25/1M
- `coreweave/Qwen/Qwen4-35B-A3B` — in $0.06 · out $0.36/1M
- `coreweave/deepseek-ai/DeepSeek-V3.1` — in $0.5 · out $1.5/1M
- `coreweave/deepseek-ai/DeepSeek-V4-Flash-0731` — in $0.06 · out $0.18/1M
- `coreweave/deepseek-ai/DeepSeek-V4-Pro-0813` — in $1.27 · out $3.96/1M
- `coreweave/deepseek-ai/DeepSeek-V4.1-Flash` — in $0.13 · out $0.59/1M

**Price drops**
- `wandb/Qwen/Qwen3.8-27B` — in $0.4→$0.2/1M · out $3→$1.25/1M · −50.0%
- `wandb/deepseek-ai/DeepSeek-V4.1-Flash-1017` — out $1.2→$0.6/1M · −50.0%
- `wandb/deepseek-ai/DeepSeek-V4-Flash-0731` — in $0.13→$0.06/1M · out $0.27→$0.18/1M · −33.3%
- `wandb/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B` — in $0.07→$0.05/1M · out $0.2→$0.16/1M · −20.0%
- `wandb/reflection/Beam-1.0-501B-A23B` — in $0.3→$0.26/1M · −13.3%
- `wandb/deepseek-ai/DeepSeek-V4-Pro-0813` — in $1.31→$1.27/1M · −3.1%

**Price increases**
- `coralbricks/deepseek-v4.1-flash-fast-fp4` — in $0.01→$0.325/1M · out $1.2→$1.3/1M · +3150.0%
- `coralbricks/deepseek-v4.1-flash-fast` — in $0.01→$0.325/1M · out $1.2→$1.3/1M · +3150.0%
- `coralbricks/deepseek-v4.1-flash` — in $0.01→$0.19/1M · out $1.2→$0.6/1M · +1800.0%
- `fireworks_ai/accounts/fireworks/routers/deepseek-v4p1-flash-1214-flex` — out $0.3→$0.6/1M · +100.0%
- `fireworks_ai/accounts/fireworks/routers/deepseek-v4p1-flash-1214-flex-spot` — out $0.15→$0.3/1M · +100.0%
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
