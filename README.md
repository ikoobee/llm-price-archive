# llm-price-archive

> Daily snapshots of LLM API prices across all major providers — new models, price drops and increases, tracked automatically every day.

![daily workflow](https://github.com/ikoobee/llm-price-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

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
