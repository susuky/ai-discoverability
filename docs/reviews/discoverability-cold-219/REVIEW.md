# AI Discoverability — independent cold review 219

Reviewed commit: [4551ac7feae60fc876d29ce49a74dffbdcb41aaa](https://github.com/susuky/ai-discoverability/tree/4551ac7feae60fc876d29ce49a74dffbdcb41aaa)  
Review date: 2026-12-07 UTC  
Review task: f27a7abb82ba4fa3ac5ed5120c5500d9

## 採用結論

**建議採用，並把本輪重現的 canonical 判讀修正納入下一版。**

這份 Skill 已具備可執行的完整工作鏈：讀取網站與 repository、保留起點、選擇有證據支持的修改、實作、檢查實際發佈內容、重做原始觀察。一般使用者提供網址與 repository，再用一句「改善 Google 與 AI 搜尋發現性」，足以讓具備檔案、執行與瀏覽能力的 agent 開始做有價值的工作。程式修改與 reader task 都有明確完成條件；既有授權允許時會繼續部署。

最有說服力的公開成果是網站本身的修復：錯誤 noindex、未發佈的穩定入口、sitemap 與導覽不一致，以及原始 HTML 的內容與連結交付。對傳統 SEO、GEO、LLMO 的共同基礎，這些是合理且可量測的改進方向。Google 的現行指引同樣重視可檢索內容、原創經驗、內容準確性與讀者價值。[Google AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)

外部發現結果目前為：最後完成的 unquoted productive-ui Google 觀察有 8 個一般 organic 結果，擁有的目標未出現；publication213 的 provider indexing 與 AI citations 為 unobserved。README 如實呈現這些結果。本輪採用決策依據是已完成的實作流程與可核對的網站改善。

## 本輪閱讀與實測範圍

讀取指定 commit 的 README、shipping SKILL.md、四份 references、audit.py、submit_indexnow.py、現有 audit/Bing tests，以及 installation、publication213 和 novice-run 的原始輸入、修改與觀察。未閱讀其他 reviewer 的評語或分數。

程式閱讀使用指定 commit 的 GitHub 檔案；所設計的零網路案例交由 root 在既有 driver 執行。此次未啟動新 managed process、未查詢 Google SERP、未登入 provider 帳號、未修改正式 Skill 或既有 publication evidence。

## 必修：canonical 判讀會在其他網站產生錯誤結論

**優先級：P2。位置：skills/ai-discoverability/scripts/audit.py 的 Page.handle_starttag、html_report 與 canonical findings。**

原版本在第 106–107 行收集任何位置的 link rel=canonical，第 267–270 行只使用 HTML 收集結果；第 412–415 行再以該清單判斷缺失、衝突與外指。HTTP Link 標頭已被 fetch 保存，卻未參與 canonical 判讀。

這會導致三種可重現的實際錯誤：

| 回應 | 原版本結果 | 對 agent 的影響 | 修正後結果 |
| --- | --- | --- | --- |
| HTTP Link 提供正確 canonical，HTML 無 canonical | canonical=[]；canonical_missing_or_ambiguous | 對合法設定提出不必要的修改 | 正確辨識標頭的 canonical |
| HTML 指向 /guide，HTTP Link 指向 /other | 只回報 /guide；無 canonical finding | 漏掉相互衝突的 canonical 訊號 | 保留兩個 target，回報 ambiguous |
| canonical 放在 body | 接受 /guide；無 canonical finding | 將放錯位置的標記視為有效 | 不作為文件 canonical，回報缺失 |

原始三例已保存於 [canonical-before.json](../../../evidence/discoverability-cold-219/canonical-before.json)。完整可重跑輸入、原始與候選結果保存於 [canonical-reproduction.json](../../../evidence/discoverability-cold-219/canonical-reproduction.json)。

Google 支援 HTML link 與 HTTP Link 兩種 canonical 方式，並明確指出同時使用可能產生不同 URL 的衝突；HTML canonical 應位於 head。[Google canonical guidance](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls#rel-canonical-header)

### 最小修正內容

- 從重複或合併的 HTTP Link 欄位讀取 canonical target，與 HTML canonical 一起判斷。
- HTTP header 的相對 URL 使用回應 URL 作為 context；HTML base 維持對 HTML link 的作用。
- 相同 target 合併；不同 target 保留，交給既有 ambiguous finding。
- body 與 template 裡的 link 不再成為文件 canonical；保留合法省略 head 標籤的頁面。
- auditor revision 升為 0.2，新的量測可辨識使用版本。

目前候選使用標準函式庫，未引入套件或新的執行服務。Link 的 URL context 與參數處理依據為 [RFC 8288](https://www.rfc-editor.org/rfc/rfc8288.html#section-3)；省略 head 與 template 文件片段的規則見 [HTML Standard](https://html.spec.whatwg.org/multipage/syntax.html#optional-tags)。

### 實測結果

0.1 與 0.2-cold219 的對照 **13/13 通過**，每例同時核對 canonical 值與 canonical findings。案例包含：

- 三個原始錯誤。
- 正常 head canonical、相同 HTML/header target。
- 重複 Link 欄位、合併 Link 欄位與引號內分隔符。
- header 相對 URL 與 HTML base。
- 省略 head、隱含 body、template。
- 不同 Link context、URL 內的逗號。

測量方式為將確切 HTTP response objects 注入 audit.fetch，再執行完整 audit()。這次結果反映 parser 與 finding 行為。正式 0.2 候選與已通過案例的 parser 邏輯相同，另使用正式 revision 標籤。

### 可審閱交付

所有本輪檔案均在 evidence/discoverability-cold-219：

| 檔案 | 用途 |
| --- | --- |
| canonical-v0.2.patch | 正式 auditor 與 focused unit tests 的完整 diff |
| promote-canonical.py | 預設顯示 diff；--apply 僅寫 auditor 與 tests/test_canonical.py |
| audit-original-4551ac7.py | 固定保留指定 commit 的 0.1 auditor |
| audit-v0.2.py | 正式 0.2 候選 |
| test_canonical.py | 13 個案例的 unittest 候選 |
| reproduce-canonical.py | 預設以固定 0.1 副本對照正式 0.2 候選 |
| canonical-before.json | 最初三個實測輸出 |
| canonical-reproduction.json | 已執行的 13 例原始對照結果 |
| audit-canonical.py / canonical.patch | 保留已測試的 0.2-cold219 候選 |

重跑後輸出應另存 canonical-v0.2-reproduction.json。publication213、早期 fixture 和 novice-run 的 auditor 與既有報告維持其原始版本。

## 實例中的證據與主張是否吻合

### publication213：吻合，改善範圍清楚

直接比對三組原始 JSON：

| 入口 | Before | After |
| --- | --- | --- |
| Frame | HTTP 200；Google/Bing noindex=true；無 canonical、description | HTTP 200；兩者 noindex=false；匹配 canonical；產品 description |
| Morrow stable route | HTTP 404 | HTTP 200；匹配 canonical、description |
| Work gallery | HTTP 200；無 noindex；Morrow 連到 refinement-4 | 維持 HTTP 200 與無 noindex；改連 stable route |

sitemap 從 21 個 URL 增為 23 個，新增兩個產品入口。每個 audit 實際只抓 1 個頁面，報告保留未訪問 URL；README 也正確說明 Morrow 的兩個 findings 來自同一次 404。這些表述沒有把同一回應算成兩次獨立成果。

來源：[publication213](https://github.com/susuky/ai-discoverability/tree/4551ac7feae60fc876d29ce49a74dffbdcb41aaa/examples/productive-ui/publication-213)

### novice-run：支持「一句請求可驅動工作」

原始任務沒有 SEO 技術指示，只有目標、兩頁網站、預期 base path 與 local-only 條件。phase1-frozen.json 記錄 353.161885 秒，且 shipping tests 尚未讀取。source.diff 與 browser observations 顯示導覽、title/description、JSON-LD 與 mobile layout 確實修改；before/after 報告也對應這些變化。

安裝頁的實際主要內容仍為「Install the skill.」。README 說明了缺少 package 或 install command，並把 installation reader task 記為未完成。現在 shipping SKILL.md 第 59 行要求先找實際 package、repository instructions 與可用 command，並明列尚缺的輸入與未完成 task；這是針對原始缺口的實用改進。

來源：[novice-run inputs and evidence](https://github.com/susuky/ai-discoverability/tree/4551ac7feae60fc876d29ce49a74dffbdcb41aaa/examples/novice-run/cold-20261204)

### 外部搜尋與引用

既有 Google observation 保存 query、參數、區域、一般 organic 結果順序與擁有目標缺席狀態。內容屬文字轉錄，檔案也明確標示截圖留在原始對話。新 challenge 記錄沒有產生新排名；AI answer citations 仍為 unobserved。

來源：[Google observation](https://github.com/susuky/ai-discoverability/blob/4551ac7feae60fc876d29ce49a74dffbdcb41aaa/examples/productive-ui/google-browser-observation.json)

## 跨實例可轉移性與下一個最有價值的工作

核心流程的判斷依據是實際回應、讀者問題、部署路徑與可用證據，足以轉移至不同 repository。對 GitHub Pages 的 base path、origin robots、維護入口與生成 HTML 的細節尤其完整。這次在 HTTP header canonical 上出現的錯誤，就是轉移到伺服器層設定時的具體缺口，已提供可量測修正。

下一個最有價值的驗證應選一個有真實安裝或使用任務的獨立產品，固定一個自然使用者問題，讓 fresh-context operator 從一句請求完成內容修正與實際 task replay，再保存同一 provider/prompt 的完整搜尋引用觀察。成功與未出現的結果都保留。這會補上目前最有資訊增益的證據：改善可用來源後，外部引擎實際如何回答。

此輪沒有新增分數、通過門檻或一般性 checklist。
