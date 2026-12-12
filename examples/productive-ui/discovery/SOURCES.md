# Where developers find UI skills

Both [five-skill answers](recommendation-current.json) on December 12, 2026 put Impeccable first and UI UX Pro Max second. Neither selected Productive UI. A useful test for Productive UI is whether a developer can go from its repository to a working example of improving complex software.

## What the answers selected

Each prompt requested official sources in a separate Codex CLI session outside the project. Custom instructions were on and memory was unknown. The English answer cited six URLs, five on GitHub. The Traditional Chinese answer cited sixteen across six hosts. These follow-up checks leave the original citation judgments unreviewed.

| Skill | English rank | 繁中 rank | What readers can check |
| --- | ---: | ---: | --- |
| [Impeccable](https://impeccable.style/gallery/) | 1 | 1 | The same brief run with and without the skill. |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 2 | 2 | A spa brief, the resulting palette and typography, and the command to reproduce it. |
| [shadcn/ui Skill](https://ui.shadcn.com/docs/skills) | 5 | 4 | A dashboard prompt and how the skill uses `components.json`. |
| [UX/UI Agent Skills](https://github.com/plugin87/ux-ui-agent-skills) | — | 5 | Atlas date ranges and table sorting, linked from the repository. |

The other English picks were Vercel's Web Design Guidelines (3) and Anthropic's Frontend Design (4). The Chinese answer chose Better Interface (3) and explicitly excluded Light-UI-UX after failed demo retrievals.

## What changed with the question

The [six additional prompts](recommendation-intents.json) asked about coding agents, Codex, open source and building products without design training. Each ran in a new empty directory with live web search, memory off and custom instructions on. The transcripts showed no local commands or file inspection. These answers belong to a separate group from the two above.

| Question language | UI UX Pro Max | Impeccable | Productive UI | Productive UI top 3 | Productive UI top 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| English | 4/4 | 3/4 | 0/4 | 0/3 | 0/2 |
| Traditional Chinese | 2/2 | 2/2 | 0/2 | No ranked answers | No ranked answers |

The first English answer ranked seven skills and added Playwright CLI for browser testing. The open-source answer ordered three picks, then gave five more by use case. Both Chinese answers tied several tools. The six answers contained 32 recommendations and 39 links to 25 distinct URLs. We checked one factual claim per link. None cited Productive UI, so its citation precision has no denominator.

- The English novice question got a single pick, UI UX Pro Max, with a finance dashboard prompt. Two broader English questions paired [Interface Design](https://github.com/Dammyjay93/interface-design) with dashboards. Its README shows how a saved design decision carries into the next session.
- GitHub accounted for 28 links. One Chinese answer used skills.sh for [review](https://skills.sh/vercel-labs/agent-skills/web-design-guidelines), [visual design](https://skills.sh/anthropics/skills/frontend-design) and [Figma implementation](https://skills.sh/figma/mcp-server-guide/figma-design-to-code).
- The open-source answer linked a [gallery](https://spokospace.github.io/ai-design-skills-test/) and [write-up](https://spoko.space/blog/design-skills-for-ai-agents-tested/) of the same housing cooperative brief. Its third comparison, [Rams](https://www.rams.ai/guides/claude-design-skills), also appeared at position 15 in the supplemental web results. The agent ran its own queries, so the shared URL alone cannot establish how it found the article.

## Original question bank and independent briefs

The [twelve bank answers](recommendation-bank.json) used 90 citation links across 57 URLs. Checking one claim at each occurrence supported 89. One answer cited Carbon and USWDS together for mobile horizontal scrolling in a dense numeric table. [USWDS](https://designsystem.digital.gov/components/table/) explicitly describes that case. [Carbon](https://www.carbondesignsystem.com/building-blocks/core/components/data-table/guidelines) discusses available width and touch menus without making that specific recommendation.

Two references to an unrelated npm package supported claims about its dependencies. Neither cited the repository under study. The [independent prompts](recommendation-independent.json) led to [Impeccable](https://impeccable.style/designing/) for theater loans and [Mobile Design OS](https://github.com/Xinvtech/mobile-design-os#included-skills) for laundry tracking. These are individual selections. The [Arena directory](https://susuky.github.io/productive-ui/arena/) distinguishes documented focus from completed trials.

## What search surfaced

Neither the [seven original web queries](search-current.json) (195 positions) nor the [seven supplemental queries](search-intents.json) (256 positions) returned a target URL or an exact citation URL from those two answers. The agents chose their own queries. Positions below follow the web tool's order.

| Query | Result and source check |
| --- | --- |
| `productive ui` and `productive-ui` | Both led with the [pricing page for a project management platform](https://productive.io/pricing/). |
| `llm ui`, `design skill`, `best UI UX skills` | Broad terms split across a [React library for rendering model output](https://llm-ui.com/) (1), [a specific design skill](https://designskill.site/) (2) and [career advice](https://dribbble.com/resources/career/ui-ux-designer-skills) (7), respectively. |
| `ui agent skill` | [UI Archives](https://www.uiarchives.com/blog/best-agent-skills-for-ui-design) (2) read the skill files. It suggests Anthropic for new screens, Impeccable for critique and Vercel for review. |
| `AI frontend engineering skill` | [Open Skills](https://openskills.app/skills/frontend-ui-engineering) (3) and [appsgit](https://appsgit.com/skills/addyosmani-frontend-ui-engineering) (8) also appeared at 3 and 4 for `ui agent skill`. Both list [one skill by Addy Osmani](https://github.com/addyosmani/agent-skills/blob/main/skills/frontend-ui-engineering/SKILL.md). Appsgit credits the skill file for its description. |
| `UI UX agent skill` | SkillMD held 8 of 19 positions. The web tool could not open entries 1 and 3. The [Reddit post](https://www.reddit.com/r/BestGitHubRepos/comments/1x8vuae/uxui_agent_skills_turn_claude_into_a_senior/) at 19 also ranked 19 for `ui agent skill`. It quotes the UX/UI Agent Skills README. |
| `Claude Code design skill` | [Subframe](https://www.subframe.com/tips/best-claude-code-skills-for-ui-design) (4) preferred Impeccable for one landing page redesign. [Verify AI Skills](https://verifyaiskills.com/agents/claude-code/) (9) ranks across categories and lists reviewed commits. [Rams](https://www.rams.ai/guides/claude-design-skills) (15) scored UI UX Pro Max highest on two marketing briefs using its own code reviewer, with scripts and browsers disabled. |
| `Codex UI skill` | A [developer building inventory software](https://www.reddit.com/r/codex/comments/1xpjdg9/how_do_you_get_codex_to_create_actually_good_uiux/) (28) described generic dashboards despite supplying references and trying design skills. |

[GitHub search](github-current.json) shared two repository URLs with the answers. UI UX Pro Max ranked 1 for `UI design skill` and 2 for `design skill`. UX/UI Agent Skills ranked 2 for `ui agent skill`, 8 for `UI design skill` and 29 for `design skill`. Productive UI ranked 20 for `productive ui` and 14 for `productive-ui`.

## A task worth linking from the repository

The [web tool](access-current.json) read the raw README and skill file but could not open the homepage. Give readers of the repository one task to try alongside the owner and category. The [release queue brief](https://github.com/susuky/productive-ui/blob/main/arena/tasks/queue/TASK.md) lets a novice judge whether a change to a dense work queue survives a reload on a phone.

In a fresh Chromium session at 390 × 640, we [opened the queue](https://susuky.github.io/productive-ui/apps/release-queue/), filtered to Blocked and reassigned REL-107 from Alex to Mina. After reload, the queue still showed Mina and all three blocked releases. The [comparison](https://susuky.github.io/productive-ui/compare/) linked the first 11/11 score to its [December 4 trial](https://susuky.github.io/productive-ui/arena/?view=results&run=queue-v08-productive-ui-1).

## Reproduce the index

Run from the repository root. [Method](../../../skills/ai-discoverability/references/measurement.md#trace-competitors-and-sources)

```bash
case_dir=examples/productive-ui/discovery
python3 skills/ai-discoverability/scripts/evaluate.py sources \
  "$case_dir/search-current.json" "$case_dir/search-intents.json" \
  "$case_dir/github-current.json" "$case_dir/recommendation-current.json" \
  "$case_dir/recommendation-intents.json" "$case_dir/recommendation-bank.json" \
  "$case_dir/recommendation-independent.json" \
  --output .work/sources.json --markdown .work/sources.md
```
