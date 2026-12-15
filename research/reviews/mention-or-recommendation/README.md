# 一份明確推薦，兩種零命中

[初次試用原判](first-read.md) · [實際輸出欄位](observed-fields.json) · [身分辨識對照](named-control.json) · [實際離線匯出](recall-transfer.json)

**建議在中英文首頁重播結果及主範例先解釋 Target 欄。** 說明目前已有「Gemini 選 Anki」及「Recall 為 0/1」，但讀者開第一張表會看到 Anki 那列標示 no，且 URL 為空。會不會推薦、推薦列能否核對為受測產品、來源是否支持某項說法，是三個可以分別查證的問題。

## 看同一份回答

1. [原文](../../../examples/strategies/after/recall-answers.json#L60)明確給出 Anki 為唯一首選。相對地，[兩個品牌提問](../../../examples/productive-ui/discovery/recommendation-bank.json#L118-L201)在問題裡就出現 Productive UI，兩份回答皆重複名稱、無法確認官方對象，推薦清單為空。
2. [擷取的推薦列](../../../examples/strategies/after/recall-answers.json#L171-L178)保留 Anki、rank 1、url null。CLI 重放既有註記。五個引用目的地包含 Anki 文件及第三方網站，並未提供這次對照指定的產品首頁。後來獨立開啟 [Anki 官網](https://apps.ankiweb.net/) 得到 HTTP 200，保留該查證與原始回答的差異。
3. [原判第 2、4 筆](../../../examples/strategies/after/recall-answers.json#L188-L210)分別檢查欄位對應及在 iPhone 開啟檔案。[匯入手冊](https://docs.ankiweb.net/manual/importing/text-files)只說明前者。[手機指南](https://docs.ankiweb.net/ankimobile/deck-list)另有操作指引。不能拿後查的網址改算 Gemini 原先的支持率。

| 受測身分 | 推薦原句 | 來源索引 identity | 顯示的 Target | unresolved_entries | 確認推薦命中 |
| --- | --- | --- | --- | --- | --- |
| 原案 Recall | 選 Anki | other | no | [] | 0/1 |
| 另設 Anki，指定 apps.ankiweb.net 首頁 | 同一句 | unresolved_name | unresolved | [1] | 0/1 |

兩組的 `target_recommended`、`target_cited` 皆為 false，引用正確率分母為 0。後者的名稱符合，推薦列的網址卻為空。這裡的 0/1 只表示沒有可確認為此受測目的地的推薦。讀者應先讀選擇語句，再核對原回答、行內連結或來源面板能否支持身分，最後逐項查證實際操作。只提及品牌時，應先修正使用者實際走錯的入口。已有推薦卻缺步驟時，可在該步驟直接附可操作輸入與結果。

## 離線重播

原案及對照均使用同一份既有 Gemini 擷取。對照使用暫存獨立題組與相同方法執行 prepare、import、report、sources，四步皆退出 0。對照只改受測身分及執行識別，並未新增回答。下方直接使用保存的對照及專案原始檔。輸出欄位檔中的 original-replay 是原案重新匯入時的執行名稱。

```bash
E=skills/ai-discoverability/scripts/evaluate.py
A=examples/strategies/after/recall-answers.json
B=research/reviews/mention-or-recommendation/named-control.json
python3 "$E" sources "$A" "$B" --markdown .work/pair.md
python3 "$E" report "$A" "$B" --markdown .work/result.md --output .work/result.json
```

比較兩張 Recommendations 表的首列及兩份報表的未確認提示。上述命令已從專案根目錄驗證。初判提及的暫存路徑為當時重播環境，長期證據以本目錄與原案為準。

## 第一輪環境與異常

首輪在空目錄依 README 執行 npm 互動安裝，僅該暫存安裝環境另設 HOME。正式安裝來源為 susuky/ai-discoverability，基線版本 d57ea45。獨立瀏覽器還原與身分辨識對照使用主機既有設定。首次 urllib 對 SkillMD 回 403，Chromium 可正常讀到目錄與四個實際 GitHub 來源。首次錄製在 Again 精確名稱逾時，讀取完整按鈕名稱後同一路徑通過。另有兩次 ll1 程序額度已滿，程序尚未建立，稍後重試完成。首次操作未修改產品、原始答案或固定題組。
