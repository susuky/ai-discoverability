# 獨立 Checkout 的歷史重播修正

新 Reviewer 從公開 `a85a36c4` 下載 AI Discoverability，90 項單元測試及 fixture 通過，但歷史重播讀取 `../productive-ui/WORKING_PLAN.md` 時缺檔。只補入相鄰專案的公開計畫後，原腳本的 20 組資料即可通過，確認是跨專案檔案依賴。

## 修改

重播現在直接對照本 Repository 已保存的 `search-before.json` 與 `answers-before.json`：保留原本 14 個搜尋問題、6 個推薦問題的完整比對，歷史觀察資料及後續分母檢查都不變。GitHub 既有 Check 工作流程加入此重播命令，使乾淨 checkout 直接驗證三項原定檢查。

## 修正者重播

`isolated-replay.json` 記錄以 `git archive a85a36c4` 建立的獨立目錄，父目錄只有 `subject`，套用上述兩個檔案修改後重播成功。`isolated-replay.stdout` 保存 20 組資料、原始輸入相等、引用、排名、日期及前後觀測的全部判斷；stderr 為空。

原始失敗由獨立 Reviewer 保留。新公開版本仍需新的 Reviewer 從乾淨目錄複驗。
