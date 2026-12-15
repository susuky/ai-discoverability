# 公開改版後：入口、使用成果與實際曝光

**原四產品的固定後測為搜尋官方命中 0／20、未登入 Gemini 確認推薦 0／9。** GitHub 儲存庫搜尋在兩個品牌詞找到 Productive UI，名次分別為第 20 與第 14。公開 Work 的完整操作已驗證，新的使用成果與匿名研究也已發布。各平台及各次回答保留原始分母。

[固定搜尋](search-report.md) · [Gemini 報告](answers-report.md) · [GitHub](../github-after-site/report.md) · [新工具上市](../../cold-start/launch/) · [13 份獨立代理回答](../independent-agent-after/assessment.md) · [改版前研究](../README.md)

## 版本與觀察時點

主要後測以 Productive UI [`31eb921ed`](https://github.com/susuky/productive-ui/commit/31eb921ed50032f54441390a8bd523306a701524) 為公開版本。[部署與入口確認](site-release.json)記錄 2026-12-13 01:29:41 UTC 部署完成、01:30:54 UTC 核對。評測器為 `7f54af6`。搜尋、GitHub、Gemini 和獨立代理各自保存取得時間；沒有把所有平台視為同時觀察。

Gemini 首輪於 01:33–01:37 UTC 擷取，Court Score 另於 01:44 重試。[後續 `543da208` 部署](https://github.com/susuky/productive-ui/actions/runs/49058901503)發布第二輪匿名研究並修正 Page Edge 索引入口；[公開核對](https://github.com/susuky/productive-ui/blob/main/research/publication/joint-release/second-study/live-public.json)確認 36 個首次交付入口及 216 個原版截圖連結可用。各筆觀察持續對應當時的版本。

## 同題、同方法的原四產品比較

| 觀測 | 改版前 | 改版後 | 讀取範圍 |
| --- | --- | --- | --- |
| 搜尋聚合：官方入口命中 | 0／20，194 列 | 0／20，186 列 | 同一組 14 個 Productive UI 查詢與三產品各 2 題；一次送出一個原字串 |
| 未登入 Gemini：確認推薦 | 0／9 | 0／9 | 六道設計技能題、Scope、Recall、Loomlet 各一題 |
| Gemini：Top 3 與 Top 5 | 各 0／3 | 各 0／2 | 後測 Scope 有明示首選及未排序備選，目標未出現，兩門檻未知 |
| Gemini：官方引用回答 | 0／9 | 0／9 | 官方引用精確率與審查覆蓋率均為零分母，留空 |
| GitHub：Productive UI 查詢 | 2／14 | 2／14 | 品牌詞 `productive ui` 第 20、`productive-ui` 第 14；其餘 12 題無目標 |
| GitHub：三個 Work 產品查詢 | 0／6，無結果列 | 0／6，無結果列 | 完整自然語句用於 GitHub repository search；這六題維持獨立呈現 |

搜尋聚合使用 ChatGPT system1、365 天、長回應，保留原排序、標題及 URL，結果集合未宣告耗盡。GitHub 使用 REST repository search、Best match、第一頁最多 20 列。[固定後測](../github-after-site/)共 280 列，全部來自 14 道 Productive UI 題。GitHub 儲存庫名次與一般網站搜尋結果各有自己的介面和條件。

Google 的[實際搜尋頁](google.json)進入流量驗證，排名為 `null`。Consumer ChatGPT 的[入口](chatgpt-entry.json)回傳 403 與驗證畫面，沒有送出題目。這兩組均保留阻擋結果。

### 後測實際選了誰

Gemini 在六道設計題中，多次按角色、階段或用途組成工具清單；其中兩題回答設計方法，沒有具名產品推薦。完整回答仍計入推薦分母。Scope 明列 ProposalForge 為首選，移交可編輯原檔時補充 PaperQuire；Recall 推薦 Anki；Loomlet 推薦 Bead Pattern Maker。[逐題排序與來源核對](gemini-assessment.md)保存完整理由，章節順序不直接轉成名次。

這次 0／20 與 0／9 的觀察支持下一步繼續研究公開檢索與選擇原因。實際使用入口及範例已改變，外部曝光指標在本次觀察保持零命中。後續在索引變化或可比較的公開改版時，以原題、原方法另建觀測。

## 四個新工具的獨立上市基準

| 產品 | 搜尋命中 | Gemini 首次 | 另外保留的觀察 | 可核對的產品輸出 |
| --- | --- | --- | --- | --- |
| Subtitle Studio | 0／2 | 0／1；推薦 Subtitle Edit Online | 原回答、來源及完整時間資料 | 修改字幕文字與時間，匯出 WebVTT，在另一個播放器核對顯示時段 |
| Fairshare | 0／2 | 0／1；首選 Splitwise | 首選之外有未排序備選，Top 3／5 未知 | 個別品項、共同支出及折扣分配後，匯出明細加總精確等於帳單 |
| Area Studio | 0／2 | 0／1；推薦 GeoGebra | 解題與答案頁步驟的來源逐項核對 | 圖形分割、重組及復原；分別列印題目與答案 |
| Court Score | 0／2 | 首次擷取中斷，排除分母 | 獨立重試 0／1，建議保存回答生成的 `tt-scorer.html` | 平分、局點、賽末點、跨局復原、離線重開及 JSON 交接 |

八題搜尋共 67 列。Gemini 首次四題有三題完整，推薦率為 0／3、已知 Top 3／5 各 0／2；Court Score 的重試另計 0／1，原中斷回答仍保留。[冷啟動報告](../../cold-start/launch/answers-report.md)與[重試](../../cold-start/launch/court-retry-report.md)分開保存。

發布前曾在計畫路徑觀察到 404；以上採首次完成這組固定方法的公開測量為上市基準。每個產品保留自己的網址、身分、題目與輸出判準。[同名研究](../../cold-start/identity-study/)另保留 Subtitle Studio 與 Fairshare 的其他同名專案，避免把別人的推薦歸入本專案。

## 獨立代理組：普通需求會導向哪些工具

13 個新代理各接一題，搜尋前的手冊只有普通問句與公開搜尋要求。原答保存後才詢問事前背景。共有通用偏好與技能目錄，因此歸為 `personalized_context`；所有回答都保留，嚴格冷啟動分母為零。

[正式匯入後報告](../independent-agent-after/report.md)：目標推薦 0／13、目標引用 0／13；Top 3、Top 5 各 0／9，已知排名覆蓋 9／13。六道設計題中，Impeccable 被推薦五次，Anthropic frontend-design 與 Vercel web-design-guidelines 各四次。七道工具題依序選了 Phien’s Freelance Proposal Builder、Anki、BeadDot、ZillaKit Caption Studio、CapyToolkit、Mills Maths Tools、Gizmobench。

共享目錄中已有部分推薦名稱，例如 Frontend App Builder。原始[事後脈絡](../independent-agent-after/context-assessment.json)逐題保留，沒有以新開代理視為完全無背景。每題實際 Token 和成本都為 `null`。

### 來源支持了哪些具體步驟

| 判讀批次 | 支持 | 不支持 | 未審 | 單位 |
| --- | ---: | ---: | ---: | --- |
| 改版前 Gemini | 31 | 4 | 3 | 每題每個來源頁抽一句，共 38 筆 |
| 後測、冷啟動及重試 Gemini | 53 | 6 | 3 | 31 份引用文件中的 62 筆具體主張 |
| 獨立代理原判讀 | 120 | 4 | 1 | 125 筆來源與主張 |
| 獨立代理操作補查後 | 121 | 4 | 0 | 原 125 筆，僅補足跨局撤回的一筆 |

前後採樣粒度不同，這張表呈現各批實際審查量。推薦目標的引用精確率另按該目標的引用計算；本批目標引用為零。

實際落差包括：把桌面 Anki 文件用來說明 iOS 匯入、把程式型別比較解作視覺比稿、把另一頁的編輯按鈕放到目前引用頁，以及把預設未勾選的答案頁開關描述成維持開啟。原網址與後續補查網址分欄保存，未換掉原引用。

Gizmobench 的跨局撤回原先缺直接操作證據。補查在手機完成第一局 12–10、進入第二局、兩次撤回到第一局 11–10，再改判 B 得分為 11–11。實際 CSV 保留正確的第 22 筆事件。[操作、截圖、原失敗與補查資料](../independent-agent-after/followup/)都可重播。

## 策略已經改到哪些地方

| 由競品及實際操作發現的問題 | 已實施的改動 | 驗證結果與證據 |
| --- | --- | --- |
| 讀者需要依任務與介面找到可用產品，還要看到原題與範例 | Work 使用共同 catalog 產生任務、格式、產品、原需求、來源、授權與驗收連結 | [公開產品與完整操作](https://github.com/susuky/productive-ui/tree/main/research/publication/joint-release/public-work/)涵蓋 24 個 Work 入口與 783 次實際視圖觀察 |
| 報價、學習及織作宣稱要有可核對的訂正與移交成果 | Scope 保存 4,500 與 4,950 兩版及 450 差額；Recall 修訂匯入保留排程；Loomlet 訂正列數連到餘料 | 相同公開產品完成儲存、重開、復原、匯出及另一環境匯入，原資料維持正確 |
| 批次修改與切換工作容易失去目前工作 | Release Queue 保留未選項、負責人與篩選；Stillwork 保存草稿並能返回對話、回覆、封存及復原 | 桌面、390 px、320 px 的公開流程通過，完整輸入與輸出列在同一批操作證據 |
| 新工具的描述需要能接到真正產出 | 四個獨立工具公開範例、下載、使用與驗收入口 | WebVTT 第二播放器、精確分帳、題目與答案分印、完整比賽交接均有實際檔案 |
| Benchmark 的宣稱需要包含第一次交付與落敗結果 | [第二輪匿名研究](https://susuky.github.io/productive-ui/arena/transfer-second-study.html)公開全部 36 份產品與九組判決 | 視覺對 Oil UI 7／9，但圖形手機交接的一項核心能力退步，候選版未發布為正式 Skill |
| 一個可用產品入口仍標為不索引且缺少 canonical | Page Edge 加入與實際內容一致的 title、description、canonical、結構化資料及 sitemap | [公開驗證](https://github.com/susuky/productive-ui/blob/main/research/publication/joint-release/second-study/live-public.json)與[實際渲染](https://github.com/susuky/productive-ui/blob/main/research/publication/joint-release/second-study/live-browser/result.json)核對完成 |

[24 個公開入口觀察](public.json)保留 Page Edge 修改前的狀態；修復後證據另存，原始觀察未覆寫。站根 robots.txt 為 404，實際抓取政策按可取得的規則與 HTTP 狀態記錄。

## 回饋 Skill 與後續研究問題

已發布的策略候選版來自[第二輪陌生產品比較](../../strategy-benchmark/second/)，對正式版與無 Skill 均獲得 2／3 匿名偏好，三項功能門檻通過。流程要求從實際使用者任務選擇競品、追到原頁與真正輸出、修改可證明的入口或功能，再操作公開成果。

本次觀察進一步給出三個具體研究方向：

1. **把推薦理由接到一份可操作的範例。** 調查推薦原頁時，使用步驟、原始輸入及輸出格式比泛稱「高品質」更容易核對。下一次內容實驗可固定產品能力，變更範例與教學入口，測量讀者能否直接完成同一任務，再觀察固定問句的檢索變化。
2. **檢查引用中的精確操作與預設值。** 一份來源支持主要功能，仍可能漏掉答案開關、跨局撤回或檔案交接。評測時把會改變操作結果的句子拆成可執行檢查，保留原引用及補查。
3. **分開記錄進入途徑與閱讀背景。** 儲存庫品牌命中、一般網站命中、未登入回答與共享目錄代理各有已觀察的條件。後續資料延續同一分組，記錄新的索引或版本時點。

這些工作沿用目前 Skill 的來源追蹤、操作及上下文規則，沒有再加入與結果無關的指令。長期 Google 第一名、AI Top 5 80%、Top 3 60% 與官方引用正確率 90% 持續列為研究目標。

## 重播

各 run 已嵌入原始回答、來源、語言、平台、地區可見性、上下文與時間。用 Python 3.10+ 在專案根目錄執行，例如：

```bash
E=skills/ai-discoverability/scripts/evaluate.py
python3 "$E" report examples/strategies/after/productive-ui-answers.json \
  examples/strategies/after/scope-answers.json \
  examples/strategies/after/recall-answers.json \
  examples/strategies/after/loomlet-answers.json \
  --output .work/replay/after-answers.json --markdown .work/replay/after-answers.md
python3 "$E" sources examples/strategies/independent-agent-after/productive-ui-answers.json \
  examples/strategies/independent-agent-after/court-score-answers.json \
  --output .work/replay/native-sources.json --markdown .work/replay/native-sources.md
```

要取得下一個時點，以保存的 run 作為 `prepare --suite` 輸入建立新的空白 run，再匯入新的實際觀察。原始回答、失敗、零命中與未知值都留在原版本。

## 第九輪發布後的兩題品牌追蹤

[後續小樣本](../brand-after-ninth/)沿用固定的兩個品牌詞，在第九輪公開資料部署後各搜尋一次，18列結果中官方入口命中0／2。原14題與其他平台的既有觀察維持原值，這兩筆另列時點、公開版本和完整CLI讀回。
