# llm-price-archive

> Daily snapshots of LLM API prices across all major providers — new models, price drops and increases, tracked automatically every day.

![daily workflow](https://github.com/ikoobee/llm-price-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- price-diff:start -->
**2026-12-25** — 5534 priced models tracked (source: litellm)
🆕 **New models: 132** · 📉 **Drops: 16** · 📈 **Increases: 1** · 🚪 Removed: 5

**New models** (top 10 shown)
- `empiriolabs/ernie-5-5-flash-preview` — in $0.21 · out $0.8475/1M
- `empiriolabs/ernie-light-dt-1-0` — in $0.8475 · out $2.955/1M
- `empiriolabs/fugu-max-v2-0` — in $1 · out $4.5/1M
- `empiriolabs/muse-glimmer-1-5-30b` — in $0.15 · out $0.6/1M
- `empiriolabs/unlimited-ocr-2` — in $0.15 · out $0.6/1M
- `empiriolabs/unlimited-svg` — in $0.3 · out $1.2/1M
- `fireworks_ai/accounts/fireworks/models/glm-5p4` — in $1.4 · out $4.4/1M
- `in.anthropic.claude-haiku-4-5-20251001-v1:0` — in $1.1 · out $5.5/1M
- `oathbreaker/oathbreaker-glm-5.4` — in $3 · out $4/1M
- `opencode/amazon-ergo-1.0` — in $1.1 · out $3.3/1M

**Price drops** (top 10 by relative change)
- `empiriolabs/perplexity-advanced-deep-research` — in $12→$3/1M · out $60→$12/1M · −75.0%
- `inferenceapis/openai/gpt-oss-120b` — in $0.2→$0.05/1M · out $0.8→$0.22/1M · −72.5%
- `inferenceapis/gpt-oss-120b` — in $0.2→$0.05/1M · out $0.8→$0.22/1M · −72.5%
- `inferenceapis/deepseek-flash` — in $0.4→$0.13/1M · out $1.6→$0.39/1M · −67.5%
- `inferenceapis/deepseek-v4.1-flash` — in $0.4→$0.13/1M · out $1.6→$0.39/1M · −67.5%
- `inferenceapis/deepseek-ai/DeepSeek-V4.1-Flash` — in $0.4→$0.13/1M · out $1.6→$0.39/1M · −67.5%
- `empiriolabs/perplexity-deep-research` — in $4.8→$3/1M · out $19→$12/1M · −36.8%
- `inferenceapis/glm-5.3` — in $1.82→$1.64/1M · out $5.72→$5.15/1M · −9.9%
- `inferenceapis/zai-org/GLM-5.3` — in $1.82→$1.64/1M · out $5.72→$5.15/1M · −9.9%
- `inferenceapis/deepseek-ai/DeepSeek-V4-Pro-0813` — in $1.72→$1.7/1M · out $5.15→$3.4/1M · −1.2%

**Price increases**
- `opencode_go/qwen3.8-flash` — out $0.47→$0.47/1M · +0.0%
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
