# llm-price-archive

> Daily snapshots of LLM API prices across all major providers — new models, price drops and increases, tracked automatically every day.

![daily workflow](https://github.com/ikoobee/llm-price-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- price-diff:start -->
**2026-12-18** — 5286 priced models tracked (source: litellm)
🆕 **New models: 22** · 📉 **Drops: 1** · 📈 **Increases: 1** · 🚪 Removed: 0

**New models** (top 10 shown)
- `crusoe/Qwen/Qwen3.8-27B` — in $0.25 · out $2/1M
- `crusoe/deepseek-ai/DeepSeek-V4.1-Flash` — in $0.29 · out $1.2/1M
- `crusoe/deepseek-ai/DeepSeek-V4.1-Flash-1214` — in $0.29 · out $1.2/1M
- `crusoe/google/gemma-4-31b-it` — in $0.14 · out $0.4/1M
- `crusoe/nvidia/NVIDIA-Nemotron-3.5-Super-VL` — in $0.1 · out $0.4/1M
- `crusoe/nvidia/Nemotron-3-Nano-Omni-Reasoning-30B-A3B` — in $0.3 · out $1.83/1M
- `crusoe/nvidia/Nemotron-3.5-Lightning-30B-A3B` — in $0.05 · out $0.2/1M
- `crusoe/zai-org/GLM-5.3` — in $1.4 · out $4.4/1M
- `crusoe/zai-org/GLM-5.3-Flash` — in $0.15 · out $0.5/1M
- `crusoe/zai-org/GLM-5.4` — in $1.4 · out $4.4/1M

**Price drops**
- `crusoe/openai/gpt-oss-120b` — in $0.8→$0.05/1M · out $0.8→$0.25/1M · −68.8%

**Price increases**
- `novita/qwen/qwen-mt-plus` — in $0.25→$0.259/1M · out $0.75→$0.775/1M · +3.6%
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
