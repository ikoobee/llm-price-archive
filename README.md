# llm-price-archive

> Daily snapshots of LLM API prices across all major providers — new models, price drops and increases, tracked automatically every day.

![daily workflow](https://github.com/ikoobee/llm-price-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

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
