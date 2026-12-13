# 桌球跨局撤回：從來源文字到實際操作

**跨局撤回已在 390 × 844 觸控畫面通過。** 2026-12-13 03:08:46–03:08:50 UTC，公開 Gizmobench 工具完成第一局 12–10、進入第二局，兩次撤回後回到第一局 11–10。改判 B 得分後為 11–11，由 A1 發球。實際匯出的 CSV 保留 22 筆生效事件，最後一筆正是第一局 B 得分、兩邊各 11 分。

[結果](result.json) · [第 2 局畫面](game-2.jpg) · [訂正後畫面](corrected-11-11.jpg) · [實際 CSV](corrected-events.csv) · [重播程式](gizmobench.cjs) · [公開工具](https://gizmobench.com/table-tennis-scoreboard)

原[獨立判讀](../captures-assessed.json)保留 120 筆支持、4 筆不支持、1 筆未審。這次只補足最後一筆操作證據，[補查後資料](../captures-followup.json)為 121 筆支持、4 筆不支持。原回答、原引用網址、引用標記、排序與產品辨識完全沿用。CLI 報表使用補查後資料；兩個判讀時點均保留。

## 實際序列

| 操作 | 局數與比分 | 下一位發球 |
| --- | --- | --- |
| A、B 交替各得 10 分 | 第 1 局，10–10 | A1 |
| A 得分 | 第 1 局，11–10 | B1 |
| A 再得分 | 第 1 局，12–10，結束 | 等待下一局確認 |
| 開始下一局並換邊 | 第 2 局，0–0 | B1 |
| 撤回換局確認 | 第 1 局，12–10，結束 | 等待下一局確認 |
| 撤回最後一分 | 第 1 局，11–10 | B1 |
| 改判 B 得分 | 第 1 局，11–11 | A1 |

這次使用 Chromium 159，所有輸入與記分留在一次本地瀏覽器工作階段。瀏覽器結束後關閉。結果只補查原回答的跨局撤回主張。

## 保留的嘗試

[第一次](attempt-1.json)在 DOMContentLoaded 後立即觸控，尚未等待應用程式載入，首個發球判斷失敗。[另一次早期互動](startup-observation.json)觀察到送出二十個交替觸控後，畫面為 8–8。後續等待網頁載入及每個實際分數更新，未重送失敗的得分操作。

[第二次](attempt-2.json)已完整走完跨局撤回，最後驗收把 CSV 當成無引號字串而失敗。下載檔的數值有標準 CSV 引號。重播程式改用 Python 標準庫 `csv.DictReader` 讀取實際欄位，第三次全部通過。產品程式未修改。

在安裝 Playwright 的環境執行：

```bash
PLAYWRIGHT_PATH=/absolute/path/to/node_modules/playwright node examples/strategies/independent-agent-after/followup/gizmobench.cjs
```

程式每次開啟新瀏覽器，等待腳本載入後逐項確認分數，保留截圖、實際匯出與結果。若重播，請先複製此目錄，保留原始觀察。
