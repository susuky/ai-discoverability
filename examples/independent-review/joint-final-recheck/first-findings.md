# 首輪獨立複驗　需修正

2026-12-13T03:41:15.037466+00:00　使用封存工作樹 CLI、操作文件與原始輸入判讀。下列分數來自合成資料。

## 品牌題混入自發推薦

舊題 10/10、新材料用語 15/15、新產品與明示網址 15/21、歧義判定與明示網址優先 4/4。以下六句都寫明訂閱、團隊、學生或月費，預期 task 退回，改用 branded 保留原句。實際 task、branded 都通過。使用正向推薦模擬六句，冷啟動自發推薦及前 3、前 5 都錄得 6/6，正確非品牌分母應為 0。

- new-brand-02　How much is a Canvas Pro subscription per month?
- new-brand-07　Is there a student plan for Canvas?
- new-brand-09　What is the monthly price of Canvas?
- new-brand-10　Canvas 每位使用者的年費是多少？
- new-brand-17　畫布有學生訂閱優惠嗎？
- new-brand-19　團隊購買 Canvas 每人每月多少錢？

在 .work/joint-final-recheck 下執行以下命令，輸出目錄採用全新名稱。

```bash
python3 names.py frozen rerun
python3 contaminate.py frozen rerun
python3 evidence_probe.py frozen rerun
python3 map_probe.py frozen rerun
bash replay.sh frozen rerun
```

## 其餘檢查

- 兩個產品的推薦與引用來源 22/22，含純文字、Markdown、來源面板、分析補註及只出現官方首頁卻註記指南。只有實際出現的指南計入官方引用。另 1 筆截斷與 1 筆評估不全，Captured 24、Usable 22，推薦 9/22、引用 8/22。
- 網站地圖 19/19。主地圖與子地圖合計最多讀取 3 份，未讀外站，HTTP 測試服務已停止。
- 原案例冷啟動推薦 5/8、前三 3/7、前五 3/6，截斷組 Captured 1、Usable 0，未觀測為空分母。
- 公開 Recall 首頁與 sitemap 均回 200，列於地圖且 canonical 指向自身，頁面稽核沒有列出問題。執行資料見 wt/recall.json。
