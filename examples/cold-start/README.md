# 新工具的首次公開測量

2026-12-12 15:46 UTC 首次探測時，[三條計畫路徑](../strategies/before/public.json)皆回傳 404。這筆發布前狀態保留在原紀錄。首次可操作的公開版本才是各自的上市基準。每套件固定一題品牌搜尋、一題工作搜尋、一題英文單選推薦，與[原四項產品](../strategies/)分開。

| 產品與固定題目 | 公開入口 | 實際使用判準 |
| --- | --- | --- |
| [Subtitle Studio](subtitle-studio.json) | [影片與字幕](https://susuky.github.io/productive-ui/apps/subtitle-studio/) | 用原片與一條過早的字幕，修改文字和時間，匯出 WebVTT，在第二個播放器驗證前一刻未顯示、指定時段文字正確。 |
| [Fairshare](fairshare.json) | [逐項分帳](https://susuky.github.io/productive-ui/apps/fairshare/) | 三人共分 10.00，另各有 2、3、4 元飲料，折 1.00。匯出各人明細，精確到分，總額等於 18.00。 |
| [Area Studio](area-studio.json) | [面積重組](https://susuky.github.io/productive-ui/apps/area-studio/) | 以教材內建題分割再重組，記下原面積、各塊及合計。題本與解答各印一份，確認題本未露答案。 |
| [Court Score](court-score.json) | [桌球記分與交接](https://susuky.github.io/productive-ui/apps/court-score/) | 進入平分、局點及賽末點，改名後復原，離線重開，再於另一個瀏覽器讀入 JSON 並繼續比賽。 |

Court Score 隨本輪將歷史記分原型整理為獨立產品；[發布前入口觀測](court-score-prelaunch.json)與前三款分開保存。其第一次公開可操作版本同樣採下列流程建立上市基準。

## 首次固定公開觀察

[上市紀錄](launch/)以 `31eb921ed` 公開版本保存各產品獨立結果：八題搜尋官方命中 0／8，共 67 列；Gemini 首次三題完整，確認推薦 0／3。Court Score 首次擷取中斷，另開工作階段重試為 0／1，原紀錄持續保留。[完整後測研究](../strategies/after/README.md)列出各產品的來源、實際匯出與下一次重測條件。

## 產品身分

Subtitle Studio 與 Fairshare 各有同領域的同名開源產品。[原始 Repository 與八個辨識案例](identity-study/)記錄名稱、作者、網址及判定結果。後續推薦以回答實際引用的官方入口辨識，單獨出現名稱列為未確認；固定題目及首次公開測量保留原設定。

## 重播流程

使用 Python 3.10+。將第一個參數換成套件檔名，以下示範搜尋。推薦題沿用[前測](../strategies/before/scope-answers.json)的未登入 Gemini Auto 方法。每題新開瀏覽器設定檔，只送出問句，保存完整回答、連結與來源面板。比較條件或入口有變更時另建 run。

```bash
E=skills/ai-discoverability/scripts/evaluate.py
S=subtitle-studio
python3 "$E" prepare --suite "examples/cold-start/$S.json" --kind search \
  --run-id "$S-launch-search" --provider OpenAI --model 'not applicable' \
  --surface 'ChatGPT public search aggregation system1' \
  --search-mode 'system1_search_query, one literal query at a time, recency=365, long response' \
  --country 'not exposed' --device 'cloud tool' \
  --output ".work/$S-search.json" --prompts ".work/$S-search.md"
python3 "$E" prepare --suite "examples/cold-start/$S.json" --kind ai \
  --run-id "$S-launch-answers" --provider Google --model 'Auto (underlying model not exposed)' \
  --surface 'Gemini web, signed out' --search-mode 'Default web interface, no search override' \
  --country 'not exposed' --device 'Chromium desktop, fresh profile for each prompt, 1440x960, en-US' \
  --output ".work/$S-answers.json" --prompts ".work/$S-answers.md"
```

依[匯入格式](../../skills/ai-discoverability/references/measurement.md#import-real-observations)將兩份實測分別交給 `import`。再用 `report` 與 `sources` 讀取同一產品的兩個 run。每款保存公開時間、網址、實際範例、輸出檔與獨立閱讀結果。另查 canonical、sitemap、抓取規則、原始 HTML、渲染後名稱、可見來源與下載路徑。後續在可比較發布或索引有變化時重複原題。
