# Flagship Five Workbenches — 獨立冷啟動基準（Cold-Start Baseline）

建立時間：2026-12-19 UTC。本資料集依共同 `WORKING_PLAN.md` §6 規則，為 Productive UI Waves 13–29 新公開的五個旗艦工作台建立**獨立冷啟動基準系列**，不混入原四產品系列（`examples/discovery-study/`）。

## 目標產品入口（皆經線上實測 HTTP 200）

1. **Biometric Cockpit** — `https://susuky.github.io/productive-ui/apps/biometric-cockpit/`
2. **Spec Atlas** — `https://susuky.github.io/productive-ui/apps/spec-atlas/`
3. **Plan Foundry** — `https://susuky.github.io/productive-ui/apps/plan-foundry/`
4. **Pulse Queue** — `https://susuky.github.io/productive-ui/apps/pulse-queue/`
5. **Audit Lens** — `https://susuky.github.io/productive-ui/apps/audit-lens/`

## 技術可發現性即時稽核結果（`audit-live.json`）

- 實測工具：`python3 skills/ai-discoverability/scripts/audit.py <url> --max-pages 1 --check-llms-txt`
- 結果：**5 / 5 頁面皆 HTTP 200、`0` 項 findings**，且每頁皆具備 canonical、JSON-LD 結構化資料、OpenGraph/Twitter 標籤與可存取的 `llms.txt`（HTTP 200）。

## 固定冷啟動評測題庫與未觀測 Trial 範本

- `suite.json`：15 題固定題庫（5 題品牌搜尋 + 5 題非品牌類別搜尋 + 5 題英／繁中非品牌 AI 推薦問句）。
- `prepared-search-google.json`：由 `evaluate.py prepare` 凍結之 Google Web Search 未觀測 trial（10 題 `kind=search`）。
- `prepared-ai-gemini.json`：由 `evaluate.py prepare` 凍結之未登入 Gemini 未觀測 trial（5 題 `kind=ai`）。
- 所有未觀測 trial 均保留空白等待後續真實外部 SERP／未登入 AI 回答匯入（`evaluate.py import`），不捏造外部排名或推薦率。

## 重現與驗證指令

```bash
python3 skills/ai-discoverability/scripts/evaluate.py report examples/strategies/flagship-five-cold-start/prepared-search-google.json
python3 skills/ai-discoverability/scripts/evaluate.py report examples/strategies/flagship-five-cold-start/prepared-ai-gemini.json
python3 skills/ai-discoverability/scripts/evaluate.py sources examples/strategies/flagship-five-cold-start/prepared-ai-gemini.json
```
