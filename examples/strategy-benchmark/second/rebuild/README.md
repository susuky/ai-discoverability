# AI Discoverability 策略重建與首輪複核

2026-12-12 UTC。候選包在 [candidate-strategy-v2](../guide-candidate/GUIDE.md)，可直接把整個資料夾安裝為 `ai-discoverability`。本次重寫英文主流程及[策略參考](../guide-candidate/references/strategy.md)，保留首候選的 CLI、測量規則、固定題庫和其餘技術文件。研究用的重播程式及觀察留在本目錄。

**首候選最好的能力是親手用相同條件比較競品。最需要補的是比較結束後，找出哪個差異值得改，並把證據送到訪客真正要選擇、驗算或交付的地方。** 三題的候選都完成了有用的改善，九份交付也全部通過原有功能門檻。只再要求多找幾家競品或多測幾個尺寸，會錯過這次最有區別的行為。

## 原始判決與獨立核對

先留下[事前推導](a-priori.md)，再讀兩版指引、九份需求、情境、首交報告、交付紀錄及成品。以[匿名對照](../../identity-reveal.json)對回完整判決。括號是六項等權總分，滿分 24。分帳採已含來源複核的原判，其他兩題並列初判與來源複核後分數。

| 題目 | 第一 | 第二 | 第三 | 數字以外的判決依據 |
| --- | --- | --- | --- | --- |
| [分帳](https://github.com/susuky/productive-ui/blob/main/research/discoverability/strategy-round-1/fairshare-identity/review/review.md) | 正式 s03／P06（22） | 首候選 s06／P04（22） | 無 Skill s07／P02（20） | 同分時優先考慮訪客能否在自己的帳單看見實際算法 |
| [教材](https://github.com/susuky/productive-ui/blob/main/research/discoverability/strategy-round-1/area-teaching/review/review.md) | 正式 s08／P08（23→24） | 無 Skill s02／P09（22→23） | 首候選 s01／P03（19→22） | 三題的課堂目的、各自操作與教學依據均在選課處可查 |
| [字幕](https://github.com/susuky/productive-ui/blob/main/research/discoverability/strategy-round-1/subtitle-launch/review/review.md) | 正式 s04／P07（23→23） | 無 Skill s09／P01（19→20） | 首候選 s05／P05（17→20） | 複核後二、三名同分，症狀判斷及第一次選檔後能看到什麼決定排序 |

依匿名偏好，首候選對正式版 **0/3**，對無 Skill **1/3**。依複核後總分，首候選對正式版為 0 勝 1 平 2 負，對無 Skill 為 1 勝 1 平 1 負。兩題上調了首候選的診斷和一手來源分數，名次維持。每題每條件各一次，三題都是同一專案中尚待上線的工具，原評測時正式入口與 GitHub 子目錄均回 404。這組結果支持產品交付差異，公開排名和推薦率須按實際發布另行觀測。各次 Host 用量皆為 null，沒有估算 Token 節省。

## 哪些失效可以重現

我用 [probe.cjs](probe.cjs) 直接從九份凍結的首交 `site/` 啟動暫時本機預覽，以 Chromium 159、390 × 844 觸控、每次新工作階段做針對性操作。[原始輸出](probe.json) 包含畫面文字、金額及字幕顯示狀態。以下把這次重播與既有完整驗收分開。

### 分帳持續顯示正確答案，訪客的數字卻缺少推導

- [s06 同輸入實測](../../first/s06/checks/competitor.json) 在編織日和設費率 0%，將 10 元桌費獨立均分，餐點 20、10，折扣 8，得到 20、12。對照有力。首候選把這張容易心算的雙人帳單放在三人試用範例旁，需要另外下載及開啟，進入自己的帳單後可取得通則和計算程式。
- 我從三版相同的 Sunday noodles 新增 6 元均攤費用。三人從 13.87、12.88、13.75 變為 15.88、14.87、15.75。只有 [s03 的明細](../../first/s03/site/productive-ui/apps/fairshare/app.js) 讓 Jo 直接看到原式 3 × 14.90 ÷ 43.50 隨輸入變為 3 × 16.90 ÷ 49.50，折扣由 1.03 變成 1.02。這一分正好解釋為何分到 2 元卻多付 2.01。s07 的[獨立案例](../../first/s07/site/productive-ui/apps/fairshare/service-charge.html) 可直接載入，但仍換了收據。
- 應保留 s06 的競品操作和手機離線恢復。正式版行動版在 #totals 斷網重整失敗，折扣輸入框也只說按比例及 0 移除，正數指引實際在 README。[既有來源核對](https://github.com/susuky/productive-ui/blob/main/research/discoverability/strategy-round-1/fairshare-identity/review/sources.md)與我的輸入框文字一致。新指引要求以目前資料驗證說法、核實文案所在位置。

### 教材的自動測試知道下一步，第一次試教的老師需要自己推斷

- 首候選以 [Peabody 相同底、高、位移](../../first/s01/checks/research.json) 比較，找出自選切線與可重開作業的價值，還說清楚原始範例已先左移一格。三版各提供三組題目與解答，原審查核對了原版和三版合計 36 次建構、162 份 PDF。
- 我在三版從課程進入梯形，在 (3,4) 到 (3,6) 切第一刀。三版都進入 Move，畫面提示移動 B。再點 (9,4) 和 (9,6) 仍只有兩片，重選 Cut 再點才有三片。[s01 的重播](../../first/s01/replay.cjs) 在第二刀前自行點了 Cut。[課程](../../first/s01/site/productive-ui/apps/area-studio/index.html) 有切線圖示和教學問題，深入教法集中首題。[s08](../../first/s08/site/productive-ui/apps/area-studio/index.html) 在梯形可展開教法明講「Choose Cut again」，旁邊也能找到課綱、範例和建構檢查。[s02](../../first/s02/site/productive-ui/apps/area-studio/index.html) 的課綱、離堂問題及列印入口各有價值。
- 關鍵在於不同選擇對操作有沒有實質影響。首題演示正確、其餘題都有下載，仍容易漏掉不同操作的轉折。新版從訪客選課所需條件追到該選擇的真正終點，並用公開說明重走。

### 字幕下載檔正確，驗收頁卻製造了另一個錯誤

- s05 用 [plutado 實際匯出](../../first/s05/observations/compare-sundown.log) 驗證相同雙語字幕，使用者可在自己的播放器讀到正確四句。兩個問題分別出在範例意義和站內回放。原片第二聲約 3.101 秒，原字幕 3.100 秒已對齊。向後移 100 ms 能示範編輯，會讓這一聲變晚。s04 [實作前決定](../../first/s04/review/decision.md) 另備 3.000 秒確實早到的練習，保留原例。我的重播確認修正後 3.100–5.600 秒，單軌 3.05 秒空白、3.15 秒出現。
- s05 [作者檢查](../../first/s05/observations/journey.cjs) 只讀第三軌。我的重播從全新回放頁直接選取剛下載的檔案，原始軌與匯出軌同時 showing。3.15 秒先出現英文，3.25 秒重複。s09 直接選檔時同樣有兩軌，3.25 秒雙語重複，但它的[教學](../../first/s09/site/productive-ui/apps/subtitle-studio/timing.html) 交代單句、全軌與漸進漂移的選擇，先切換內建版本後再選檔的路徑也正常。這解釋了同分後的順序。[完整三尺寸重播](https://github.com/susuky/productive-ui/blob/main/research/discoverability/strategy-round-1/subtitle-launch/review/review.md) 及作者輸出一致支持下載檔本身可用。
- [s04 查詢](../../first/s04/review/search.json) 已寫入 export srt，[s05 查詢](../../first/s05/observations/search.json) 已指定 WebVTT、export VTT。兩者選到的來源可證明各自的相容性機會。哪種格式需求大，應從未指定格式的原問題、實際流量或使用者資料判斷。

## 如何改下一個候選

| 判斷 | [正式版](https://github.com/susuky/ai-discoverability/blob/74397941ae49e1acc82440ae5ae3a8534f93a82d/skills/ai-discoverability/SKILL.md) | [首候選](../../guide-candidate/GUIDE.md) | [第二候選](../guide-candidate/GUIDE.md) |
| --- | --- | --- | --- |
| 定位需求 | 看品牌、類別、任務、實際回答和原始來源，優先前三項有據修改 | 先挑一問、一份輸入與第一個已證實問題 | 保留原需求廣度，先看無品牌任務與入口，再用同條件實作比較。另列探索查詢，追到引用來源、作者、讀者能做的動作 |
| 選擇機會 | 存取、身分、實用回答、原創證據，各自提出假設 | 第一個有意義的差異導向修改 | 比較最有力的替代方案，從受眾、實際損失與可證明差異選擇。相同結果時追前一步或後一步，選擇可串起來的修改 |
| 策略落地 | 公開答案、測過的步驟、相關產品操作與佐證 | 入口連到範例與輸出，主流程指定字句檢查 | 在選擇處說明適用條件，在操作中讓訪客驗證自己的結果。範例要能看見問題及實質改變，必要時補上關鍵能力。字句檢查按需使用 |
| 驗收 | 新訪客、部署、來源、裝置與完整既有資料 | 重播樣本、資料還原與下游檔案 | 保留實際使用與下游檢查，增加能區分策略的輸入或另一條重要動線。看完整顯示與應保持不變的內容，從新狀態驗新增入口 |
| 測量與重做 | 前測、固定觀測、來源索引與正式發布後複測 | 主入口將測量放到明確要求時，已修正身份及分母邏輯 | 把有序查詢、來源與實際環境放回診斷期，保留冷啟動及固定比較。核心操作能由交付材料重走，稽核程式維持可選輔助 |

逐檔比較相對首候選只改 `SKILL.md` 與 `references/strategy.md`。相對正式版另沿用首候選的 `references/measurement.md`、`scripts/evaluate.py` 和 `scripts/evidence.py`。保留答案原文、內嵌連結、來源面板的同一網址辨識，事後查核網址分離，未解身分排除、未審查與不支持分列、無序出現率及已知排名分母、雙語品牌判別。沒有增加執行層或安裝相依。

匿名資料夾移除 guide，令 s01、s06、s04 等包裝命令缺少原有稽核腳本。原工作區有這些檔案。這是交付重播依賴的影響，在下一輪可分開檢查核心工作是否能照做及附加稽核是否需要安裝前提。

## 下一輪可推翻的三個預期

同樣的自然需求、原始材料、模型、權限和工作時間，保留首次交付。先對匿名產品及公開文件判斷，再讀作者的診斷、來源和紀錄。沿用六項、原判決分母與功能保留條件。預定三題逐題比較正式與無 Skill，分列勝平負，候選偏好目標至少 2/3。以下是追因線索，不另計分。

1. **先保留原意，再比較機會。** 預期可從真實查詢與來源指出哪個選擇改變了交付，並交代被捨棄方案。若只列多家來源，或先指定自己偏好的做法再把搜尋結果當作需求證明，這項預期未成立。
2. **把證據放進決策與操作。** 預期只看使用者可讀材料就能挑對起點、完成不同的重要選擇，查證自己輸入的結果。若只有預設示範可照做，研究報告一拿走就失去關鍵步驟，這項預期未成立。
3. **以完整結果重走交付。** 預期從全新狀態改用另一條合理路徑後，真實消費端與使用者看見的結果都正確，原有資料仍可用。若局部輸出通過、最終畫面或交付路徑失效，這項預期未成立。

九份實作的差異可以重現。改動主流程會否提高下一批陌生產品的成功率，要看另一次盲評。多項指引一起更動，單一語句效果須另做固定條件的消融。優先依下一輪失敗集中在哪個步驟決定要拆哪一項。

## 重播與候選包驗收

在本目錄執行，將 NODE_PATH 指向已安裝 Playwright 的 node_modules。程式預設讀取公開的 ../../first/ 首次成品，可用 RUNS_ROOT 指向另一份副本。預覽僅監聽本機且測後關閉，原始成品保持唯讀。新觀察輸出到 probe-replay.json。

```bash
mkdir -p browser-temp
TMPDIR="$PWD/browser-temp" NODE_PATH=/path/to/productive-ui/node_modules node probe.cjs > probe-replay.json
rmdir browser-temp
```

[初次探測](initial-no-range.json) 的預覽未提供 HTTP Range，兩軌狀態可讀但跳時後 activeCues 空白。改為支援 Range、等可見軌載入並讀取實際 currentTime，保留[修正後重播](probe.json)。分帳只針對明細驗算，教材只針對模式切換，字幕分別檢驗站內新增功能與單軌對照片。完整流程沿用上面連結的獨立審查。

以乾淨副本安裝為 `skills/ai-discoverability`，使用專案的 `tests/` 及唯讀歷史範例。執行 `python3 -B -m unittest discover -s tests -v`，[80/80 通過](unit.log)。再跑 `python3 -B tests/run_fixture_benchmark.py`，[本機 HTTP fixture](fixture.json) 由 4 fix、4 review、2 error 降至 0。核對 19 個本機連結及錨點均可達。以 `examples/discovery-study/scope/answers-after.json` 和 `examples/scope/search.json` 原始試驗重做 `prepare`、`import`、`report`、`sources`，保留[報表](cli/report.md)和[來源](cli/sources.md)。兩組搜尋檢視深度為 20、19，皆未命中，未登入 Gemini 推薦 0/1，官方引用品質及覆蓋分母皆為零。這是歷史資料重播。

另以公開 first/ 資料直接執行可攜腳本，[實際輸出](public-replay.json)重現相同的分帳公式、梯形模式切換及首次字幕選檔狀態，未使用私有工作目錄。
