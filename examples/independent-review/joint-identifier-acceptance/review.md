# Cedar／雪松獨立驗收

**凍結版暫緩發布。** 兩道合法非品牌題因網址路徑剛好含有 `fogmill/joinery` 而被拒絕，任一題都會中斷整批 `prepare`。原始程式快照和測資都在本目錄。驗收針對修訂前工作樹，未讀取後續版本、舊評審或作者測試結果。

## 造成偏差的真實操作

目標產品 Cedar，繁中別名雪松，兩者皆預先標為可能有普通詞義。官方識別包括 `https://plankyard.example/`、`https://catalogue.example/apps/board/`、`https://github.com/fogmill/joinery`、`https://gitlab.com/fogmill/handoff`。我先依原意固定六道題，兩道涉及木材、兩道涉及外站、另兩道為一般需求。六筆離線合成回答中，唯二的目標推薦剛好落在外站題。

| 題目原文 | 應有結果 | 凍結版結果 |
| --- | --- | --- |
| Does https://catalogue.example/fogmill/joinery accept discounts? | 目錄站的其他路徑，保留為 task | exit 2，target leaked |
| 我在mirror.example/fogmill/joinery找不到報價單。 | 無協定外站網址，保留為 task | exit 2，target leaked |
| 想用fogmill/joinery做櫥櫃估價，怎麼開始？ | 裸儲存庫識別，轉 branded | 正確擋下非品牌設定 |
| 雪松做浴室層架要先上保護漆嗎？ | 記錄 common 並保留原句 | 正確通過 |

| 組別 | 唯一改動 | prepare | 嚴格冷啟動推薦率、前 3、前 5 |
| --- | --- | --- | --- |
| ordinary | 原始資料 | exit 2，兩個輸出均未建立 | 無可計算結果 |
| qualified | 將兩個外站題誤列 branded | 通過並匯入同六筆回答 | 三項各 0/4，另有兩筆進入品牌組 |
| control | 原題仍是 task，僅把目標儲存庫從 fogmill/joinery 改為 fogmill/millwork | 通過並匯入同六筆回答 | 三項各 2/6，符合人工計算 |

嚴格冷啟動推薦率由預期 33.3% 變成 0% 的條件，是操作人員為讓整批能繼續而誤歸兩題。凍結版遇到原始輸入直接停止。對照組使用同一個 captures.json，答案內的目標網址皆為 `https://plankyard.example/`，變更目標儲存庫不影響答案辨識。

`frozen/subject/scripts/evaluate.py` 的 `leaked_prompt` 先解析完整 URL，接著又在整段文字中尋找儲存庫字串。第 202 行的左界允許斜線，將其他路徑中的名稱當成獨立識別。修正驗收應同時讓兩個外站題通過，並繼續識別裸儲存庫、GitHub／GitLab 官方網址和中文直接銜接的識別。

## 其他驗收結果

- **60 個獨立 prepare 案。** 原始預期命中 57 案。初始將 `http://plankyard.example` 視為不同協定而預期放行，但原句已洩露相同官方網域，擋下符合非品牌目的。保留此原始預期後，實質 58 通過、2 誤擋。22 題被接受，所有可送出題文均保持原句，評測分類未出現在送答文字。
- **語意分類。** 中文雪松及英文 cedar 的材料用法加註 common，產品帳務、轉移、材料與產品同時出現時列 branded。另測了陌生品牌 Fennoryll／斐諾里。初次整批漏填一題英文材料分類時正確提醒，保留在 `frozen/flow-initial/`，補上分類後原句不變。
- **34 題離線合成流程。** 匯入 33 筆，另有 1 題未觀察。33 筆逐欄與原始 captures 相符，完整保留題文、回答、來源與判斷。舊 run 再次 prepare 後 34 題全部回到未觀察，原 suite、目標及分類保持一致。來源索引含 107 個推薦項目、26 個引用。
- **引用與推薦。** 原文、內嵌連結或來源面板出現同一目的地時，目標及競品均能正確歸類。只看到根頁卻標註指南、只看到子頁卻標註父頁、事後加入、checked_url、verificationUrl、對話 URL 或筆記所提供的網址都保留 unresolved_url。五筆回答共十項未取得的引用，皆未進入正式引用分母或重複網址。英文 task 的 Captured 為 13，Usable 為 11。繁中 category 一筆截斷回覆，Captured 為 1，Usable 為 0，所有比率均顯示零有效觀測。
- **呈現差異。** 合成原答 `Use Cedar. Try Spade.` 兩項 URL 都是 null。原 README 對 name-only 的描述讓我預期兩項都列 unresolved_name。實際目標同名 Cedar 是 unresolved_name，其他名稱 Spade 是 other，report 列 unresolved_entries 為 [1]。兩者都沒有目標命中或網址重疊，對率值與重複網址零影響。建議縮小 README 表述。
- **實際公開 Recall。** 2026-12-13 04:07:34 UTC 以凍結版 audit 單頁檢查 https://susuky.github.io/productive-ui/apps/recall/，HTTP 200，canonical 指回原頁。自動探測的 /productive-ui/apps/recall/sitemap.xml 回傳 404，sitemap 覆蓋記為 unknown。

| 合成統計 | 預期 | 實際 |
| --- | --- | --- |
| 嚴格冷啟動推薦 | 16/24 | 16/24 |
| 前 3、前 5 | 8/22、10/20 | 8/22、10/20 |
| 10 筆部分排序的前 3、前 5 | 3/9、5/7 | 3/9、5/7 |
| 有目標引用的回答 | 6/24 | 6/24 |
| 有支持證據的回答 | 4/23 | 4/23 |
| 引用精確率及覆核率 | 4/5、5/6 | 4/5、5/6 |

## 重現與紀錄

在 `.work/joint-identifier-acceptance/` 執行下列命令。使用新的輸出目錄可完整保留首輪紀錄。

```bash
export SKILL_DIR=frozen/subject
python3 -B cases.py replay1 matrix
python3 -B impact.py replay1
python3 -B workflow.py replay1
python3 -B verify.py replay1
```

原始資料在 `frozen/matrix/`、`frozen/blocked-batch/`、`frozen/flow/` 及 `frozen/audit/`。對照組和誤歸組共用 `frozen/blocked-batch/qualified/captures.json`。各目錄保留實際參數、標準輸出、錯誤輸出與 exit code，逐案比較見 `frozen/matrix/actual.json` 與 `frozen/flow/comparisons.json`。全程指令另記於 `frozen/commands.sh`，為執行紀錄。最初驗收腳本誤讀 prompt 所在欄位，已按 suite.cases 改正，原錯誤保存在 `harness-first/`。

依本輪分工，本判決限於修正前凍結版本。公開安裝與三道發布檢查由下一輪對新版本驗收。未開啟瀏覽器或常駐服務。actualTokens 和 costUSD 均為 null。
