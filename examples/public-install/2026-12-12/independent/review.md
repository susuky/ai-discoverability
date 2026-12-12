# AI Discoverability 公開安裝獨立驗收

**Loomlet 的品牌搜尋首筆是另一款產品 Loomet。** 兩次搜尋各看 9 筆，皆未出現 Loomlet 的官方網址。Gemini 回答首推 Threadologie，另提 Biser Studio，Loomlet 獲推薦 0/1，獲官方引用 0/1。AI 只明排第一名，前 3、前 5 都沒有可用的排名分母。

[原始回答](input/answers-after.json) · [兩組搜尋](input/search-after.json) · [計算結果](original/loomlet/report.md) · [逐筆來源](original/loomlet/sources.md) · [人工初判](first-judgment.json) · [核對數值](checks.json)

## 如何重查這個結論

1. 在[來源索引](original/loomlet/sources.md#loomlet-branded-r1)找品牌問題 `loomlet-branded-r1`。第 1、2、3、5、8 筆都指向 [Loomet](https://loomet.app/)。本次也重開 [Loomlet](https://susuky.github.io/productive-ui/apps/fieldwork/)，兩個標題、拼法和網域明確不同。
2. 在[同一份索引的回答段落](original/loomlet/sources.md#loomlet-one-r1)找 `loomlet-one-r1`。第 2 列是 Biser Studio，排名欄留白。原答把它列作 Android 上需要自動重複或鏡像的另一選項。只有 Threadologie 有明確首選地位。
3. 看回答下方的四筆引用。依序重開後，App Store 可核對 Pro 匯出 PDF 的珠數和圖例，Google Play 英文頁可核對逐珠或逐行追蹤，Threadologie 官網回 HTTP 403，Google Play 紐西蘭英文頁可核對儲存重用圖形。三個商店連結對應同款產品。詳見[原網址、時間、HTTP 狀態和短摘錄](source-requests.json)。舊記錄保留當時的判讀，本次覆核分開列出。

這批資料來自 2026-12-12 約 06:00 UTC 的公開存檔。搜尋介面為 OpenAI 的 ChatGPT 公開搜尋彙整，兩個問題各有一次觀察，各自前 3 和前 5 命中皆為 0/1。回答是未登入 Gemini 網頁的 Auto 模式。四個引用都在討論其他產品，Loomlet 的引用準確率分母為零。

## 安裝與首次使用

在空白專案目錄依[受測 README](README.public.txt)走 Codex 專案安裝，使用非互動選項及實體複製。執行時 [GitHub main](https://github.com/susuky/ai-discoverability/tree/aabd0df1255ae26c676403cdcf6cd412e1093d58) 是 `aabd0df1255ae26c676403cdcf6cd412e1093d58`。Node v24.15.0、npx 11.12.1、skills 1.10.1、Python 3.12.12。技能入口沒有另列語意版號。未提供的主機用量記為 `null`。

```bash
npx --yes skills add susuky/ai-discoverability --skill ai-discoverability --agent codex --yes --copy
SKILL_DIR=.agents/skills/ai-discoverability
```

[安裝輸出](install.stdout) 顯示安裝 1 份，結束碼 0。Gen Safe、Socket 0 alerts、Snyk FAIL HIGH 共 3 項。[安裝器指向的 Snyk 頁面](https://www.skills.sh/susuky/ai-discoverability/ai-discoverability/security/snyk) 在本次開啟時標示 CRITICAL，分析時間顯示 Dec 12, 2026, 08:50 PM。該頁沒有列出受測版本，故將兩次顯示各自保留。[網頁原文](snyk-visible.txt)列出 E004（CRITICAL，範例及參考文件多次推廣 Productive UI）、W011（MEDIUM，搜尋和競品頁面的外部內容）、W013（MEDIUM，上線、CI、noindex 與 robots 操作）。

**文件中的範例路徑會中斷首次操作。** 受測版 README 的 [sources 指令](sources-readme.command) 讀取原始碼庫中的 `examples/productive-ui/discovery/search-intents.json`，單裝技能後[結束碼 2](sources-readme.exit)，[錯誤指出缺少檔案](sources-readme.stderr)。裝入的 measurement.md 有用實際匯入檔的寫法，本次兩份資料都循此路徑完成。

**修正版指令已在原安裝目錄通過。** 將[本次已匯入的回答](original/loomlet/answers.json)放在 README 約定的 `.work/evaluation/run.json`，只執行一次[中英文修訂稿共用的指令](original/readme-retest/sources.command)。結束碼 0，[索引](original/readme-retest/sources.md)正確列出 2 項推薦、4 筆引用，與先前兩份 run 一起處理時的回答內容一致。

## 另造五筆雙語回答，逐項手算

[虛構目標及題目](input/synthetic-suite.json) · [完整回答與判讀](input/synthetic-capture.json) · [報告](original/synthetic/report.md) · [來源](original/synthetic/sources.md)

| 案例 | 獨立判讀及輸出 |
| --- | --- |
| 英文任務 `prefix-en` | 明排三款，另列兩款。Oriole Deck 只有列入推薦。前 3 未命中，前 5 未知。唯一官方引用未審，覆核 0/1，準確率分母 0。 |
| 英文任務 `mention-en` | 只寫產品名稱，實際連結是一篇日誌。評估時另外補的官網列在引用第 2 筆，標為 unresolved，無官方命中。 |
| 繁中任務 `zh-first` | 晨鶯卡明排第一，來源面板有官網。前 3、前 5 各 1/1。同一頁三個主張各為支持、不支持、未審。準確率 1/2，覆核 2/3。 |
| 繁中品牌 `zh-brand` | 行內連結可對上官網，引用未審，支持與否未知。 |
| 英文品牌 `en-brand` | 同網域的 `/deck-plus/` 落在 `/deck/` 之外，無官方命中。 |

三筆自然任務合計推薦 2/3、前 3 命中 1/2、前 5 命中 1/1。兩筆品牌問題中 1/2 指到官網。所有分母符合預期。五筆均為自製案例，供重算規則用。

## 操作與交付檢查

| 面向 | 實際結果 |
| --- | --- |
| 實際使用價值 | 直接定位 Loomet 名稱混淆，以及回答真正選用的 Threadologie。 |
| 原始功能與資料保存 | 匯入前後兩個 run 的 method、suite、trials 逐項相同。原文、來源面板、語境和未排序項目都保留。 |
| 視覺及互動品質 | [同一份兩產品報告](original/mixed/report.md)的標題只有 independent-answers 和 independent-synthetic。兩個產品名皆未出現。來源索引的標題有產品名，能協助對照。 |
| 首次使用直覺程度 | prepare、import、report 的連續步驟清楚。原版 sources 範例在僅安裝技能時失敗，修訂稿沿用前一步的檔案，已重驗成功。 |
| 不同尺寸可讀性 | 原始 Markdown 的報告最長行 194 字元，來源索引最長行 351 字元，窄終端會折行。未測圖形介面的裝置排版。 |
| 鍵盤與觸控 | 安裝和 CLI 皆可用鍵盤完成。此工作流程無觸控元件。 |
| 修改復原 | 公開輸入保留在 input，匯入另寫新 run，重播傳入新目錄即可比較。 |
| 公開安裝入口 | 專案範圍安裝成功，三項風險提示保留在上方原始輸出。 |
| 證據真實與可重現 | 公開存檔與自製案例分開。保留本次來源回訪結果和 403 回應。 |
| 程式文件交付 | [真實資料 6 條 CLI](original/loomlet/cli.json)及[合成資料 4 條 CLI](original/synthetic/cli.json)各自保留參數、結束碼、標準輸出與錯誤。 |

## 離線重播

從原始碼庫根目錄使用 Python 3.10 以上版本執行。兩個輸出目錄須用新名稱。腳本從自身旁邊的 input 讀資料，套用公開存檔原有查詢與介面條件，向 CLI 依次送出 prepare、import、report 和 sources。

```bash
CASE=examples/public-install/2026-12-12/independent
python3 "$CASE/replay.py" loomlet .work/independent-loomlet --skill skills/ai-discoverability
python3 "$CASE/replay.py" synthetic .work/independent-synthetic --skill skills/ai-discoverability
```

使用專案安裝時，把 [replay.py](replay.py) 和 [input](input/) 一起放進新專案某個資料夾，修改 CASE 為該資料夾，省略 `--skill skills/ai-discoverability`。重播會讀 `.agents/skills/ai-discoverability`。對照輸出目錄中的 report.md 與 sources.md，保留完整網址和分母。
