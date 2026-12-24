# llm-price-archive

> Daily snapshots of LLM API prices across all major providers — new models, price drops and increases, tracked automatically every day.

![daily workflow](https://github.com/ikoobee/llm-price-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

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

> Rules: every priced model from the [LiteLLM community price file](https://github.com/BerriAI/litellm/blob/main/model_prices_and_context_window.json) (5,000+ models, all providers), snapshotted daily; diff vs the previous snapshot.
> Fallback source: [OpenRouter public API](https://openrouter.ai/api/v1/models). Both keyless — no approval, no rate-limit games. Prices are list prices per **1M tokens** (text in/out).

## Why this exists

- **Price history is the asset**: "model X dropped 40% in 6 months" is a story you can only tell if someone recorded it daily. This repo does exactly that — one JSON snapshot per day under [data/](data/), queryable with any JSON tool.
- **Spot changes the day they happen**: new model launches and silent repricings show up in the README diff within a day.
- **Zero maintenance**: one pure-stdlib Python script, no dependencies, no API keys; a watchdog opens an issue automatically if snapshots stop for 3 days.

## Data format

- `data/YYYY-MM/DD.json` — `{"source": "litellm", "models": {"<model-id>": {"i": <per-token in>, "o": <per-token out>}}}`; one file per day, git delta-compressed.
- Prices are per-token floats from the upstream file; multiply by 1,000,000 for $/1M tokens.

## Use it

```bash
# clone once, then any day's prices:
python -c "import json; d=json.load(open('data/2026-12/14.json')); print(len(d['models']), 'models')"
```

## Related work (and how this differs)

- [AgentOps-AI/tokencost](https://github.com/AgentOps-AI/tokencost) — a *calculator library* for token costs, not an archive of daily changes.
- [bytedoger/awesome-OpenPrice](https://github.com/bytedoger/awesome-OpenPrice) — a *static curated list*, no history, no diffs.
- This repo — **daily snapshots + diffs + trend history** over the full model space.

## License

MIT
