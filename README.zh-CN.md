# llm-price-archive

> 大模型 API 价格每日归档 —— 全厂商价格快照 + 变价追踪，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/llm-price-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

数据越积越值钱：这里是唯一的每日粒度价格历史。模型名与数据为上游原文（英文），故数据区保留原文。

## 今日价格动态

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
