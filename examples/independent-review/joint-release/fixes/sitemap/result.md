# Recall 網站地圖複驗

同一公開入口，保留一頁上限。原始結果在 `.work/joint-release-review/`。

| 檢查時間 UTC | 入口狀態 | 地圖 | HTTP | 修前 | 修後 JSON | 修後 Markdown |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-13T03:36:15.124283+00:00 | 200 | https://susuky.github.io/productive-ui/apps/recall/sitemap.xml | 404 | false | [null](final/recall-audit.json) | [unknown](final/recall-audit.md) |
| 2026-12-13T03:36:15.844379+00:00 | 200 | https://susuky.github.io/productive-ui/sitemap.xml | 200 | true | [true](final/recall-sitemap.json) | [yes](final/recall-sitemap.md) |

修前 9 個 HTTP 案例誤報，另重現跨來源宣告被略過後誤判未列入。修後同源範圍與三份地圖上限維持，外站伺服器收到 0 次請求。26 項相鄰測試通過。

原始失敗見 [before.txt](before.txt)、[edge-before.txt](edge-before.txt)。修正後見 [adjacent-final.txt](adjacent-final.txt)、[edge-after.txt](edge-after.txt)。

```bash
PYTHONPATH=tests python3 -B -m unittest -v test_audit test_indexing_intent test_malformed_inputs test_canonical test_bing_controls
python3 skills/ai-discoverability/scripts/audit.py https://susuky.github.io/productive-ui/apps/recall/ --max-pages 1 --output implicit.json --markdown implicit.md
python3 skills/ai-discoverability/scripts/audit.py https://susuky.github.io/productive-ui/apps/recall/ --max-pages 1 --sitemap https://susuky.github.io/productive-ui/sitemap.xml --output explicit.json --markdown explicit.md
```
