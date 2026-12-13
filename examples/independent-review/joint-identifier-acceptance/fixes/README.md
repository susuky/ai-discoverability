# 產品識別邊界修正與原始案例重播

本輪保留兩份獨立審查的原始輸入、凍結程式與失敗判斷，修改正式評測器後直接重播原案例。

## 修正

- 官方網域以完整主機名稱判斷，`links.example` 與 `links.example.com` 分開處理。
- 官方路徑只涵蓋該路徑及子路徑，`/saver` 與 `/saver-tools` 分開處理。
- 中文緊接 `owner/repo` 時辨識明確的 Repository 身分；其他網站的 URL 路徑包含同一字串時，依該網站身分處理。
- README 與 Skill 精確說明來源欄位：缺少 URL 的目標名稱為 `unresolved_name`；其他名稱保留 `other`，不形成已確認的專案目的地。

## 重播結果

`python3 examples/independent-review/joint-identifier-acceptance/fixes/replay.py`

- 原先 13 個網域、路徑、中文及 Repository 案例全部符合預期。
- 原先漏入非品牌分母的中文 Repository 問題改用品牌層後，推薦、Top 3、Top 5 與引用的非品牌分母均為 0，結果為未知。
- 60 題陌生識別矩陣保留原始預期；其中同一官方網域的 HTTP 入口仍判為品牌問題，原 Reviewer 已接受此判斷。其餘 59 題符合原預期。
- 174 項完整流程判斷保留原始預期；兩項名稱分類預期由文件修正說明，所有數字與來源追蹤符合驗收。
- 原先被錯誤擋下的六題非品牌輸入可直接完成 prepare、import、report，推薦、Top 3、Top 5 均為 2/6。原先將兩題改為品牌的繞道結果為 0/4，保留作比較。

原始預期與現行行為的三筆差異均逐筆保存在 `results.json`，未更改原始審查或測試輸入。

## 必要檢查

`checks.json` 記錄 2026-12-13 04:15 UTC 的四組執行與退出碼；90 項單元測試、控制 HTTP fixture、歷史獨立審查重播及 10 組研究資料重播均通過。完整輸出保存在 `check-1.log` 至 `check-4.log`。

這份紀錄是修正者重播；新一位 Reviewer 另行驗證公開版本。
