# AI Discoverability

量測使用者與 AI 是否找到、引用並推薦你的產品，再根據結果改善現有網站與專案。

[English](README.md) · [Skill](skills/ai-discoverability/SKILL.md) · [評測方法](skills/ai-discoverability/references/measurement.md) · [官方來源](skills/ai-discoverability/references/sources.md)

## 使用 Skill

在專案目錄用 Node.js 22.20 以上版本執行下列指令。使用其他 agent 時，移除 `-a codex`，再從安裝程式選擇。

```bash
npx skills add susuky/ai-discoverability --skill ai-discoverability -a codex
```

把網站與專案交給程式代理：

> 使用 $ai-discoverability 改善 https://example.com 與這個專案。檢查使用者如何找到產品，修正實際遇到的問題。發布後從公開入口查證一項產品主張，並完成主要操作。

Skill 會實際操作公開產品，另列搜尋結果與 AI 推薦情形。若要比較發布前後的差異，可要求用原題重測。

## 量測 AI 是否推薦

離線 CLI 使用 Python 3.10+ 標準庫，準備固定題目、匯入完整真實回答與搜尋結果，統計推薦出現率、有排序依據的前 3／前 5 名出現率及有效分母。回答透過你已有的服務取得；CLI 不呼叫付費 API。

以下指令適用於安裝在專案內的 Codex 技能。在同一個終端機設定一次 `SKILL_DIR`。如果直接在這份原始碼的根目錄操作，改用 `SKILL_DIR=skills/ai-discoverability`。

```bash
SKILL_DIR=.agents/skills/ai-discoverability
```

以 [Productive UI 案例](examples/productive-ui/discovery/)為例，準備四道英文和繁中任務題。請依實際環境填寫服務、模型、搜尋介面與地區。

```bash
python3 "$SKILL_DIR/scripts/evaluate.py" prepare \
  --suite "$SKILL_DIR/evals/productive-ui.json" \
  --run-id task-baseline --provider OpenAI --model "not exposed" \
  --surface "ChatGPT web" --search-mode on --country TW --device desktop \
  --kind ai --stratum task \
  --output .work/evaluation/run.json --prompts .work/evaluation/prompts.md
```

每一題都在目標專案外開新對話，只送出題目本身。工作目錄與專案指引可能已經透露產品名稱。保存完整回答與網址，記錄實際模型及上下文，包含是否帶入私人資料（`private_context`），按[匯入格式](skills/ai-discoverability/references/measurement.md#import-real-observations)判讀推薦與引用。

```bash
python3 "$SKILL_DIR/scripts/evaluate.py" import \
  --run .work/evaluation/run.json --capture captures.json
python3 "$SKILL_DIR/scripts/evaluate.py" report \
  .work/evaluation/run.json --output report.json --markdown report.md
```

| 觀察 | 報表呈現 |
| --- | --- |
| 指定品牌的提問 | 獨立的品牌發現結果 |
| 非品牌與自然任務 | 按收集方法、實際上下文、語言與題型分組，分列推薦出現率與有排序依據的前 3／前 5 |
| 搜尋結果 | 目標排名、已檢查深度、前 3／前 5 的有效分母 |
| 引用 | 回答引用率、逐則引用正確率、審閱覆蓋率與支持／不支持／未審閱筆數 |
| 阻擋、未觀察、未完成 | 保留筆數，依指標排除於分母之外 |

要用原題重測，把上一次的執行紀錄 JSON 傳給 `--suite`，指定新的 `--run-id` 和輸出檔。新檔會沿用題目與目標網址規則，所有觀測欄位都會清空。

[內建題組](skills/ai-discoverability/evals/productive-ui.json)包含六個搜尋關鍵字，以及中英品牌、類別與自然任務題。複製 JSON 就能更換產品或保留自己的原始提問。可用 `--kind search`、`--stratum category`、`--language en`、`--repeats 3` 選擇固定範圍。比較前後結果時，保持 provider、model、surface 與題目組合相同。

## 找出其他工具獲推薦的原因

[補充題組](skills/ai-discoverability/evals/productive-ui-intents.json)收錄另外七個搜尋詞與六道中英文推薦題。用來源索引從回答追到實際引文，再比對同一網址有沒有出現在搜尋結果。

```bash
python3 skills/ai-discoverability/scripts/evaluate.py sources \
  examples/productive-ui/discovery/search-intents.json \
  examples/productive-ui/discovery/recommendation-intents.json \
  --markdown .work/sources.md --output .work/sources.json
```

[看實際來源分析](examples/productive-ui/discovery/SOURCES.md)。索引保留並列和部分排名。推薦的官方網址需能從原始回答、行內連結或來源面板核對才計入命中。僅同名或僅在判讀時補上的網址會標為身分未明，完整回答保留在分母。若答案只排出前兩名，第一名已能計入前 3 和前 5。第三方評測文章歸入引用來源。

## 檢查公開網站

沿用前面的 `SKILL_DIR`，把範例網址換成你的網站。

```bash
python3 "$SKILL_DIR/scripts/audit.py" https://susuky.github.io/productive-ui/ \
  --max-pages 20 --output before.json --markdown before.md
```

發布後用相同參數產生 `after.json` 與 `after.md`。Audit 保存初始 HTML、HTTP、robots、Google／Bing 索引指令、canonical、連結、sitemap 覆蓋及 JSON-LD。專案 sitemap 可用 `--sitemap URL` 指定；單一入口使用 `--max-pages 1`。實際畫面與操作透過瀏覽器檢查。

成功產生報告的退出碼為 0；輸入無效或入口無法取得為 2。問題與爬取範圍保留在報告中。搜尋排名及 AI 推薦使用另外取得的服務觀察。

## 案例與開發

- [四個產品實驗與目錄投稿材料](examples/discovery-study/) · [14 組搜尋與六道推薦題](skills/ai-discoverability/evals/productive-ui-study.json)
- [Productive UI 搜尋結果與推薦原文](examples/productive-ui/discovery/)
- [Scope 離線提案工具的搜尋與推薦案例](examples/scope/)
- [Productive UI 網站檢查](examples/productive-ui/README.md)
- [可重跑的 HTTP 前後對照](examples/fixture-benchmark/README.md)
- [無前文的新手操作](examples/novice-run/cold-20261204/README.md)

```bash
python3 -m unittest discover -s tests -v
python3 tests/run_fixture_benchmark.py
```

暫存輸出放在 `.work/`；永久保留精簡原始觀察與重現輸入。GitHub Actions 採手動執行。[Provider 文件](skills/ai-discoverability/references/providers.md)提供爬蟲控制與已變更網址的通知方法。

## 授權

[MIT](LICENSE) · Copyright 2026 susuky
