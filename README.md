# llm-price-archive

> Daily snapshots of LLM API prices across all major providers — new models, price drops and increases, tracked automatically every day.

![daily workflow](https://github.com/ikoobee/llm-price-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- price-diff:start -->
**2027-01-02** — 5641 priced models tracked (source: litellm)
🆕 **New models: 0** · 📉 **Drops: 0** · 📈 **Increases: 6** · 🚪 Removed: 0

**Price increases**
- `gemini/gemini-3.7-flash` — in $0.75→$1.5/1M · out $3.75→$7.5/1M · +100.0%
- `opencode/gemini-3.7-flash` — in $0.75→$1.5/1M · out $3.75→$7.5/1M · +100.0%
- `opencode/gemini-3.6-flash` — in $0.75→$1.5/1M · out $3.75→$7.5/1M · +100.0%
- `opencode/gemini-3.8-flash-tts` — in $0.5→$1/1M · out $9→$18/1M · +100.0%
- `opencode/gemini-3.8-flash` — in $0.75→$1.5/1M · out $3.75→$7.5/1M · +100.0%
- `opencode/gemini-3.8-flash-lite-tts` — in $0.5→$1/1M · out $6→$12/1M · +100.0%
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
