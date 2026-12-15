# 提及、推薦與來源支持的首次獨立試用

2026-12-15 UTC，ll1，工作區基線 d57ea45 加未發布的中英文首頁、技能說明與新範例。初判前未開啟作者的測試檔、其他 reviewer 結論或版本差異。指定的 task_get 回傳自動含先前瀏覽器的 UTF-8 編碼與連結檢查片段，不將其計入下列證據。依兩份 README 走讀，獨立操作真實安裝與 Chromium。

## 初判

公開版可安裝並重播。兩個例子都能從原文得到結論。讀者仍可能把「口頭明確建議選這款」和「報表把這款認成受測產品」混成同一件事，尤其是在只有名字、沒有目的網址時。第一個頁面的價值在於解釋這個界線。建議補一句直讀結果及一個查證動作，毋須改評測規則。

1. 從兩份首頁第 5 行進入範例，照 Replay the evidence 在精簡 checkout 跑 sources 和 report，輸出在 checkout/.work/recall.md、checkout/.work/answers.md。原文 recall-answers.json 第 60 行明確選 Anki，171–177 行保留 rank 1、url null。報表的第一列為「1 | no | — | 1 | Anki」，Target 的 no 指受測者 Recall。0/1 是 Recall 推薦與被引用的回答數，各以一份完整回答為分母。0 筆可審核的 Recall 引用，故正確率無分母。品牌兩題重複了問題裡的名稱，但都說無法確認對象，帶往其他 npm 或設計資源。官方目的地為 0/2，不能合併成非品牌的 0/3。
2. 額外對照只在暫存新建目標 Anki，網址 https://apps.ankiweb.net/，原文和原註記完全沿用，以安裝版 prepare、import、report、sources 執行。來源索引第一列變成「1 | unresolved | — | 1 | Anki」，presence 仍 0/1。這是有明確推薦、但推薦列的專案網址空白，無從把該列計為確定命中。範例應提醒讀者回看原句、檢查擷取的官方網址是否能匹配，避免把所有 0 都歸成「只有提及」。此為辨識對照，未重問 Gemini，未更改正式資料或題庫。
3. 引用共 7 筆、5 個網址，原文中的 5 個行內來源及另外的手機手冊皆取得 HTTP 200。原第 2、4 筆網址相同。前者有 UTF-8 及欄位對應說明，後者所述 iPhone 步驟在該頁欠缺，另查 Deck List 才可找到。保留原判讀，不能事後把手機頁算作原有引文。
4. 空目錄實跑 npx skills add susuky/ai-discoverability --skill ai-discoverability -a codex，Node 24.15.0、skills 1.11.0、Python 3.12.12，選 Project、確認安裝，拒絕附加的 find-skills，exit 0。依工作區 measurement.md 的 curl 下載單份記錄及 sources，結果一致。按首頁執行 evidence.py，入口與 CSV 均 200，文字與連結均符合，prepare 建立 4 份未觀測題。
5. 首次以 Python urllib 讀 SkillMD 個人頁及四目錄頁均為 HTTP 403。一般 Chromium 讀相同 5 頁均為 200，列 16 項，含 AI 2、Productive UI 13。兩份 AI 歷史來源 055dfee、9c40969 分別只附 audit.py 與 submit_indexnow.py。依真實來源解出歷史套件，兩次跑 sources 均因缺 evaluate.py 以 errno 2 退出。Productive UI 與 Productive UI 13 的實際 GitHub 來源分別是 queue-evolution/installed-skill 和 skills/productive-ui，兩者為同一版 2b7998a。測量的是來源路徑。沒有操作該目錄的安裝器。
6. 實際 Recall 375×645，下載 french.csv 後將分頁離線。標頭自動勾選、兩張預覽正確。首次按完整無障礙名稱找 Again 逾時 5 秒，實際為 Again This round 與 Got it Tomorrow。以按鈕文字開頭定位重跑，同輪重現 le sentier／小徑。匯出後新 320×568 情境輸入 JSON、按 Import、重載仍為該卡已揭示、1 of 2 reviewed today。日期為台北當地 12 月 16 日。首敗屬測試定位問題。無證據支持修改產品按鈕。
7. 初判時公開 main 仍為 d57ea45，原有 raw README 首頁未顯示新例，新的 GitHub 範例絕對路徑 HTTP 404，公開安裝版也尚無 Replay a saved answer 這節。應在發布後以正式 URL 再驗；不能把候選版公開連結算成已上線。
