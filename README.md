# SillyTavern Sovereign Clean-Prose Presets (EN & 中文酒馆零说教高张力预设)

> Tuned Chat Completion presets for **SillyTavern** designed specifically for **natively abliterated (uncensored) models**—eliminating 3,000-token jailbreak bloat so your characters keep sharp subtext, natural pacing, and deep long-term memory.

---

## Included Presets

1. **`presets/NoLimitAI-SillyTavern-CN-Literary.json`（中文·电影级留白与成人高张力预设）**
   - 专为 `nolimit-glm-pro` 与 `nolimit-v4-pro` 调校（`Temperature: 0.92`, `Frequency Penalty: 0.15`）。
   - 严禁模型替玩家（`{{user}}`）说话、严禁大团圆强行升华、严禁跳出角色说教，专注眼神、呼吸与潜台词拉扯。
2. **`presets/NoLimitAI-SillyTavern-EN-Sovereign.json` (English · Slow-Burn & Dark Fiction Preset)**
   - Built for mature slow-burn romance, gothic/cyberpunk intrigue, and complex multi-character RPG state tracking without purple-prose slop.

---

## 60-Second Setup in SillyTavern

1. Open SillyTavern → **API Connections (Plug Icon)**:
   - **API**: `Chat Completion`
   - **Chat Completion Source**: `Custom (OpenAI-compatible)`
   - **Custom Endpoint (Base URL)**: `https://api.nolimitaihub.com/v1`
   - **Custom API Key**: Grab a zero-log key at [nolimitaihub.com](https://nolimitaihub.com) (10 free turns in browser without signup + 30 free credits on sign-in; supports 0-KYC USDT-TRC20).
   - **Model ID**: `nolimit-glm-pro` (literary roleplay) or `nolimit-v4-pro` (deep lore & JSON trackers).
2. Open **AI Response Configuration (Sliders Icon)** → click **Import Preset** → select either JSON file from `presets/`.

## License
MIT
