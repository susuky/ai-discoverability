# 第九輪公開成果後的品牌觀測

**本次兩題品牌搜尋均未出現官方入口，官方命中為0／2，共保留18列結果。** 這是既有固定題庫的 `productive ui` 與 `productive-ui`，沿用搜尋聚合 system1、365天、長回應，每次只送一個原字串。先保存 [觀測計畫](plan.json)，再於2026-12-15 00:07:47–00:07:59 UTC 執行兩個獨立呼叫，兩呼叫同時進行。

[實際匯入的run](productive-ui-search.json) · [原始標題與URL](captures.json) · [CLI報告](report.md) · [同題歷史對照](comparison.json) · [獨立複核通過](independent-review/review.md)

## 固定兩題的比較

| 觀測 | 官方入口命中 | 回傳列數 |
| --- | ---: | ---: |
| 改版前 | 0／2 | 19 |
| 原四產品後測 | 0／2 | 19 |
| 第九輪發布後 | 0／2 | 18 |

兩題本次分別回傳8列和10列。保留服務原順序及重複列，沒有重新排序或去重。返回的名次屬於搜尋聚合結果；本次沒有Google搜尋頁、GitHub搜尋或AI推薦回答。Google名次及這些未執行平台的指標保持未觀測。結果集合未宣告耗盡，目標整體名次為未知；已看到的前3及前5列沒有目標，CLI分母各為2。

## 對應的公開版本

觀測發生在第九輪公開資料部署之後：[Pages run](https://github.com/susuky/productive-ui/actions/runs/49406858760) 的網站版本為 `a0c3a94bc68653648a543d02d6f2328c47797728`，部署於2026-12-14 22:23:45 UTC。儲存庫當時為 `1b39d4bd29a4ef37ca1935b6475add057b302dcc`；後續提交整理測試及歷史資料，網站尚未再次部署。評測器為已獨立驗收的 `5b4a174f0ee3de57d30053d7aef49884f4f7c6da`。

此時點多了已公開的產品實作與匿名比較證據，同題檢索仍為零命中。結果列持續包含其他 Productive 產品、一般UI作品與介面工具。這項觀察支持繼續檢查品牌與用途連結、官方入口的檢索變化；兩題的時間序列沒有隔離哪一個網站修改的效應。

## 保存與重播

`query-1.provider.json` 與 `query-7.provider.json` 保留精確輸入、服務開始與結束時間、全部標題、URL、來源參照和可見的發布／抓取時間。網頁正文摘錄未複製。操作者事前知道本專案，這兩題只列品牌搜尋；沒有將它們計入陌生非品牌推薦。地區未由服務公開，實際模型與Token亦無回執。

本目錄的run由正式CLI `prepare --kind search --stratum branded` 從既有固定題庫建立，再以 `import` 匯入兩筆實際擷取。可在倉庫根重播：

```sh
python3 skills/ai-discoverability/scripts/evaluate.py report \
  examples/strategies/brand-after-ninth/productive-ui-search.json \
  --output .work/brand-ninth-report.json --markdown .work/brand-ninth-report.md
```

原14道搜尋、6道推薦題、原四產品研究與各次平台觀察均維持原檔。此次小樣本只新增兩筆品牌觀察；下一次正式版本比較仍使用完整固定題庫。
