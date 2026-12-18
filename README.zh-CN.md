# llm-price-archive

> 大模型 API 价格每日归档 —— 全厂商价格快照 + 变价追踪，每天通过 GitHub Actions 自动更新。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/llm-price-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

数据越积越值钱：这里是唯一的每日粒度价格历史。模型名与数据为上游原文（英文），故数据区保留原文。

## 今日价格动态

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
