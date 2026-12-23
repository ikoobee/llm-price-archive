# llm-price-archive

> Daily snapshots of LLM API prices across all major providers — new models, price drops and increases, tracked automatically every day.

![daily workflow](https://github.com/ikoobee/llm-price-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- price-diff:start -->
**2026-12-23** — 5342 priced models tracked (source: litellm)
🆕 **New models: 9** · 📉 **Drops: 1** · 📈 **Increases: 2** · 🚪 Removed: 0

**New models**
- `anthropic_google_cloud/claude-opus-5-6` — in $4 · out $20/1M
- `anthropic_google_cloud/claude-sonnet-5-6` — in $2 · out $10/1M
- `azure/gpt-image-2.6-flare` — in $5 · out —/1M
- `azure/gpt-image-2.6-sunburst` — in $5 · out —/1M
- `mistral/deepseek-v4-1-flash-1214` — in $0.3 · out $1.2/1M
- `vertex_ai/claude-opus-5-6` — in $4 · out $20/1M
- `vertex_ai/claude-opus-5-6@default` — in $4 · out $20/1M
- `vertex_ai/claude-sonnet-5-6` — in $2 · out $10/1M
- `vertex_ai/claude-sonnet-5-6@default` — in $2 · out $10/1M

**Price drops**
- `databricks/system.ai.claude-sonnet-5-6` — in $2→$2/1M · out $10→$10/1M · −0.0%

**Price increases**
- `databricks/system.ai.gemini-helium` — in $1.5→$1.5/1M · out $7.5→$7.5/1M · +0.0%
- `databricks/system.ai.claude-opus-5-6` — in $4→$4/1M · out $20→$20/1M · +0.0%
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
