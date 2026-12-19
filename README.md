# llm-price-archive

> Daily snapshots of LLM API prices across all major providers — new models, price drops and increases, tracked automatically every day.

![daily workflow](https://github.com/ikoobee/llm-price-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- price-diff:start -->
**2026-12-19** — 5294 priced models tracked (source: litellm)
🆕 **New models: 8** · 📉 **Drops: 1** · 📈 **Increases: 1** · 🚪 Removed: 0

**New models**
- `databricks/databricks-deepseek-v4-1-flash-1214-fast` — in $0.5 · out $2/1M
- `fireworks_ai/accounts/fireworks/routers/deepseek-v4p1-flash-1214-flex-spot` — in $0.0375 · out $0.15/1M
- `gemini/gemini-4-helium-eap` — in $1.5 · out $7.5/1M
- `gemini/gemini-helium` — in $1.5 · out $7.5/1M
- `github_copilot/gemini-helium` — in $1.5 · out $7.5/1M
- `vertex_ai/gemini-helium` — in $1.5 · out $7.5/1M
- `wandb/Qwen/Qwen4-35B-A3B` — in $0.06 · out $0.36/1M
- `wandb/deepseek-ai/DeepSeek-V4.1-Flash-1214` — in $0.15 · out $0.6/1M

**Price drops**
- `databricks/databricks-deepseek-v4-1-flash-1214` — in $0.3→$0.25/1M · out $1.2→$1/1M · −16.7%

**Price increases**
- `databricks/system.ai.gpt-6-3-astra` — in $8→$8/1M · out $40→$40/1M · +0.0%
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
