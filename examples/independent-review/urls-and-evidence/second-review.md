# AI Discoverability 獨立重驗

**全形冒號後接繁中時漏判一筆。** 新建 26 筆中英文原答，25 筆符合逐筆判定，另有 4 組 HTTP 實驗全部通過。在獨立判定之後執行既有 replay.sh 的 82 例，全部通過。

## 可重現的漏判

punct-5-r1 原答為「建議試用 PaperLantern 記錄展覽。 https://paper-lantern.test/a/guide：下載檔案後即可匯入。」。預期網址於 U+FF1A 結束。實測 report 將推薦與引用均排除，sources 的兩筆 identity 均為 unresolved_url。原答及評斷記錄見 captures.json 和 predictions.json，原始輸出見 report.json、report.md、sources.json、sources.md 和 independent.log。把分隔符號換成 ，。！？；、 均辨識成功。answer_links 的網址邊界字元集合漏列 U+FF1A。

## 獨立輸入與結果

在 repo 根目錄以 python3 -B .work/joint-iteration/independent-repairs/independent.py 執行已凍結的 CLI。原始資料為自建離線測例，英文及繁中各 13 筆。以下 26 筆對每個目標網址同時核對 report 的兩個命中欄及 sources 的兩個 target 欄。

| 判準 | 例數 | 觀察 |
| --- | ---: | --- |
| JSON 回答封裝 | 5 | checked_url、巢狀 verificationUrl、probe 物件、來源內後驗欄位均排除。實際正文網址命中 |
| Markdown 顯示的網址和目的地不同 | 2 | 只有實際目的地能命中 |
| 合法括號與外層標點 | 4 | 保留路徑成對括號、排除外層右括號 |
| 全形標點後接中文 | 7 | 6 筆通過，冒號漏判 |
| 重複斜線 | 2 | /a//guide 與 /a/guide 分開，重複斜線相同時命中 |
| dot segment | 4 | 相對上層、編碼的雙點、跳離專案根、重複斜線後接雙點均符合預期 |
| 引用狀態 | 2 | unreviewed 的支持結果是 null，unsupported 為 false |

format-check.txt 已逐筆核對 26 筆報告及 52 筆來源記錄。JSON 與 Markdown 均呈現英文 8/13、繁中 10/13，冒號漏判應使繁中修回 11/13。現況共命中 18/26，支持 16、未支持 1、未審 1。支持回答為 16/25，精準率 16/17，審查覆蓋 17/18。未排序的 Top 3、Top 5 分母均為 0，JSON 為 null，Markdown 顯示 — (0 valid)。

## 連結來源與原案例

linked.py 使用本機 HTTP 服務，保留 entry.html、document.html、linked.log 和各組 *-evidence.json 中的 GET、輸出與退出碼。`支援<strong>繁中</strong>排版示例` 及 `精準<strong>繁中</strong>比對`的行內文字正確識別，英文行內空白也正確。中文 href 路徑與查詢經 UTF-8 百分比編碼，伺服器收到 /exhibition/作品集/開幕(新版).html?主題=插畫，片段留在鏈結比對。錯字退出 1，異動片段退出 1 且只讀入口頁。

原案例執行命令為 `bash .work/joint-iteration/independent-evaluator/replay.sh ../independent-repairs/original82 "$PWD/skills/ai-discoverability"`。保留 replay.log 與 original82/。原測例 AI 26/26、harbor 2/2、edges 16/16、search 5/5、names 16/16、HTTP 17/17，合計 82/82，程序退出 0。
