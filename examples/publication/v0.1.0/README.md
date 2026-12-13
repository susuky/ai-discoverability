# AI Discoverability 0.1.0 發布驗收

候選策略在三個陌生情境中，對前正式版及無 Skill 各取得 2／3 組匿名偏好，三個功能門檻通過。[第一輪失敗與第二輪結果](../../strategy-benchmark/second/)均保留。

## 交付內容

- 精簡、可獨立安裝的 Skill，從普通需求進行診斷、競品研究、策略選擇、修改與驗證。
- 公開存取、canonical、robots、sitemap、連結與結構化資料稽核。
- 固定題庫的 prepare、import、report、sources，區分來源、脈絡、品牌、部分排名、有效分母與引用審查覆蓋。
- 四個既有產品與新工具的獨立曝光基準、公開操作及實際匯出證據。
- 英文／繁體中文 README、原始失敗、修正及可重播研究。

## 最終獨立驗收

[新 Reviewer](../../independent-review/joint-standalone-acceptance/review.md)以公開 `335d06cd824491026cf7d517622b4985785f83a9` 建立獨立 checkout 與安裝：90 項單元測試、HTTP fixture、20 份歷史重播、陌生產品完整 CLI 均通過。相鄰目錄沒有 Productive UI。固定 14 個搜尋問題與 6 個推薦問題逐字相符，歷史觀察資料保存。

[前一位 Reviewer](../../independent-review/joint-release-gate/review.md)發現的相鄰計畫檔案依賴已修；其原始失敗與 146 項通過的來源／分母檢查保留。[修正後公開 CI](https://github.com/susuky/ai-discoverability/actions/runs/49066454340)執行三道原定檢查並成功。

## 曝光觀察與尚未達成的長期指標

[本輪後測](../../strategies/after/README.md)保存原四產品 0／20 搜尋命中、0／9 未登入 Gemini 推薦、新產品首次曝光、GitHub 品牌檢索及 13 份獨立 Agent 回答。Google 驗證挑戰與未知排序保留，沒有改記為成功。公開產品入口、操作流程、資料轉移與實際輸出已驗證。

Host 未提供實際 Token 與成本，欄位維持 null。正式版本的來源、安裝與功能驗收通過；Google 第一名及長期 AI 推薦目標持續沿用固定問題觀測。
