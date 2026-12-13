# AI Discoverability 公開版獨立驗收

**通過（pass）**　[固定公開版本 335d06c](https://github.com/susuky/ai-discoverability/tree/335d06cd824491026cf7d517622b4985785f83a9) ｜ 2026-12-13 UTC

在只含 ai-discoverability 的父目錄重新從 GitHub 取得固定版本。另一空目錄依 README 透過 npx 安裝公開技能，以安裝後的 .agents/skills/ai-discoverability/scripts/evaluate.py 完成自選操作，另外將同一支 CLI 指向公開版的全部歷史輸入。Node 24.15.0、npm 11.12.1、Python 3.12.12。路徑及執行版本見 [環境紀錄](raw/environment.txt) 和 [安裝輸出](raw/install.stdout)。

## 公開命令與歷史資料

| 執行項目 | 退出碼 | 實際結果 |
| --- | ---: | --- |
| python3 -m unittest discover -s tests -v | 0 | [90 項通過](raw/unittest.stderr) |
| python3 tests/run_fixture_benchmark.py | 0 | [本機 HTTP 案例](raw/fixture.stdout)從 4 項修正、4 項複核、2 項錯誤降至空集合 |
| python3 examples/independent-review/recheck/replay.py | 0 | [20 份 run 重播](raw/replay.stdout)，匯入後各觀測與原始內容相符 |
| 安裝版 CLI 對 20 份公開 run 再執行 report | 0 | [重新產生的逐組分母](raw/history.md)與原始紀錄核對相符 |

公開版本的 [Check 工作流程](raw/workflow.yml) 設為手動觸發，列有上表前三條原定命令。Productive UI 的 14 個搜尋字串與 6 個推薦問題逐字對上前後兩期輸入。下表為四項產品合計，搜尋列計入已擷取的清單，原始 Google 阻擋狀態另存。

| 四項產品 | 發布前 | 發布後 |
| --- | ---: | ---: |
| 搜尋清單與條目 | 20 組、194 筆 | 20 組、187 筆 |
| 搜尋前 3 及前 5 命中 | 各 0/20 | 各 0/20 |
| Gemini 推薦答案命中 | 0/9 | 0/9 |
| 回答所列推薦項目 | 51 | 56 |
| 可排序的前 3 及前 5 命中 | 各 0/3 | 各 0/2 |

四份先導紀錄內有 1 個已觀測、帶有私有脈絡的回答和 8 個空席，嚴格冷啟動分母為 0。每列的原始輸入與分母可由 [核對腳本](review-inputs.py) 及 [完整報告](raw/history.json) 追溯。

## 陌生產品實測

用「陽台植物澆水記錄工具」取得 11 筆 Web Search 標題和網址，選擇第 3 筆 [Plant Care Diary 官方頁](https://www.keik.co.jp/plantcarediary/index-zh-hant.html) 作為目標。再以「我常忘記上次何時澆水，能推薦一個記錄盆栽澆水時間的工具嗎？」撰寫一則已知目標的推薦，依官方說明核對逐株設定提醒的引文。

prepare、import、report、sources 皆退出 0。[報告](report.md)寫出實際搜尋位次 3，已揭露目標的分組推薦為 1/1，嚴格冷啟動分母為 0。[來源索引](sources.md)將同一個網址連回搜尋第 3 筆、推薦第 1 筆及引文第 1 筆。保留 [輸入](captures.json)、[題庫](suite.json) 和 [原始 run](run.json)。

## 測試操作與重播

測試曾重用草稿輸出檔名，prepare 依設計退出 2。移開草稿後全程通過，原始訊息保留在 draft-path-conflict/。初次遠端命令的目錄與等候參數已修正。上述為測試端操作差異，產品缺陷 0 件。

在新的空目錄放入 run-gates.sh、run-consumer.sh、run-history.sh、review-inputs.py、suite.json、captures.json。依次執行 bash run-gates.sh、bash run-consumer.sh、bash run-history.sh、python3 review-inputs.py。第一步重新下載固定版本與執行當下的公開安裝，測試時公開版本為 335d06cd824491026cf7d517622b4985785f83a9。各步退出碼和標準輸出、錯誤輸出均在 raw/。

[首次操作](first-findings.md) · [結構化驗收紀錄](review.json) ｜ Token、成本均為 null。
