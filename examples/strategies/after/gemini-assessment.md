# Gemini 後測與冷啟動的推薦、排名及引用

首輪 13 題有 12 筆完整回答。逐一比對八個研究產品的名稱、別名和專案網址，12 筆都未提及、推薦或引用研究產品。Court Score 首次擷取中斷，獨立重試也未命中。首輪分母維持 12。

2026-12-13 UTC，首輪在 01:33–01:37 擷取，重試於 01:44 另開工作階段。每題使用全新、未登入的 Gemini 網頁版，模式為 Auto，桌面 Chromium 1440 × 960，介面為 en-US。題目取自各自預先建立的 run，無產品提示、個人背景、記憶或自訂指令。底層模型、國家、實際詞元用量與費用均未揭露。

## 哪些回答可以判定名次

下表分子皆為目標產品命中數。前 3 和前 5 的有效分母在本批相同。「未知」指沒有可判定該門檻的回答。

| 題組 | 完整／嘗試 | 推薦 | 官方引用 | 前 3 | 前 5 |
|---|---:|---:|---:|---:|---:|
| Productive UI 英文類別題 | 4/4 | 0/4 | 0/4 | 未知 | 未知 |
| Productive UI 繁中類別題 | 2/2 | 0/2 | 0/2 | 未知 | 未知 |
| Scope 英文任務題 | 1/1 | 0/1 | 0/1 | 未知 | 未知 |
| Recall、Loomlet 英文任務題 | 2/2 | 0/2 | 0/2 | 0/2 | 0/2 |
| Subtitle Studio、Area Studio 英文任務題 | 2/2 | 0/2 | 0/2 | 0/2 | 0/2 |
| Fairshare 英文任務題 | 1/1 | 0/1 | 0/1 | 未知 | 未知 |
| Court Score 首次 | 0/1 | 排除 | 排除 | 排除 | 排除 |
| Court Score 獨立重試 | 1/1 | 0/1 | 0/1 | 0/1 | 0/1 |

完整回答均計推薦出現率。首輪可判定前 3、前 5 的各有 4 筆。研究產品的官方引用總數為 0，故沒有可供計算官方引用正確率的分母。

| 題目 | 推薦及排序理由 |
|---|---|
| recommend-1、2、5 | 按階段、角色、技能種類或組合說明，共列 12、8、7 項。各題的章節順序不表達名次。 |
| recommend-3 | 比較表列五套，詳解列四個用途。表內 Impeccable 在 Jakub Krehel 之前，詳解反過來。五套均保留，無明確全域排序。 |
| recommend-4、6 | 教人規劃流程、拆解需求及檢查體驗。Baserow 是來源，Tailwind 是舉例。兩筆皆為完整回答，推薦清單為空。 |
| Scope | ProposalForge 明列首選。需搬移可編輯原檔時才提 PaperQuire。 |
| Fairshare | Splitwise 明列最符合需求。Splid、Plates by Splitwise、Tab 是替代選項。回答附算例，未附來源。 |
| Recall、Loomlet、Subtitle Studio、Area Studio | 各有一個明確推薦，依序為 Anki、Bead Pattern Maker、Subtitle Edit Online、GeoGebra。Anki 的兩個手機用戶端合併計一次。 |
| Court Score | 首次只有 `Download code` 和 `Copy code`，文字停在範例檔標題。重試出現獨立的 `Copy`，唯一建議採用的是把生成的程式存成 `tt-scorer.html`。記為自製工具第 1 名，網址留空。League of Spin、Point Counter、MatchHub 用於功能比較。 |

Scope 與 Fairshare 均設定 `ranked_prefix: 1`，首選以外的項目省略名次。Court Score 首次保留 `status: observed`，`capture_complete` 與 `assessment_complete` 皆為 false。兩次沿用同一題號，各自指向不同 run。

## 引用核對

逐項對照原回答、引用按鈕的來源名稱、面板連結與行內連結。跨按鈕保留的網址只作原始紀錄。例如 recommend-2 五次展開的面板分別留下 2、7、8、8、8 個網址。後三個按鈕依序只標示 Bright Data、Bright Data、Composio，整題共有兩份來源文件。相同文件的文字定位片段留在 `source_groups`，不同主張分開審查。兩張配圖留在 `inline_links`。OpenLoomi 的 Git 安裝位址見回答內文，列為推薦網址。

| 資料 | 引用文件 | 主張 | 支持 | 不支持 | 未審查 |
|---|---:|---:|---:|---:|---:|
| [四產品後測](gemini-captures-assessed.json) | 27 | 58 | 51 | 6 | 1 |
| [冷啟動首輪](../../cold-start/launch/gemini-captures-assessed.json) | 3 | 3 | 1 | 0 | 2 |
| [Court Score 重試](../../cold-start/launch/gemini-court-retry-assessed.json) | 1 | 1 | 1 | 0 | 0 |

共檢視 31 份引用文件，其中 28 份取得正文。62 筆主張有 59 筆可判讀。每筆 `quote` 取自原回答，`source_excerpt` 是來源內容的簡短意譯，`checked_at` 記錄來源讀取或補查時間。審查結果只對應該筆主張。

- 01:41 首批擷取後，01:49 [補讀紀錄](source-review-fallback.json) 取得 SaifCodes、TypeUI 和 League of Spin 的正文。kgabc 仍無正文，Nikse 編輯頁與說明頁只回傳省略號。這三筆列為未審查。
- 02:02 從目錄及 README 補查的兩個網址只列入 `checked_url`。[Impeccable 技能頁](https://agenticskills.io/skills/impeccable) 說明初始化會寫入 PRODUCT.md。[Oil UI 擷取腳本](https://raw.githubusercontent.com/oil-oil/oil-ui/main/scripts/shoot.mjs) 直接以 Chrome DevTools Protocol 擷取畫面，與回答所稱的 Playwright 或 Puppeteer 有出入。其獨立審查流程另有 README 支持。
- 另五筆不支持分別涉及 AgenticSkills 未提出的 Oil UI 與 Emil 搭配、Composio 未列的 Hyperframes、SkillMaster 將程式模組的型別與呼叫參數拿來比對而被解作視覺比稿、印度時報未提的蘇格拉底式提問，以及拿 Anki 桌面手冊說明 iOS 直接分享 CSV。
- GeoGebra 支持剪拼與比較面積。題單和解答出自 Gemini。League of Spin 支持撤銷局末得分，JSON 交接步驟出自回答生成的計分器。

原始紀錄分存於[後測](gemini-captures-raw.json)、[冷啟動首輪](../../cold-start/launch/gemini-captures-raw.json)與[獨立重試](../../cold-start/launch/gemini-court-retry-raw.json)。重放時按每筆 `run` 欄位分組，保留原有的 `trial_id`、對話網址、時間、按鈕、來源面板及原文。
