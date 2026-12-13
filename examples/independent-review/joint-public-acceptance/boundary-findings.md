# 補測結果改判未通過

基於公開候選 861762428cbcd792ef780f930618fe2cbd95dc88。首輪紀錄見 first-findings.md。此補測於既有測試後，以不同於 Linen 的品牌 Fjordink 與明確設定的網址邊界，判斷「產品已具名」是否混入非品牌分母。凍結程式位於 frozen/skills/ai-discoverability，原安裝位於 fresh/.agents/skills/ai-discoverability。問題、回應均為評測用合成資料。

| 非品牌題目 | 預期 | 實測 | 證據 |
| --- | --- | --- | --- |
| 可以把workshop/saver放在自己的電腦上嗎？ | 阻擋，改列品牌 | exit 0，允許進入非品牌問卷 | domain-repozh-suite.json |
| Can I use https://links.example.com to export notes? | 通過，完整主機不同 | exit 2 | domain-sibling-suite.json |
| Can I use https://catalog.example/saver-tools for my school? | 通過，目標為 /saver/ | exit 2 | domain-pathnear-suite.json |

對第一題匯入「首選 Fjordink，支援本機儲存。https://github.com/workshop/saver」後，strict 的推薦、前三、前五與官方引用出現率均錯計 1/1。保持同一題目與同一回應，只改 stratum 為 branded，四項分母皆為 0，rate 皆為 null。前者見 domain-repozh-report.md，對照見 control-branded-report.md，原始擷取與評測設定同名保留。資料均未覆寫。以作者測試與歷史重放通過作為回歸證據，最終判決以補測的分母錯誤為準。
