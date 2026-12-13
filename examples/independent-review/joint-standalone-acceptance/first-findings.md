# AI Discoverability 首次操作紀錄

公開 GitHub checkout 固定於 335d06cd824491026cf7d517622b4985785f83a9，父目錄只有 ai-discoverability。依 README 從另一個空目錄執行 npx 安裝，使用專案內的 .agents/skills/ai-discoverability/scripts/evaluate.py。公開版本三道指令退出碼均為 0。90 項測試成功，HTTP 案例 4 fix、4 review、2 error 降至空集合，重播保留 14 個查詢、6 個問題及 20 份原始紀錄。前後搜尋各有 20 組，共 194、187 筆，Gemini 各 9 筆可用，目標命中均為 0。原始輸出見 raw/。
  
以「陽台植物澆水記錄工具」擷取 Web Search 的 11 筆標題和 URL，再以第三筆 Plant Care Diary 為目標。讀取官方說明並撰寫一則推薦回答。prepare、import、report、sources 各自成功。實際排名為 3，該官方 URL 在結果第 3 筆、推薦第 1 筆、引文第 1 筆一致。回答已知目標，推薦 1/1 且嚴格冷啟動分母為 0，符合預期。

測試操作中，曾將新資料指向草稿輸出路徑，prepare 退出 2 並提示檔案已存在。將草稿隔離後同一批新輸入通過，屬測試路徑衝突。WebCodex 最初的絕對 cwd 與過長等待參數已改為預設專案目錄與短讀取間隔。
Sun Dec 13 04:28:54 AM UTC 2026
