# AI Discoverability

**AI Discoverability 是給程式代理使用的開源 SEO、AEO 與 GEO 技能。** 追查搜尋結果或 AI 回答為何選了其他產品，改善讓訪客卡住的頁面或操作，再實測結果。

[AI 是推薦你的產品，還是只提到名字？](examples/strategies/mention-or-recommendation/) 用兩個實際案例核對原始回答與引用，找出哪個操作缺少來源支持。

[English](README.md) · [Skill](skills/ai-discoverability/SKILL.md) · [策略方法](skills/ai-discoverability/references/strategy.md) · [評測方法](skills/ai-discoverability/references/measurement.md) · [官方來源](skills/ai-discoverability/references/sources.md)

## 使用 Skill

在專案目錄用 Node.js 22.20 以上版本安裝[目前維護的版本](skills/ai-discoverability/)。若[第三方目錄連到的版本](examples/strategies/mention-or-recommendation/study.md#which-skill-does-the-directory-link-to)缺少 [evaluate.py](skills/ai-discoverability/scripts/evaluate.py)，也可用下列指令安裝。使用其他 agent 時，移除 `-a codex`，再從安裝程式選擇。

```bash
npx skills add susuky/ai-discoverability --skill ai-discoverability -a codex
```

把網站與專案交給程式代理：

> 使用 $ai-discoverability 改善 https://example.com 與這個專案。檢查使用者如何找到產品，修正實際遇到的問題。發布後從公開入口查證一項產品主張，並完成主要操作。

Skill 會實際操作公開產品，另列搜尋結果與 AI 推薦情形。若要比較發布前後的差異，可要求用原題重測。

## 把曝光問題改成可使用的入口

直接描述你想改善的結果：

> 工具已經能用，但有相同需求的人一直選到其他產品。找出他們在哪裡失去線索，追查競品被推薦的來源，再改善入口和範例，讓新使用者能完成工作。

Skill 會實際操作公開入口，分別搜尋品牌與用途，追查推薦所引用的原始頁面，再修改造成問題的路徑、描述、範例或產品流程。[策略方法](skills/ai-discoverability/references/strategy.md)涵蓋首次公開、同名產品、多語言及競品比較。

獨立的證據檢查指令會讀取主張與連結來源，確認來源含有預期內容。使用 Python 3.10+，透過一般 HTTP 取得頁面。

```bash
python3 .agents/skills/ai-discoverability/scripts/evidence.py https://susuky.github.io/productive-ui/apps/recall/ --claim 'two French flashcards' --source french.csv --evidence 'le sentier,小徑'
```

接著開啟原始來源並操作範例，保留實際輸入、輸出與使用路徑。

## 量測 AI 是否推薦

### 重播一份真實回答

在這份原始碼的根目錄用 Python 3.10+ 執行下列指令，也能直接[查看推薦項目和七筆引用判讀](examples/strategies/after/answers-sources.md#recall-one-r1)。

```bash
python3 skills/ai-discoverability/scripts/evaluate.py sources \
  examples/strategies/after/recall-answers.json --markdown .work/recall.md
```

打開 `.work/recall.md`。Gemini 選了 **Anki**。`Target=no` 表示這項推薦不是本次追蹤的 **Recall**。即使原句明確推薦，沒有擷取到官方目的地時，身分仍可能是 `unresolved`；確認命中為零不代表只有提及。引用第 2 與第 4 筆指向同一頁手冊，該頁說明 CSV 欄位對應，卻沒提到 iPhone 的匯入步驟。[核對兩項說法，並在 Recall 實際操作](examples/strategies/mention-or-recommendation/)。

### 收集新回答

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
python3 "$SKILL_DIR/scripts/evaluate.py" sources \
  .work/evaluation/run.json \
  --markdown .work/sources.md --output .work/sources.json
```

沿用上面建立的執行紀錄；在它後面加上另一份已儲存紀錄，就能一起比對搜尋結果及 AI 回答。[看實際來源分析](examples/productive-ui/discovery/SOURCES.md)。索引保留並列和部分排名。推薦的官方網址需能從原始回答、行內連結或來源面板核對才計入命中。與目標同名而無網址、或網址未出現在原始回答中的項目，標為身分未明；其他名字的無網址項目仍保留原名，未確認其產品入口。完整回答保留在分母。若答案只排出前兩名，第一名已能計入前 3 和前 5。第三方評測文章歸入引用來源。

## 檢查公開網站

沿用前面的 `SKILL_DIR`，把範例網址換成你的網站。

```bash
python3 "$SKILL_DIR/scripts/audit.py" https://susuky.github.io/productive-ui/ \
  --max-pages 20 --output before.json --markdown before.md
```

發布後用相同參數產生 `after.json` 與 `after.md`。Audit 保存初始 HTML、HTTP、robots、Google／Bing 索引指令、canonical、重複標題與 meta description、OpenGraph／Twitter 網址驗證、連結、sitemap 覆蓋及 JSON-LD。專案 sitemap 可用 `--sitemap URL` 指定；單一入口使用 `--max-pages 1`；若需觀測 `/llms.txt` 可加上選用的 `--check-llms-txt`（404 不誤報，回報相對連結數並於 HTTP 200 回傳 HTML soft-404 時提醒）。實際畫面與操作透過瀏覽器檢查。

成功產生報告的退出碼為 0；輸入無效或入口無法取得為 2。問題與爬取範圍保留在報告中。搜尋排名及 AI 推薦使用另外取得的服務觀察。

## 可重播的研究

[第一輪策略比較](examples/strategy-benchmark/README.md)保留三種陌生產品、三個條件共九份獨立交付。候選版對正式版的偏好結果為 **0／3**，對無 Skill 為 **1／3**。原始網站、實際產出、來源核對及匿名判決均保留。[第二輪研究](examples/strategy-benchmark/second/)改用三個不同產品，修訂候選版對正式版與無 Skill 均取得 **2／3 匿名偏好**，三項功能門檻通過。受測指令已納入 Skill；Court Score 的落敗及全部初次交付持續保留。

[四產品策略研究](examples/strategies/README.md)從真實搜尋與推薦來源追到可操作範例。[評測器案例](examples/strategies/evaluator/README.md)保留原始輸入、修正前輸出與分母差異。[新產品冷啟動](examples/cold-start/README.md)為每款工具保留獨立固定問題與第一個可觀察結果。

[公開改版後觀察](examples/strategies/after/README.md)保存原四產品固定後測、新工具獨立上市基準、GitHub 儲存庫名次及 13 份獨立代理回答。原四產品搜尋命中 0／20、Gemini 推薦 0／9；實際公開操作、逐項來源判讀與匯出檔案一併保留。

[發布審查](examples/independent-review/joint-release/review.md)與[陌生句型複驗](examples/independent-review/joint-final-recheck/review.md)保留原始失敗。[目前修正與重播](examples/independent-review/joint-final-recheck/fixes/README.md)涵蓋來源、網站地圖與收題前詞義判定。[產品識別邊界修正](examples/independent-review/joint-identifier-acceptance/fixes/README.md)重播獨立提出的網域、路徑及中文 Repository 案例，90 個測試通過。

三位新審查代理另外提供了作者未見過的英文、繁中引用與 HTTP 案例。[重播原始失敗、修正結果及獨立證據檢查](examples/independent-review/urls-and-evidence/)。

[公開版獨立安裝驗收](examples/independent-review/joint-standalone-acceptance/review.md)通過三道既有檢查、20 份歷史紀錄重播，以及陌生產品的完整 CLI 流程。[原先跨專案重播失敗與修正](examples/independent-review/joint-release-gate/)保留供重現。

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
