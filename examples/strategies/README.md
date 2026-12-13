# 被選中的工具，讀者能查證什麼？

**Productive UI 最有用的公開證據，是一筆改完、重開、復原後仍能核對的工作紀錄。** 這次六題 Gemini 中，四題推薦 Oil UI，其中三題直接引原始儲存庫。英文新手題卻把 skill 解讀成設計素養，整份回答沒有推薦任何具名產品。面對這兩種讀者，入口要同時說清楚所做的工作，並讓人直接動手。

2026-12-12 15:41 至 15:56 UTC，聯合改版前。[公開 HTTP](before/public.json) · [實際渲染](before/rendered.json) · [操作紀錄](before/journeys.json) · [原頁檢查](before/source-pages.json) · [評測修正](evaluator/) · [新工具首次發布題庫](../cold-start/)

[公開改版後的完整研究](after/README.md)已保存同題後測、四個新工具、13 份獨立代理回答、實際產品交付與來源補查。原四產品後測仍為搜尋 0／20、Gemini 推薦 0／9；GitHub 品牌查詢找到儲存庫。下文保留改版前的觀察與原始策略。

## 四產品固定前測

| 產品 | 搜尋官方命中與列數 | 未登入 Gemini 確認推薦 | Top 3／Top 5 | 實際推薦或方向 |
| --- | --- | --- | --- | --- |
| Productive UI | [0/14，138 筆](before/productive-ui-search.json) | [0/6](before/productive-ui-answers.json) | 各 0/0，未知 | 分工作階段及用途，無明確順位 |
| Scope | [0/2，19 筆](before/scope-search.json) | [0/1](before/scope-answers.json) | 各 0/1 | LibreOffice Writer |
| Recall | [0/2，21 筆](before/recall-search.json) | [0/1](before/recall-answers.json) | 各 0/1 | Anki |
| Loomlet | [0/2，16 筆](before/loomlet-search.json) | [0/1](before/loomlet-answers.json) | 各 0/1 | Bead Pattern Maker |

共 194 列，品牌 0/5、廣義詞 0/2（`llm ui`、`design skill`）、其餘類別 0/10、應用任務 0/3。Google 直查 [productive-ui](before/google.json) 回傳流量驗證頁，正式排名未知。9 份完答中確認推薦 0/9，已知名次覆蓋 3/9。官方引用回答 0/9，官方精確率、覆蓋率各 0/0，未知。其他產品每題每個來源頁抽一句，共 38 次判讀，支持 31、未支持 4、未審查 3。

[原四產品兩輪](../discovery-study/)仍各自保留 20 次搜尋、9 份 Gemini。兩次搜尋共 381 列，本次另計。前次發布約七分鐘後即重測，本次在新改版前重新採樣。三次觀察都沒有官方命中。

## 從回答追到原頁

下面的題號對應[完整回答及來源面板](before/productive-ui-answers.json)的 recommend-1 至 recommend-6。推薦名稱按照原文人工合併大小寫和套件寫法。含名稱或安裝字串的回答和直接引用原始專案的回答分開計。

| 可重查的來源 | 實際閱讀與操作 | 對 Productive UI 的取捨 |
| --- | --- | --- |
| Q1、Q2、Q5 → [Oil UI](https://github.com/oil-oil/oil-ui) → [技能原文](https://github.com/oil-oil/oil-ui/blob/main/SKILL.md) | 工作表明列從零建立、三案比較、截圖重建及瀏覽器檢視。Q3 也推薦，面板只連到 Impeccable 和 Jakub。開源版檢查 DESIGN.md 衝突，深入治理列在 Pro。 | 技能名稱旁說清楚可執行的工作及條件。每個案例列出可重播的結果，讓讀者能判斷適用範圍。 |
| [Oil UI 分類](https://ui.oiloil.org/en/inspiration/) → [手機](https://ui.oiloil.org/en/inspiration/mobile-app-design/) → [Fold](https://ui.oiloil.org/en/works/math/) · [繁中](https://ui.oiloil.org/zh-tw/works/math/) | [390×640 實測](before/oil-ui-navigation.json)兩語都能複製與前往同一示例。「Circle area」標題遭示意圖擋住，按真正的 Start Circle area 節點後進入圓面積展開。網站標 151 例，同次讀取 README 標 141。 | 用一份資料產生數量、任務、格式、作品、原題與證據。驗收從分類找到工作、展開原題和啟動操作，另查手機的點擊區。 |
| `frontend design skill` 首筆 [JetBrains](https://github.com/JetBrains/skills/blob/main/frontend-design/SKILL.md) → [Anthropic](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) | 首筆列 Anthropic 為作者並連往其專案。原版採設計計畫、回看需求、再實作。Q1、Q5 的 [Zima 比較](https://shop.zimaspace.com/blogs/tech-ai-hub/10-best-ai-design-skills-tools-for-better-ui-ux)也連到原文。 | 搜尋列名、衍生版和原始作者逐一核對。讓工作範例能回到確切技能、來源與測過的版本。 |
| Q3 → [Impeccable](https://github.com/pbakaus/impeccable) · [首輪畫廊](https://impeccable.style/gallery/) · [Jakub Krehel](https://github.com/jakubkrehel/skills) | 畫廊保留需求及有無技能的多次首輪樣本。Jakub 的 viewport-audit 有跨寬度與前後註記。Q2 引用的 [Bright Data](https://brightdata.com/blog/ai/best-codex-skills)另有各三次前端測試。 | 對外比較要能回到首輪、完整母數、相同輸入及未勝案例。維持能親自編輯和重新開啟的示例。 |
| Q1、Q5 → [Tony.Wu](https://www.itnotetk.com/2026/07/29/ui-skills-design-engineering-agent/) → [UI Skills](https://github.com/ibelick/ui-skills) · [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 教學按工作拆出設計規格、動效與無障礙檢查。原站已導向作者的另一技能庫。Pro Max 以美容業需求示範查詢到設計系統。 | 安裝、原始碼與可用結果須能互相連回。以短需求與可核對輸出示範，比工具清單更直接。 |
| 舊 Q1 的 [UI Archives](https://uiarchives.com/blog/best-agent-skills-for-ui-design) · 定向補查 [AI Skill Shelf](https://aiskillshelf.com/blog/ui-design-skills-for-coding-agents-compared/) | 前者說明讀過技能檔，後者按自述文件比較安裝、用途和授權。這次 `ui agent skill` 首列 [SkillHub](https://skillhub-psi-beryl.vercel.app/skills/ui/) 實際回 404。 | 保留第三方頁面查找線索，安裝和使用證據以可達原頁為準。這次只閱讀，未投稿。 |

Q6 的兩條建議談介面互動與設計規格，來源實際是兩篇圖片編輯新聞。Recall 回答把舊版排程 FAQ 用於學習步驟設定，又以 LingoReader 的試算表說明比較手機與桌面匯入。這四句列為未支持。OSCHINA、Scribd 與 Reddit 的可見內容不足以判讀，保留未審查。每筆引句、原始網址、來源判讀及時間放在對應回答的 citations。

## 先改哪些入口

| 問題與可反駁假設 | 本輪落點 | 實際檢查與判準 |
| --- | --- | --- |
| 既有 20 個 Work 項目已有分類與搜尋。若缺口是原始需求和格式，加入精準入口後應可直接從任務到原題。 | [策略指引](../../skills/ai-discoverability/references/strategy.md)要求按任務比較。網站整合使用 [catalog](https://github.com/susuky/productive-ui/blob/main/docs/work/catalog.json) 與 [renderer](https://github.com/susuky/productive-ui/blob/main/scripts/render-work.py)。 | 前測 Work 的 ItemList 名稱與連結 20/20 在初始頁。改版後從任務與格式進入，確認同一項目有範例、原題、來源、授權、驗收。 |
| 品牌查詢落到 [Dribbble](https://dribbble.com/shots/19382567-Productive-App-UI) 或同名 [Nova Lumen Labs](https://play.google.com/store/apps/details?id=works.lumenlabs.recall)。若是身分混淆，註明擁有者及工具類別後，讀者應可選對專案。 | [評測器](../../skills/ai-discoverability/scripts/evaluate.py)從原始網址識別產品；入口以相同作者、完整產品名和正確儲存庫互連。 | 由安裝頁進入 Release queue，改 REL-107 的 Alex 為 Mina，重開、封存、復原後仍是 Mina。正式發布另重測同名題。 |
| [FWD Tools](https://fwdtools.com/proposal-builder/) 把範例與 JSON、PDF 放在一起。若問題在信任度，明列範例改價及可編輯交接應利於判斷。 | 以原始輸入、可核對結果與支援範圍呈現工作案例。 | Scope 兩尺寸均從 Morrow Coffee 的 4,500 勾到 4,950，開啟後保留。新版本再測原案與修訂版轉移。 |
| 手機是否能匯入中文及保有排程，應從同一個公開下載一路驗證。 | [新工具](../../skills/ai-discoverability/scripts/evidence.py)直接檢查正文、準確連結和原檔。 | [Recall 實測](before/recall-evidence.json)三項皆命中。開 JavaScript 後從 Import CSV 下載同一份法文繁中檔，預覽兩對，匯入重開為 2 張。新版本再測修訂後排程。 |
| [Wevy](https://wevyapp.com/patterns/loom-bracelet)列出計色，[Bead Pattern Maker](https://beadpatternmaker.com/)描述續織。讀者若能預知下一列與餘量，就可用小樣本先驗證進度。 | 讓初始說明與 Patterns 中的 JSON、操作步驟和預期輸出互通。 | Loomlet 兩尺寸完成 A B A 後為 B A B，剩 A 4、B 5，重開留在第 2 列。新版另測中途訂正與離線復原。 |
| 多語、跨平台與冷啟動面臨不同選擇。若問題是選錯工作入口，換語言或換裝置後仍應能重現同一範例。 | [主流程](../../skills/ai-discoverability/SKILL.md)加入原頁與競品對讀、換語言或裝置後操作；[三個新產品](../cold-start/)各有獨立問句和輸出判準。 | 本輪既有 7 頁公開 200、自指 canonical、列入 35 筆 sitemap；站根 robots.txt 為 404。1440×900 與 320×568 共 14 個開啟畫面無橫向溢出，四條指定工作完成 8/8。新入口發布前各 404。 |

[新產品同名研究](../cold-start/identity-study/)另保存 Subtitle Studio、Fairshare 的實際同名專案與八項網址辨識案例。這組構造輸入用來核對評測器，未計入推薦率或上市觀測。

## 重播與續測

一次一題，使用 ChatGPT system1 公開搜尋聚合、365 天、長回應，保存原順序標題及 URL。第一題末筆無標題，已標示空缺。Gemini 使用英文 Chromium 1440×960，每題獨立未登入程序、Auto、無先前對話或專案上下文。採每題首次完整紀錄，[四個過程觀察](before/attempts.json)另列。Codex 題有一重複面板，Loomlet 的展開面板重複先前連結，原組別保留，同一答案同一頁審一次。主要來源與競品補查分開，補查未計入固定題庫。

```bash
D=examples/strategies/before
E=skills/ai-discoverability/scripts/evaluate.py
for mode in report sources; do
  python3 "$E" "$mode" "$D"/*-search.json "$D"/*-answers.json \
    --output ".work/$mode.json" --markdown ".work/$mode.md"
done
python3 skills/ai-discoverability/scripts/evidence.py \
  https://susuky.github.io/productive-ui/apps/recall/ \
  --claim 'two French flashcards' --source french.csv --evidence 'le sentier,小徑'
```

改版後依[測量指南](../../skills/ai-discoverability/references/measurement.md)把各個前測 run 當 `prepare --suite` 輸入，沿用各自 method，另取 run ID。保留 20 個搜尋、9 份推薦與 Google 原查詢，在相同入口重測四條工作。保留未命中和無法觀察的條件。
