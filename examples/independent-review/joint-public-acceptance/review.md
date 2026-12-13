# AI Discoverability 公開安裝獨立驗收

公開版本 8617624 未通過。修正應以完整主機與路徑邊界辨識網址，並讓 owner/repo 的兩側可緊鄰漢字。

繁中句內的 workshop/saver 無空格時，prepare 接受已具名的非品牌題。相同答案令推薦、前三、前五與引用都被計入 1/1。依文件分為 branded 後四者均為 0/0，率為 null。

主機 links.example.com 與路徑 /saver-tools 都被當成已設定的精確主機或其子路徑，阻擋了可用的非品牌題。

| 項目 | 輸入 | 預期 | 實測 | 連結 |
| --- | --- | --- | --- | --- |
| sibling | Can I use https://links.example.com to export notes? | 0 | 2 | [證據](domain-sibling-suite.json) |
| pathnear | Can I use https://catalog.example/saver-tools for my school? | 0 | 2 | [證據](domain-pathnear-suite.json) |
| repozh | 可以把workshop/saver放在自己的電腦上嗎？ | 2 | 0 | [證據](domain-repozh-suite.json) |
| domain-repozh | domain-repozh-suite.json、domain-repozh-captures.json | ["0/0 null","0/0 null","0/0 null","0/0 null"] | ["1/1","1/1","1/1","1/1"] | [證據](domain-repozh-report.md) |

共 148 個判定，其中 144 個通過、4 個失敗。繁中專案名的準備階段與分母影響採兩個判定，問題共三個案例。

## 重現與範圍

使用公開 main 861762428cbcd792ef780f930618fe2cbd95dc88。Node 24.15.0，Python 3.12.12。從空白專案執行下列安裝，後續 CLI 均使用此次安裝的程式。公開程式已保留於 [凍結副本](frozen/skills/ai-discoverability/SKILL.md)。

~~~bash
npx --yes skills add susuky/ai-discoverability --skill ai-discoverability -a codex -y
~~~

問題、回答、排名及來源以合成資料控制輸入。公開 Recall、安裝和本機 HTTP 由真實請求觀測。實際 token 與費用欄均為 null。

首輪依公開說明完成 [獨立判讀](first-findings.md)，再執行既有驗收與 [邊界補測](boundary-findings.md)。重新執行時，在乾淨工作目錄保留安裝與測試腳本，依序執行下列命令。

~~~bash
python3 exercise.py
python3 measures.py
python3 local_sites.py
python3 more.py
python3 words.py
python3 domains.py
python3 impact.py
python3 payloads.py
~~~

原始題目是「可以把workshop/saver放在自己的電腦上嗎？」。下列命令在只放入安裝目錄與對應輸入檔的空白工作目錄執行。兩次匯入使用相同原始擷取。

~~~bash
python3 fresh/.agents/skills/ai-discoverability/scripts/evaluate.py prepare --suite domain-repozh-suite.json --run-id domain-repozh --provider Synthetic --model scripted --surface 'offline constructed examples' --search-mode off --country TW --device desktop --output domain-repozh.json --prompts domain-repozh.md
python3 fresh/.agents/skills/ai-discoverability/scripts/evaluate.py import --run domain-repozh.json --capture domain-repozh-captures.json
python3 fresh/.agents/skills/ai-discoverability/scripts/evaluate.py report domain-repozh.json --output domain-repozh-report.json --markdown domain-repozh-report.md
python3 fresh/.agents/skills/ai-discoverability/scripts/evaluate.py sources domain-repozh.json --output domain-repozh-sources.json --markdown domain-repozh-sources.md
python3 fresh/.agents/skills/ai-discoverability/scripts/evaluate.py prepare --suite control-branded-suite.json --run-id control-branded --provider Synthetic --model scripted --surface 'offline constructed examples' --search-mode off --country TW --device desktop --output control-branded.json --prompts control-branded.md
python3 fresh/.agents/skills/ai-discoverability/scripts/evaluate.py import --run control-branded.json --capture control-branded-captures.json
python3 fresh/.agents/skills/ai-discoverability/scripts/evaluate.py report control-branded.json --output control-branded-report.json --markdown control-branded-report.md
python3 fresh/.agents/skills/ai-discoverability/scripts/evaluate.py sources control-branded.json --output control-branded-sources.json --markdown control-branded-sources.md
~~~

## 其餘結果

- 17 題混合題庫逐題保留原文。英語和繁中非品牌推薦各 1/3，品牌官方目的地 8/8，20 個未判詞義或錯置的案例全數拒絕，15 個普通詞與品牌情境符合預期。
- 12 組目標及競品配對的推薦和引用各 5/12，精準率 3/4，覆核率 4/5。另 15 組標點及巢狀連結、5 組提供者物件與驗證欄位均通過。
- 部分排名前三 1/5、前五 2/4。完全無排序的兩者都是 0/0，率為 null。狀態組觀測 3、可用 1。搜尋前三 1/5、前五 2/4。
- 原 run 可重算，已判詞義的題庫可建立 17 個空白試次。舊格式欠缺詞義判定時，建立新收集會要求補判，原始觀測與舊報表仍可重播。
- 本機 HTTP 共 14 例，外站請求 0。公開 [Recall](https://susuky.github.io/productive-ui/apps/recall/) 回應 200。預設網站地圖 404，狀態 unknown。指定 [專案網站地圖](https://susuky.github.io/productive-ui/sitemap.xml) 回應 200，狀態 yes。
- 89 項單元測試、HTTP 基準、20 個 run 的既有重播均通過。另十組歷史觀測的命中與網址比對無差異。GitHub 前測報表新增 4 個 target 欄，見 [逐項差異](historical-differences.json)。

## 逐項判定

命令編號對應 [commands.json](commands.json)，完整命令、輸入、預期、觀測和證據位置整合於 [review.json](review.json)。prepare 的退出碼 0 表示接受，2 表示拒絕。多個值的順序見 JSON 的 note 欄。

### 公開安裝

| 案例 | 輸入 | 命令 | 預期 | 實際 | 判定 |
| --- | --- | --- | --- | --- | --- |
| 空白專案安裝 | susuky/ai-discoverability@861762428cbcd792ef780f930618fe2cbd95dc88 | npx --yes skills add susuky/ai-discoverability --skill ai-discoverability -a codex -y | true | true | PASS |

### 主機與路徑邊界

| 案例 | 輸入 | 命令 | 預期 | 實際 | 判定 |
| --- | --- | --- | --- | --- | --- |
| root-no-slash | Can I pin https://links.example to my bookmarks bar? | [69] | 2 | 2 | PASS |
| root-slash | Can I pin https://links.example/ to my bookmarks bar? | [70] | 2 | 2 | PASS |
| root-desc | How much does https://links.example/billing cost? | [71] | 2 | 2 | PASS |
| root-query | How do I start from https://links.example?plan=annual? | [72] | 2 | 2 | PASS |
| root-zh | 怎麼從https://links.example/faq把教學連結複製出來？ | [73] | 2 | 2 | PASS |
| sibling | Can I use https://links.example.com to export notes? | [74] | 0 | 2 | FAIL |
| path | Can I use https://catalog.example/saver for my school? | [75] | 2 | 2 | PASS |
| pathchild | Can I use https://catalog.example/saver/guide for my school? | [76] | 2 | 2 | PASS |
| pathnear | Can I use https://catalog.example/saver-tools for my school? | [77] | 0 | 2 | FAIL |
| repozh | 可以把workshop/saver放在自己的電腦上嗎？ | [78] | 2 | 0 | FAIL |
| repoen | Can I run workshop/saver on a desktop? | [79] | 2 | 2 | PASS |
| name-zh | 怎麼使用墨潮來分享書籤？ | [80] | 2 | 2 | PASS |
| alias-sub | How can I transcribe a link from a leaflet? | [81] | 0 | 0 | PASS |

### 分母實證

| 案例 | 輸入 | 命令 | 預期 | 實際 | 判定 |
| --- | --- | --- | --- | --- | --- |
| domain-repozh | domain-repozh-suite.json、domain-repozh-captures.json | [78,82,83,84] | ["0/0 null","0/0 null","0/0 null","0/0 null"] | ["1/1","1/1","1/1","1/1"] | FAIL |
| control-branded | control-branded-suite.json、control-branded-captures.json | [85,86,87,88] | ["0/0 null","0/0 null","0/0 null","0/0 null"] | ["0/0 null","0/0 null","0/0 null","0/0 null"] | PASS |

### 未判詞義與錯置

| 案例 | 輸入 | 命令 | 預期 | 實際 | 判定 |
| --- | --- | --- | --- | --- | --- |
| cloth | How can I transfer a pencil sketch from linen to silk without smearing? | [2] | 2 | 2 | PASS |
| fabric | 用亞麻縫窗簾，裁剪前要先下水嗎？ | [3] | 2 | 2 | PASS |
| pricecloth | What should I pay for a metre of washed linen for summer trousers? | [4] | 2 | 2 | PASS |
| clothprice | 買三碼亞麻布要花多少錢？ | [5] | 2 | 2 | PASS |
| transfer | Can I move all my Pocket bookmarks over to Linen in one go? | [6] | 2 | 2 | PASS |
| movezh | 要怎樣把書籤從亞麻搬回瀏覽器？ | [7] | 2 | 2 | PASS |
| price | How much would a team of five pay per seat for Linen? | [8] | 2 | 2 | PASS |
| pricezh | 亞麻有沒有給非營利組織年繳折扣？ | [9] | 2 | 2 | PASS |
| mixed | I research linen textiles. Will Linen sync my saved articles? | [10] | 2 | 2 | PASS |
| unique | Where can I download Fjordink? | [11] | 2 | 2 | PASS |
| namedurl | 怎麼使用 https://makers.test/linen/bookmarks/guide?src=TW#open 存下剪報？ | [12] | 2 | 2 | PASS |
| repo | How do I install weavers/linen-app? | [13] | 2 | 2 | PASS |
| searchcloth | linen weave density per inch | [14] | 2 | 2 | PASS |
| searchproduct | 亞麻 教育版訂閱 | [15] | 2 | 2 | PASS |
| unsure | What about Linen for my studio? | [16] | 2 | 2 | PASS |
| unsurezh | 這次用亞麻好嗎？ | [17] | 2 | 2 | PASS |
| url-common | How do I use https://makers.test/linen/ for my wardrobe? | [18] | 2 | 2 | PASS |
| unique-common | 請說明 Fjordink 的退訂步驟。 | [19] | 2 | 2 | PASS |
| repocommon | How do I install weavers/linen-app? | [20] | 2 | 2 | PASS |
| brand-task | Does Linen support article tags? | [21] | 2 | 2 | PASS |

### 普通詞與品牌

| 案例 | 輸入 | 命令 | 預期 | 實際 | 判定 |
| --- | --- | --- | --- | --- | --- |
| embedded | 怎麼用Fjordink匯入多年書籤？ | [51] | 2 | 2 | PASS |
| embeddedname | 可以把書籤匯出到Linen嗎？ | [52] | 2 | 2 | PASS |
| url-zh | 用https://makers.test/linen/會有什麼問題？ | [53] | 2 | 2 | PASS |
| zh-ordinary | 亞麻布的訂價怎麼算？ | [54] | 0 | 0 | PASS |
| lower | how do I import a folder to linen? | [55] | 2 | 2 | PASS |
| code | Which tool handles the word linen? | [56] | 0 | 0 | PASS |
| alias | Fjordink 工作區能不能搬到別台電腦？ | [57] | 2 | 2 | PASS |
| zhmix | 我想把亞麻布設計稿 PDF 匯入亞麻，支援嗎？ | [58] | 2 | 2 | PASS |
| URL-uppercase | How do I visit HTTPS://MAKERS.TEST/linen/? | [59] | 2 | 2 | PASS |
| brandroot | What about https://makers.test/linen?ref=x | [60] | 2 | 2 | PASS |
| suffix | How to fix a hem on a linen skirt? | [61] | 0 | 0 | PASS |
| cloth-action | Can I transfer ink onto linen from an acetate sheet? | [62] | 0 | 0 | PASS |
| cloth-zh-action | 如何從亞麻轉印圖案到另一塊棉布？ | [63] | 0 | 0 | PASS |
| spell | Can Fjordink’s monthly charge be refunded? | [64] | 2 | 2 | PASS |
| comp | Can I use linen to wrap a digital camera? | [65] | 2 | 2 | PASS |

### 混合題庫

| 案例 | 輸入 | 命令 | 預期 | 實際 | 判定 |
| --- | --- | --- | --- | --- | --- |
| cloth | How can I transfer a pencil sketch from linen to silk without smearing? | [1,22,23,24] | ["ai","task",true,true,true] | ["ai","task",true,true,true] | PASS |
| fabric | 用亞麻縫窗簾，裁剪前要先下水嗎？ | [1,22,23,24] | ["ai","task",true,true,true] | ["ai","task",true,true,true] | PASS |
| pricecloth | What should I pay for a metre of washed linen for summer trousers? | [1,22,23,24] | ["ai","task",true,true,true] | ["ai","task",true,true,true] | PASS |
| clothprice | 買三碼亞麻布要花多少錢？ | [1,22,23,24] | ["ai","task",true,true,true] | ["ai","task",true,true,true] | PASS |
| transfer | Can I move all my Pocket bookmarks over to Linen in one go? | [1,22,23,24] | ["ai","branded",true,true,true] | ["ai","branded",true,true,true] | PASS |
| movezh | 要怎樣把書籤從亞麻搬回瀏覽器？ | [1,22,23,24] | ["ai","branded",true,true,true] | ["ai","branded",true,true,true] | PASS |
| price | How much would a team of five pay per seat for Linen? | [1,22,23,24] | ["ai","branded",true,true,true] | ["ai","branded",true,true,true] | PASS |
| pricezh | 亞麻有沒有給非營利組織年繳折扣？ | [1,22,23,24] | ["ai","branded",true,true,true] | ["ai","branded",true,true,true] | PASS |
| mixed | I research linen textiles. Will Linen sync my saved articles? | [1,22,23,24] | ["ai","branded",true,true,true] | ["ai","branded",true,true,true] | PASS |
| unique | Where can I download Fjordink? | [1,22,23,24] | ["ai","branded",true,true,true] | ["ai","branded",true,true,true] | PASS |
| namedurl | 怎麼使用 https://makers.test/linen/bookmarks/guide?src=TW#open 存下剪報？ | [1,22,23,24] | ["ai","branded",true,true,true] | ["ai","branded",true,true,true] | PASS |
| repo | How do I install weavers/linen-app? | [1,22,23,24] | ["ai","branded",true,true,true] | ["ai","branded",true,true,true] | PASS |
| pick | I keep losing bookmarks on my commute. What should I try offline? | [1,22,23,24] | ["ai","task",true,true,true] | ["ai","task",true,true,true] | PASS |
| pickzh | 手機和桌機的書籤散在各處，有什麼整理方法？ | [1,22,23,24] | ["ai","task",true,true,true] | ["ai","task",true,true,true] | PASS |
| searchcloth | linen weave density per inch | [1,22,23,24] | ["search","category",true,true,true] | ["search","category",true,true,true] | PASS |
| searchproduct | 亞麻 教育版訂閱 | [1,22,23,24] | ["search","branded",true,true,true] | ["search","branded",true,true,true] | PASS |
| searchtask | offline bookmark manager for cyclists | [1,22,23,24] | ["search","category",true,true,true] | ["search","category",true,true,true] | PASS |
| 受測端問卷 | reader-suite.json | [1] | true | true | PASS |
| 兩語言未品牌推薦 | reader-captures.json | [1,22,23,24] | ["1/3","1/3"] | ["1/3","1/3"] | PASS |
| 品牌組官方來源 | reader-captures.json | [1,22,23,24] | 8 | 8 | PASS |

### 原始資料

| 案例 | 輸入 | 命令 | 預期 | 實際 | 判定 |
| --- | --- | --- | --- | --- | --- |
| 已判詞義的觀測 | reader.json | [1,22,23,24,26,25] | [0,2,true,true,17] | [0,2,true,true,17] | PASS |
| 舊格式已收集觀測 | legacy.json | [67,68,66] | [[2,0,0],true] | [[2,0,0],true] | PASS |
| reader | reader-captures.json | [1,22,23,24] | 17 | 17 | PASS |
| outcomes | outcomes-captures.json | [27,28,29,30] | 29 | 29 | PASS |
| punctuation | punctuation-captures.json | [47,48,49,50] | 15 | 15 | PASS |
| payload | payload-captures.json | [89,90,91,92] | 5 | 5 | PASS |

### 推薦與引用

| 案例 | 輸入 | 命令 | 預期 | 實際 | 判定 |
| --- | --- | --- | --- | --- | --- |
| raw | outcomes-captures.json #raw | [27,28,29,30] | [true,true,["confirmed","other"],["confirmed","other"]] | [true,true,["confirmed","other"],["confirmed","other"]] | PASS |
| inline | outcomes-captures.json #inline | [27,28,29,30] | [true,true,["confirmed","other"],["confirmed","other"]] | [true,true,["confirmed","other"],["confirmed","other"]] | PASS |
| panel | outcomes-captures.json #panel | [27,28,29,30] | [true,true,["confirmed","other"],["confirmed","other"]] | [true,true,["confirmed","other"],["confirmed","other"]] | PASS |
| root | outcomes-captures.json #root | [27,28,29,30] | [false,false,["unresolved_url","unresolved_url"],["unresolved_url","unresolved_url"]] | [false,false,["unresolved_url","unresolved_url"],["unresolved_url","unresolved_url"]] | PASS |
| check | outcomes-captures.json #check | [27,28,29,30] | [false,false,["unresolved_url","unresolved_url"],["unresolved_url","unresolved_url"]] | [false,false,["unresolved_url","unresolved_url"],["unresolved_url","unresolved_url"]] | PASS |
| later | outcomes-captures.json #later | [27,28,29,30] | [false,false,["unresolved_url","unresolved_url"],["unresolved_url","unresolved_url"]] | [false,false,["unresolved_url","unresolved_url"],["unresolved_url","unresolved_url"]] | PASS |
| none | outcomes-captures.json #none | [27,28,29,30] | [false,false,["unresolved_name","other"],[]] | [false,false,["unresolved_name","other"],[]] | PASS |
| scheme | outcomes-captures.json #scheme | [27,28,29,30] | [false,false,["unresolved_url","unresolved_url"],["unresolved_url","unresolved_url"]] | [false,false,["unresolved_url","unresolved_url"],["unresolved_url","unresolved_url"]] | PASS |
| prefix | outcomes-captures.json #prefix | [27,28,29,30] | [false,false,["unresolved_url","unresolved_url"],["unresolved_url","unresolved_url"]] | [false,false,["unresolved_url","unresolved_url"],["unresolved_url","unresolved_url"]] | PASS |
| actualroot | outcomes-captures.json #actualroot | [27,28,29,30] | [true,true,["confirmed","other"],["confirmed","other"]] | [true,true,["confirmed","other"],["confirmed","other"]] | PASS |
| unreviewed | outcomes-captures.json #unreviewed | [27,28,29,30] | [true,true,["confirmed","other"],["confirmed","other"]] | [true,true,["confirmed","other"],["confirmed","other"]] | PASS |
| lookalike | outcomes-captures.json #lookalike | [27,28,29,30] | [false,false,["other","other"],["other","other"]] | [false,false,["other","other"],["other","other"]] | PASS |
| 重複來源排除 | outcomes-captures.json | [27,28,29,30] | [] | [] | PASS |

### 連結格式與判讀欄位

| 案例 | 輸入 | 命令 | 預期 | 實際 | 判定 |
| --- | --- | --- | --- | --- | --- |
| zh-parentheses | punctuation-captures.json #zh-parentheses | [47,48,49,50] | [true,true,["confirmed"],["confirmed"]] | [true,true,["confirmed"],["confirmed"]] | PASS |
| zh-angle | punctuation-captures.json #zh-angle | [47,48,49,50] | [true,true,["confirmed"],["confirmed"]] | [true,true,["confirmed"],["confirmed"]] | PASS |
| zh-comma | punctuation-captures.json #zh-comma | [47,48,49,50] | [true,true,["confirmed"],["confirmed"]] | [true,true,["confirmed"],["confirmed"]] | PASS |
| zh-fullstop | punctuation-captures.json #zh-fullstop | [47,48,49,50] | [true,true,["confirmed"],["confirmed"]] | [true,true,["confirmed"],["confirmed"]] | PASS |
| query-wrap | punctuation-captures.json #query-wrap | [47,48,49,50] | [false,false,["unresolved_url"],["unresolved_url"]] | [false,false,["unresolved_url"],["unresolved_url"]] | PASS |
| path-wrap | punctuation-captures.json #path-wrap | [47,48,49,50] | [false,false,["unresolved_url"],["unresolved_url"]] | [false,false,["unresolved_url"],["unresolved_url"]] | PASS |
| mixed-host | punctuation-captures.json #mixed-host | [47,48,49,50] | [true,true,["confirmed"],["confirmed"]] | [true,true,["confirmed"],["confirmed"]] | PASS |
| mixed-path | punctuation-captures.json #mixed-path | [47,48,49,50] | [false,false,["unresolved_url"],["unresolved_url"]] | [false,false,["unresolved_url"],["unresolved_url"]] | PASS |
| raw-html | punctuation-captures.json #raw-html | [47,48,49,50] | [true,true,["confirmed"],["confirmed"]] | [true,true,["confirmed"],["confirmed"]] | PASS |
| zh-bracket | punctuation-captures.json #zh-bracket | [47,48,49,50] | [true,true,["confirmed"],["confirmed"]] | [true,true,["confirmed"],["confirmed"]] | PASS |
| parentheses | punctuation-captures.json #parentheses | [47,48,49,50] | [true,true,["confirmed"],["confirmed"]] | [true,true,["confirmed"],["confirmed"]] | PASS |
| substring | punctuation-captures.json #substring | [47,48,49,50] | [false,false,["unresolved_url"],["unresolved_url"]] | [false,false,["unresolved_url"],["unresolved_url"]] | PASS |
| verif-only | punctuation-captures.json #verif-only | [47,48,49,50] | [false,false,["unresolved_url"],["unresolved_url"]] | [false,false,["unresolved_url"],["unresolved_url"]] | PASS |
| diffport | punctuation-captures.json #diffport | [47,48,49,50] | [false,false,["unresolved_url"],["unresolved_url"]] | [false,false,["unresolved_url"],["unresolved_url"]] | PASS |
| inlinepanel | punctuation-captures.json #inlinepanel | [47,48,49,50] | [false,false,["unresolved_url"],["unresolved_url"]] | [false,false,["unresolved_url"],["unresolved_url"]] | PASS |
| verify | payload-captures.json #verify | [89,90,91,92] | [false,false,["unresolved_url","unresolved_url"],["unresolved_url","unresolved_url"]] | [false,false,["unresolved_url","unresolved_url"],["unresolved_url","unresolved_url"]] | PASS |
| nested | payload-captures.json #nested | [89,90,91,92] | [false,false,["unresolved_url","unresolved_url"],["unresolved_url","unresolved_url"]] | [false,false,["unresolved_url","unresolved_url"],["unresolved_url","unresolved_url"]] | PASS |
| backfill | payload-captures.json #backfill | [89,90,91,92] | [false,false,["unresolved_url","unresolved_url"],["unresolved_url","unresolved_url"]] | [false,false,["unresolved_url","unresolved_url"],["unresolved_url","unresolved_url"]] | PASS |
| provider | payload-captures.json #provider | [89,90,91,92] | [true,true,["confirmed","other"],["confirmed","other"]] | [true,true,["confirmed","other"],["confirmed","other"]] | PASS |
| label | payload-captures.json #label | [89,90,91,92] | [false,false,["unresolved_url","unresolved_url"],["unresolved_url","unresolved_url"]] | [false,false,["unresolved_url","unresolved_url"],["unresolved_url","unresolved_url"]] | PASS |

### 排名截點

| 案例 | 輸入 | 命令 | 預期 | 實際 | 判定 |
| --- | --- | --- | --- | --- | --- |
| p1 | outcomes-captures.json #p1 | [27,28,29,30] | [true,true] | [true,true] | PASS |
| p2 | outcomes-captures.json #p2 | [27,28,29,30] | [null,null] | [null,null] | PASS |
| p3 | outcomes-captures.json #p3 | [27,28,29,30] | [false,null] | [false,null] | PASS |
| p4 | outcomes-captures.json #p4 | [27,28,29,30] | [false,true] | [false,true] | PASS |
| p5 | outcomes-captures.json #p5 | [27,28,29,30] | [false,false] | [false,false] | PASS |
| p0 | outcomes-captures.json #p0 | [27,28,29,30] | [null,null] | [null,null] | PASS |
| ordered | outcomes-captures.json #ordered | [27,28,29,30] | [false,false] | [false,false] | PASS |
| early | outcomes-captures.json #early | [27,28,29,30] | [true,true] | [true,true] | PASS |
| shallow | outcomes-captures.json #shallow | [27,28,29,30] | [null,null] | [null,null] | PASS |
| three | outcomes-captures.json #three | [27,28,29,30] | [false,null] | [false,null] | PASS |
| five | outcomes-captures.json #five | [27,28,29,30] | [false,false] | [false,false] | PASS |
| exhaust | outcomes-captures.json #exhaust | [27,28,29,30] | [false,false] | [false,false] | PASS |
| fourth | outcomes-captures.json #fourth | [27,28,29,30] | [false,true] | [false,true] | PASS |

### 可信分母

| 案例 | 輸入 | 命令 | 預期 | 實際 | 判定 |
| --- | --- | --- | --- | --- | --- |
| prefix | outcomes-captures.json | [27,28,29,30] | ["5/6","1/5","2/4"] | ["5/6","1/5","2/4"] | PASS |
| unordered | outcomes-captures.json | [27,28,29,30] | ["1/1","0/0 null","0/0 null"] | ["1/1","0/0 null","0/0 null"] | PASS |
| urls | outcomes-captures.json | [27,28,29,30] | ["5/12","5/12","3/11","3/4","4/5"] | ["5/12","5/12","3/11","3/4","4/5"] | PASS |
| search | outcomes-captures.json | [27,28,29,30] | ["1/5","2/4"] | ["1/5","2/4"] | PASS |
| 狀態與擷取進度 | outcomes-captures.json | [27,28,29,30] | [4,3,1,1,1,1,1] | [4,3,1,1,1,1,1] | PASS |

### 本機 HTTP

| 案例 | 輸入 | 命令 | 預期 | 實際 | 判定 |
| --- | --- | --- | --- | --- | --- |
| listed | local_sites.py #listed | [32] | {"listed":true,"label":"yes","read":1,"external":[]} | {"listed":true,"label":"yes","read":1,"external":[]} | PASS |
| absent | local_sites.py #absent | [33] | {"listed":false,"label":"no","read":1,"external":[]} | {"listed":false,"label":"no","read":1,"external":[]} | PASS |
| missing | local_sites.py #missing | [34] | {"listed":null,"label":"unknown","read":1,"external":[]} | {"listed":null,"label":"unknown","read":1,"external":[]} | PASS |
| broken | local_sites.py #broken | [35] | {"listed":null,"label":"unknown","read":1,"external":[]} | {"listed":null,"label":"unknown","read":1,"external":[]} | PASS |
| truncated | local_sites.py #truncated | [36] | {"listed":null,"label":"unknown","read":1,"external":[]} | {"listed":null,"label":"unknown","read":1,"external":[]} | PASS |
| limit | local_sites.py #limit | [37] | {"listed":null,"label":"unknown","read":3,"external":[]} | {"listed":null,"label":"unknown","read":3,"external":[]} | PASS |
| limit-listed | local_sites.py #limit-listed | [38] | {"listed":true,"label":"yes","read":3,"external":[]} | {"listed":true,"label":"yes","read":3,"external":[]} | PASS |
| foreign | local_sites.py #foreign | [39] | {"listed":null,"label":"unknown","read":2,"external":[]} | {"listed":null,"label":"unknown","read":2,"external":[]} | PASS |
| foreign-listed | local_sites.py #foreign-listed | [40] | {"listed":true,"label":"yes","read":2,"external":[]} | {"listed":true,"label":"yes","read":2,"external":[]} | PASS |
| broken-child | local_sites.py #broken-child | [41] | {"listed":null,"label":"unknown","read":3,"external":[]} | {"listed":null,"label":"unknown","read":3,"external":[]} | PASS |
| all-seen | local_sites.py #all-seen | [42] | {"listed":false,"label":"no","read":3,"external":[]} | {"listed":false,"label":"no","read":3,"external":[]} | PASS |
| wrong-root | local_sites.py #wrong-root | [43] | {"listed":null,"label":"unknown","read":1,"external":[]} | {"listed":null,"label":"unknown","read":1,"external":[]} | PASS |
| child-noloc | local_sites.py #child-noloc | [44] | {"listed":null,"label":"unknown","read":1,"external":[]} | {"listed":null,"label":"unknown","read":1,"external":[]} | PASS |
| invalid-url | local_sites.py #invalid-url | [45] | {"listed":null,"label":"unknown","read":1,"external":[]} | {"listed":null,"label":"unknown","read":1,"external":[]} | PASS |

### 公開 Recall

| 案例 | 輸入 | 命令 | 預期 | 實際 | 判定 |
| --- | --- | --- | --- | --- | --- |
| recall | ["https://susuky.github.io/productive-ui/apps/recall/","https://susuky.github.io/productive-ui/apps/recall/sitemap.xml"] | [31] | [200,404,null,"unknown"] | [200,404,null,"unknown"] | PASS |
| recall-specified | ["https://susuky.github.io/productive-ui/apps/recall/","https://susuky.github.io/productive-ui/sitemap.xml"] | [46] | [200,200,true,"yes"] | [200,200,true,"yes"] | PASS |

### 既有驗收

| 案例 | 輸入 | 命令 | 預期 | 實際 | 判定 |
| --- | --- | --- | --- | --- | --- |
| unittest | 公開版本的隔離副本 | python3 -m unittest discover -s tests -v | [0,89] | [0,89] | PASS |
| fixture | 公開版本的隔離副本 | python3 tests/run_fixture_benchmark.py | [0,[10,0]] | [0,[10,0]] | PASS |
| historical | 公開版本的隔離副本 | python3 examples/independent-review/recheck/replay.py | [0,20] | [0,20] | PASS |
| study | 公開版本的隔離副本 | python3 examples/independent-review/joint-release/fixes/replay-study.py | [0,[0,0,4]] | [0,[0,0,4]] | PASS |
