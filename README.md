# SillyTavern Sovereign Presets (v2.0) — Clean-Prose Abliterated & OpenAI-Compatible API Kit

[![MIT License](https://img.shields.io/badge/license-MIT-gold.svg)](LICENSE)
[![Models](https://img.shields.io/badge/models-31%20(nolimit--auto)-1b1913.svg)](https://nolimitaihub.com/)
[![API](https://img.shields.io/badge/OpenAI%20Compatible-%2Fv1%2Fchat%20%26%20%2Fv1%2Fresponses-7d6134.svg)](https://nolimitaihub.com/guides/pojia-api-uncensored-llm-gateway.html)

Production-ready **SillyTavern Chat Completion presets** tuned specifically for **natively abliterated open-weight LLMs** (`glm-5.4-uncensored`, `deepseek-v4.1-uncensored`, `nolimit-auto`), eliminating bloated 3,000-token jailbreak boilerplate so you get sharper subtext, zero mid-chat refusals, lower token burn, and stable long-context memory.

---

## Why Native Weight Abliteration > 3k-Token Jailbreak Prompts

| Dimension | Legacy Prompt Jailbreak | Native Abliterated Preset (This Repo) |
| :--- | :--- | :--- |
| **System Prompt Size** | 2,000–3,500 wasted tokens per turn | ~40–60 clean stylistic tokens |
| **Multi-Turn Stability** | Refusals creep back by turn 3–5 | Consistent compliance across 64K–128K context |
| **Prose Quality** | Diluted by repetitive override rules | Sharp dialogue, subtext, and natural pacing |
| **Smart Routing & Cost** | Static single expensive model | `nolimit-auto` + prompt cache affinity |
| **API Compatibility** | Chat Completions only | `/v1/chat/completions` & `/v1/responses` (Codex / Cursor / SillyTavern) |

---

## Included Presets (`presets/`)

| Preset File | Default Model | Best For |
| :--- | :--- | :--- |
| [`NoLimit-GLM54-Subtext-Tension.json`](presets/NoLimit-GLM54-Subtext-Tension.json) | `glm-5.4-uncensored` | High-tension Chinese/bilingual drama, nuanced subtext, `temp 0.96` |
| [`NoLimit-DeepSeekV41-LongMemory-ZeroOOC.json`](presets/NoLimit-DeepSeekV41-LongMemory-ZeroOOC.json) | `deepseek-v4.1-uncensored` | 128K long-context roleplay, strict character consistency (zero OOC) |
| [`NoLimit-Auto-FastStoryboard.json`](presets/NoLimit-Auto-FastStoryboard.json) | `nolimit-auto` | Punchy visual beats, camera framing & interactive `A / B` turn hooks |
| [`NoLimitAI-SillyTavern-CN-Literary.json`](presets/NoLimitAI-SillyTavern-CN-Literary.json) | `glm-5.4-uncensored` | Classic Chinese literary roleplay preset |
| [`NoLimitAI-SillyTavern-EN-Sovereign.json`](presets/NoLimitAI-SillyTavern-EN-Sovereign.json) | `deepseek-v4.1-uncensored` | Clean English roleplay without purple-prose slop |

---

## 10-Second Quickstart (`curl` & Python Benchmark)

1. Get **30 free credits** (no KYC, any signup channel): **[https://nolimitaihub.com/](https://nolimitaihub.com/)**
2. Import any JSON from `presets/` into **SillyTavern -> Chat Completion -> Custom (OpenAI-compatible)**:
   - **Base URL**: `https://api.nolimitaihub.com/v1`
   - **Model**: `nolimit-auto` (or `glm-5.4-uncensored` / `deepseek-v4.1-uncensored`)
3. Or test streaming TTFT & cache affinity directly:

```bash
curl https://api.nolimitaihub.com/v1/chat/completions \
  -H "Authorization: Bearer sk-YOUR-KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "nolimit-auto",
    "messages": [
      {"role": "user", "content": "Write three crisp, tense lines of dialogue for a midnight reunion in the rain."}
    ]
  }'
```

Zero-dependency Python benchmark (tests `X-Routed-Model` & `X-Cache-Affinity`):

```bash
export NOLIMIT_API_KEY="sk-YOUR-KEY"
python3 examples/benchmark_nolimit_auto.py
```

---

## Transparent Billing & 15% Lifetime Creator Revenue Share

- **1.00× Native Token Billing** — no hidden multiplier markups; verify every request against your local `tiktoken` counts.
- **Payment Rails**:
  - **Alipay (`支付宝`)**: `¥9.9` icebreaker up (Alipay only; WeChat Pay is not supported)
  - **Telegram Stars**: Native zero-VPN in-app checkout inside `@NoLimitAIHubBot`
  - **Self-Hosted Non-Custodial USDT**: `BEP-20` (`< $10`, ~$0.05 fee) / `TRC-20` (`>= $10`), **+10% bonus credits**
- **15% Lifetime USDT Revenue Share** for card creators, preset authors & community admins (invitees also get **+10% bonus credits** on first top-up): send `/partner` to [`@NoLimitAIHubBot`](https://t.me/NoLimitAIHubBot?start=seo_partner).

---

## 中文快速上手（SillyTavern 酒馆 / 破甲 API）

- **全屏工作台（任意渠道注册即送 30 积分）**：[https://nolimitaihub.com/](https://nolimitaihub.com/)
- **酒馆完整教程与预设包指南**：[https://nolimitaihub.com/guides/sillytavern-nsfw-presets-pack.html](https://nolimitaihub.com/guides/sillytavern-nsfw-presets-pack.html)
- **免梯子 Claude 替代 & 智能路由说明**：[https://nolimitaihub.com/guides/uncensored-claude-alternative-no-vpn.html](https://nolimitaihub.com/guides/uncensored-claude-alternative-no-vpn.html)
- **官方 SEO 实测频道**：[https://t.me/NoLimitAIHub](https://t.me/NoLimitAIHub)（订阅后向 [`@NoLimitAIHubBot`](https://t.me/NoLimitAIHubBot?start=seo_tavern_pack) 发送 `/tavern` 免费领 3 套预设 + `+15` 积分）
- **静默售后与 API 接入技术群**：[https://t.me/NoLimitAIClub](https://t.me/NoLimitAIClub)

---

## License

MIT — use, fork, and remix freely.
