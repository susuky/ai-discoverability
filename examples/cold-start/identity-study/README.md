# 新產品同名辨識

發布前核對兩個新產品名稱，確認有同領域、不同擁有者的公開產品：

| 本輪產品 | 已觀察到的同名來源 | 發布中的身分線索 |
|---|---|---|
| Subtitle Studio | [splendormagic/Subtitle-Studio](https://github.com/splendormagic/Subtitle-Studio)，字幕編輯與 SRT 匯出 | 網頁標題標示 by susuky；結構化資料列出作者、官方網址及 Productive UI 原始碼 |
| Fairshare | [pedrordgs/fairshare](https://github.com/pedrordgs/fairshare)，共享支出與分帳 | 網頁標題及可見主標題標示 by susuky；官方網址和來源連回 Productive UI |

使用既有評測器核對每個名稱的四種輸入，共 8/8 符合預期。單獨名稱列為 unresolved_name；連至其他擁有者的同名產品列為 other；只有分析者填入官方網址、回答尚未捕捉到該連結時列為 unresolved_url；回答實際包含同一官方網址時才列為 confirmed。

[來源與逐項結果](observations.json) 保存當時的設定與結果。這八筆是辨識規則的構造輸入，搜尋／推薦觀測尚未開始。本次未變更固定題庫、產品身分或分類程式，之後的發布觀測沿用相同條件。

產品曝光策略採用可核對的作者、官方入口、用途與原始碼關聯。後續檢查 AI 回答時，逐一保存真正引用的目的網址，再判定推薦屬於哪個產品。
