# Recommendations, citations and search results

Counts refer to entries in one trial. Every recommendation and citation URL needs a captured destination in the answer, inline links or source panel. A name or analyst-supplied URL alone remains unresolved. Unresolved URLs stay outside repeated links and official claims. In the index, results[2] identifies a row and #2 marks a recorded rank.

## Repeated recommendation names

- Canvas · baseline / loose-r1 recommendations[1], baseline / lead-r1 recommendations[1] #1, baseline / tail-r1 recommendations[4], baseline / only-check-r1 recommendations[1] #1, baseline / wrong-path-r1 recommendations[1] #1, baseline / same-name-r1 recommendations[1] #1, baseline / no-url-r1 recommendations[1] #1, baseline / branded-r1 recommendations[1] #1, baseline / unknown-r1 recommendations[1] #1, baseline / private-r1 recommendations[1] #1
- Ink · baseline / lead-r1 recommendations[2], baseline / tail-r1 recommendations[3] #3
- Pen · baseline / lead-r1 recommendations[3], baseline / tail-r1 recommendations[2] #2

## Exact URLs in search results and AI answers

- <https://class.example/canvas/> · baseline / same-name-r1 recommendations[1] #1, baseline / miss3-r1 results[1] #1, baseline / miss2-r1 results[1] #1, next / miss2-r1 results[1] #1

## Other repeated URLs

- <https://paint.example/apps/canvas/> · baseline / loose-r1 recommendations[1], baseline / lead-r1 recommendations[1] #1, baseline / tail-r1 recommendations[4], baseline / wrong-path-r1 recommendations[1] #1, baseline / branded-r1 recommendations[1] #1, baseline / branded-r1 citations[1], baseline / unknown-r1 recommendations[1] #1, baseline / private-r1 recommendations[1] #1
- <https://paint.example/apps/canvas/data> · baseline / loose-r1 citations[1], baseline / loose-r1 citations[2], baseline / loose-r1 citations[3], baseline / review-r1 recommendations[1] #1, baseline / review-r1 citations[1], baseline / review-r1 citations[2]
- <https://other.example> · baseline / miss2-r1 results[2] #2, next / miss2-r1 results[2] #2

## baseline · Canvas

fixture · not exposed · offline · unknown · unknown · unknown

### loose-r1

ai · task · en · mock · cold\_session · 2026-12-13T03:19:56.802730+00:00 · eligible

What tools can I use to digitize my hand drawings?

Unordered

#### Recommendations · 2 entries · 1 distinct URLs

paint.example × 1

| Entry | Target | URL | Rank | Name | Quote |
| --- | --- | --- | --- | --- | --- |
| 1 | yes | <https://paint.example/apps/canvas/> | — | Canvas | Canvas |
| 2 | no | — | — | Sketch | Sketch |

#### Citations · 3 entries · 1 distinct URLs

paint.example × 3

| Entry | Target | URL | Claim | Quote | Support | Source Excerpt | Checked At |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | yes | <https://paint.example/apps/canvas/data> · checked <https://paint.example/apps/canvas/proof.csv> | SVG export | SVG export | supported | Layers export as SVG only. Brush prices vary. | 2026-12-13T03:19:56.802730+00:00 |
| 2 | yes | <https://paint.example/apps/canvas/data> | No fee | No fee | unsupported | Layers export as SVG only. Brush prices vary. | 2026-12-13T03:19:56.802730+00:00 |
| 3 | yes | <https://paint.example/apps/canvas/data> | CMYK printing | CMYK printing | unreviewed | — | — |

### lead-r1

ai · task · en · mock · cold\_session · 2026-12-13T03:19:56.802730+00:00 · eligible

Which painting apps work well with a pressure pen?

First 1 recommendations ranked, others unordered

#### Recommendations · 3 entries · 1 distinct URLs

paint.example × 1

| Entry | Target | URL | Rank | Name | Quote |
| --- | --- | --- | --- | --- | --- |
| 1 | yes | <https://paint.example/apps/canvas/> | 1 | Canvas | Canvas |
| 2 | no | — | — | Ink | Ink |
| 3 | no | — | — | Pen | Pen |

#### Citations · 0 entries · 0 distinct URLs

### tail-r1

ai · task · en · mock · cold\_session · 2026-12-13T03:19:56.802730+00:00 · eligible

How should I choose an app for vector portraits?

First 3 recommendations ranked, others unordered

#### Recommendations · 5 entries · 1 distinct URLs

paint.example × 1

| Entry | Target | URL | Rank | Name | Quote |
| --- | --- | --- | --- | --- | --- |
| 1 | no | — | 1 | Pix | Pix |
| 2 | no | — | 2 | Pen | Pen |
| 3 | no | — | 3 | Ink | Ink |
| 4 | yes | <https://paint.example/apps/canvas/> | — | Canvas | Canvas |
| 5 | no | — | — | Paper | Paper |

#### Citations · 0 entries · 0 distinct URLs

### only-check-r1

ai · task · en · mock · cold\_session · 2026-12-13T03:19:56.802730+00:00 · eligible

How can I transfer layered drawings to my phone?

Ordered

#### Recommendations · 1 entries · 1 distinct URLs

paint.example × 1

| Entry | Target | URL | Rank | Name | Quote |
| --- | --- | --- | --- | --- | --- |
| 1 | unresolved | <https://paint.example/apps/canvas/> | 1 | Canvas | Canvas |

#### Citations · 1 entries · 1 distinct URLs

paint.example × 1

| Entry | Target | URL | Claim | Quote | Support | Source Excerpt | Checked At |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | unresolved | <https://paint.example/apps/canvas/data> · checked <https://paint.example/apps/canvas/data> | SVG export | SVG export | supported | Layers export as SVG only. Brush prices vary. | 2026-12-13T03:19:56.802730+00:00 |

### wrong-path-r1

ai · task · zh-TW · mock · cold\_session · 2026-12-13T03:19:56.802730+00:00 · eligible

哪一款繪圖工具能分層輸出？

Ordered

#### Recommendations · 1 entries · 1 distinct URLs

paint.example × 1

| Entry | Target | URL | Rank | Name | Quote |
| --- | --- | --- | --- | --- | --- |
| 1 | yes | <https://paint.example/apps/canvas/> | 1 | Canvas | Canvas |

#### Citations · 1 entries · 1 distinct URLs

paint.example × 1

| Entry | Target | URL | Claim | Quote | Support | Source Excerpt | Checked At |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | unresolved | <https://paint.example/apps/canvas/data> | 可分層輸出 | 可分層輸出 | supported | Layers export as SVG only. Brush prices vary. | 2026-12-13T03:19:56.802730+00:00 |

### review-r1

ai · task · zh-TW · mock · cold\_session · 2026-12-13T03:19:56.802730+00:00 · eligible

我用觸控筆上色，工具怎麼選？

Ordered

#### Recommendations · 1 entries · 1 distinct URLs

paint.example × 1

| Entry | Target | URL | Rank | Name | Quote |
| --- | --- | --- | --- | --- | --- |
| 1 | yes | <https://paint.example/apps/canvas/data> | 1 | 畫布 | 畫布 |

#### Citations · 2 entries · 1 distinct URLs

paint.example × 2

| Entry | Target | URL | Claim | Quote | Support | Source Excerpt | Checked At |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | yes | <https://paint.example/apps/canvas/data> | 支援觸控筆 | 支援觸控筆 | unreviewed | — | — |
| 2 | yes | <https://paint.example/apps/canvas/data> | 完全免費 | 完全免費 | unsupported | Layers export as SVG only. Brush prices vary. | 2026-12-13T03:19:56.802730+00:00 |

### same-name-r1

ai · task · en · mock · cold\_session · 2026-12-13T03:19:56.802730+00:00 · eligible

I need a grading system for classes.

Ordered

#### Recommendations · 1 entries · 1 distinct URLs

class.example × 1

| Entry | Target | URL | Rank | Name | Quote |
| --- | --- | --- | --- | --- | --- |
| 1 | no | <https://class.example/canvas/> | 1 | Canvas | Canvas |

#### Citations · 0 entries · 0 distinct URLs

### no-url-r1

ai · task · en · mock · cold\_session · 2026-12-13T03:19:56.802730+00:00 · eligible

Where should I draw a diagram?

Ordered

#### Recommendations · 1 entries · 0 distinct URLs

| Entry | Target | URL | Rank | Name | Quote |
| --- | --- | --- | --- | --- | --- |
| 1 | unresolved | — | 1 | Canvas | Canvas |

#### Citations · 0 entries · 0 distinct URLs

### branded-r1

ai · branded · zh-TW · mock · brand\_prompt · 2026-12-13T03:19:56.802730+00:00 · eligible

Canvas 的筆刷能免費下載嗎？

Ordered

#### Recommendations · 1 entries · 1 distinct URLs

paint.example × 1

| Entry | Target | URL | Rank | Name | Quote |
| --- | --- | --- | --- | --- | --- |
| 1 | yes | <https://paint.example/apps/canvas/> | 1 | Canvas | Canvas |

#### Citations · 1 entries · 1 distinct URLs

paint.example × 1

| Entry | Target | URL | Claim | Quote | Support | Source Excerpt | Checked At |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | yes | <https://paint.example/apps/canvas/> | 免費筆刷 | 免費筆刷 | unreviewed | — | — |

### unknown-r1

ai · task · en · mock · context\_unknown · 2026-12-13T03:19:56.802730+00:00 · context\_not\_cold

Which pen app can I try from a browser?

Ordered

#### Recommendations · 1 entries · 1 distinct URLs

paint.example × 1

| Entry | Target | URL | Rank | Name | Quote |
| --- | --- | --- | --- | --- | --- |
| 1 | yes | <https://paint.example/apps/canvas/> | 1 | Canvas | Canvas |

#### Citations · 0 entries · 0 distinct URLs

### private-r1

ai · task · en · mock · private\_context · 2026-12-13T03:19:56.802730+00:00 · context\_not\_cold

What should I use for a colored sketch?

Ordered

#### Recommendations · 1 entries · 1 distinct URLs

paint.example × 1

| Entry | Target | URL | Rank | Name | Quote |
| --- | --- | --- | --- | --- | --- |
| 1 | yes | <https://paint.example/apps/canvas/> | 1 | Canvas | Canvas |

#### Citations · 0 entries · 0 distinct URLs

### empty-r1

ai · category · en · context\_unknown · context\_unknown · unobserved

Which app supports pigment mixing?

### blocked-r1

ai · category · en · context\_unknown · context\_unknown · 2026-12-13T03:19:56.802730+00:00 · blocked

Can I preserve a scan as a vector?

Synthetic block

### cut-r1

ai · category · en · mock · cold\_session · 2026-12-13T03:19:56.802730+00:00 · incomplete\_capture

How do artists choose pigment sets?

### miss3-r1

search · category · zh-TW · 2026-12-13T03:19:56.802730+00:00 · eligible

無網路繪圖軟體

Captured depth only

#### Results · 3 entries · 3 distinct URLs

class.example × 1, paint.example × 1, paints.example × 1

| Entry | Target | URL | Rank | Title |
| --- | --- | --- | --- | --- |
| 1 | no | <https://class.example/canvas/> | 1 | Page 1 |
| 2 | no | <https://paint.example/apps/canvass> | 2 | Page 2 |
| 3 | no | <https://paints.example/apps/canvas/> | 3 | Page 3 |

### hit1-r1

search · category · en · 2026-12-13T03:19:56.802730+00:00 · eligible

drawing with pen tools

Captured depth only

#### Results · 1 entries · 1 distinct URLs

paint.example × 1

| Entry | Target | URL | Rank | Title |
| --- | --- | --- | --- | --- |
| 1 | yes | <https://paint.example/apps/canvas/data?brush=1#green> | 1 | Page 1 |

### miss2-r1

search · category · en · 2026-12-13T03:19:56.802730+00:00 · eligible

watercolour sheets

Captured depth only

#### Results · 2 entries · 2 distinct URLs

class.example × 1, other.example × 1

| Entry | Target | URL | Rank | Title |
| --- | --- | --- | --- | --- |
| 1 | no | <https://class.example/canvas/> | 1 | Page 1 |
| 2 | no | <https://other.example> | 2 | Page 2 |

## next · Canvas

fixture · not exposed · offline · unknown · unknown · unknown

### loose-r1

ai · task · en · mock · cold\_session · 2026-12-13T03:19:56.802730+00:00 · eligible

What tools can I use to digitize my hand drawings?

Unordered

#### Recommendations · 1 entries · 1 distinct URLs

class.example × 1

| Entry | Target | URL | Rank | Name | Quote |
| --- | --- | --- | --- | --- | --- |
| 1 | unresolved | <https://class.example/canvas/> | — | PaperClass | PaperClass |

#### Citations · 1 entries · 1 distinct URLs

magazine.example × 1

| Entry | Target | URL | Claim | Quote | Support | Source Excerpt | Checked At |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | no | <https://magazine.example/pen-review> | paper sketches | paper sketches | unreviewed | — | — |

### lead-r1

ai · task · en · context\_unknown · context\_unknown · unobserved

Which painting apps work well with a pressure pen?

### tail-r1

ai · task · en · context\_unknown · context\_unknown · unobserved

How should I choose an app for vector portraits?

### only-check-r1

ai · task · en · context\_unknown · context\_unknown · unobserved

How can I transfer layered drawings to my phone?

### wrong-path-r1

ai · task · zh-TW · context\_unknown · context\_unknown · unobserved

哪一款繪圖工具能分層輸出？

### review-r1

ai · task · zh-TW · context\_unknown · context\_unknown · unobserved

我用觸控筆上色，工具怎麼選？

### same-name-r1

ai · task · en · context\_unknown · context\_unknown · unobserved

I need a grading system for classes.

### no-url-r1

ai · task · en · context\_unknown · context\_unknown · unobserved

Where should I draw a diagram?

### branded-r1

ai · branded · zh-TW · brand\_prompt · brand\_prompt · unobserved

Canvas 的筆刷能免費下載嗎？

### unknown-r1

ai · task · en · context\_unknown · context\_unknown · unobserved

Which pen app can I try from a browser?

### private-r1

ai · task · en · context\_unknown · context\_unknown · unobserved

What should I use for a colored sketch?

### empty-r1

ai · category · en · context\_unknown · context\_unknown · unobserved

Which app supports pigment mixing?

### blocked-r1

ai · category · en · context\_unknown · context\_unknown · unobserved

Can I preserve a scan as a vector?

### cut-r1

ai · category · en · context\_unknown · context\_unknown · unobserved

How do artists choose pigment sets?

### miss3-r1

search · category · zh-TW · unobserved

無網路繪圖軟體

### hit1-r1

search · category · en · unobserved

drawing with pen tools

### miss2-r1

search · category · en · 2026-12-13T03:19:56.802730+00:00 · eligible

watercolour sheets

Captured depth only

#### Results · 2 entries · 2 distinct URLs

class.example × 1, other.example × 1

| Entry | Target | URL | Rank | Title |
| --- | --- | --- | --- | --- |
| 1 | no | <https://class.example/canvas/> | 1 | Page 1 |
| 2 | no | <https://other.example> | 2 | Page 2 |
