# 發布審查修正

原始判決與輸入保留在[上一層](../review.md)。修正包含所有來源網址的原始回答核對、普通詞義與品牌判定、網站地圖未知狀態，以及 Captured／Usable 欄位。

- 事後加入的競品網址保持 unresolved_url，排除搜尋／AI 共同來源；有效原始面板連結仍計入。[八個 CLI 步驟與歷史六個未可還原來源](case-results.json)。
- 原四產品、上市、重試、獨立代理及 GitHub 後測共七組的 report／sources JSON 完全相同。Markdown 差異來自清楚的來源條件與 Captured／Usable 呈現。[完整重播](check-4.log)。既有 GitHub 前測報表的舊欄位差異保持原樣。
- 同一 Recall 入口的預設地圖 404 改為 unknown；指定正確地圖仍是 yes。[原始 HTTP 與 fixture](sitemap/result.md)。
- 當時 88 個測試、HTTP benchmark 與歷史重播通過。[實際命令及退出碼](checks.json)。

新 Reviewer 隨後找到六個陌生訂價句型的分類缺口，已保留[獨立拒絕判決與後續修正](../../joint-final-recheck/fixes/README.md)。最新題庫凍結流程記錄詞義判定；本目錄的 verify-fixes.py 會在新的暫存題庫中標明兩個普通詞義，原始問題與原案例檔不改動。重播使用新的輸出目錄，符合 CLI 保存舊 run 的要求。
