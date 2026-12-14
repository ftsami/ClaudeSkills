# Search Visibility · SEO, AEO & GEO

A Claude Code skill by [Sami Ullah](https://github.com/ftsami) for teams that want to connect search visibility with qualified inquiries.

[Download the ZIP](https://github.com/ftsami/ClaudeSkills/raw/refs/heads/main/skills/search-visibility/search-visibility.zip) · [Read SKILL.md](SKILL.md) · [Field guide and sources](FIELD-GUIDE.md) · [Offline checker](audit.py)

## Install

Extract the ZIP. Review the files, then copy the search-visibility folder into your project under `.claude/skills/`. Confirm the path ends in `.claude/skills/search-visibility/SKILL.md`. Open Claude Code in the project and try the prompts below. The skill works independently of the development team plugin. [Claude Code skill documentation](https://code.claude.com/docs/en/skills)

## Try it

- `/search-visibility Audit our service page for US buyers booking an estimate. Use the site files in this project. Rank three fixes with evidence and retests. Mark unavailable checks as unknown.`
- `/search-visibility Compare sitemap.xml with crawl.csv. Which URLs need investigation before our migration?`
- `/search-visibility Compare these five AI answers with the policy pages they cite. Flag unsupported claims and suggest precise edits.`

Supply public URLs if the session has web access or provide sanitized local exports. No analytics accounts are connected automatically. The skill cannot guarantee rankings, citations or sales.

## Run the optional offline checker

From this folder use Python 3.10+ with no extra packages.

```sh
python3 audit.py sample.xml sample.csv
python3 -m unittest test_audit
```

The example contains 4 sitemap entries. Expect one redirect, one noindex page, one missing crawl observation and one additional page to consider. The clean page should have no findings.

Use uncompressed UTF-8 XML. For a sitemap index, inspect the listed child files separately. CSV requires url and status. Optional columns are canonical (absolute), robots (combined directives for the chosen crawler) and inlinks (count). Use the original URL and first response status per row. Exact URL matching preserves URL variants. The script emits JSON to stdout. No network calls, no automatic fixes. A clean report covers only the supplied fields. Verify redirects, rendering, crawler permissions and actual indexing separately.

## Design notes

Original workflow informed by Google Search Central, Bing Webmaster Tools and OpenAI documentation linked in the field guide. Public skill patterns reviewed include [Corey Haines on technical audits](https://github.com/coreyhaines31/marketingskills/blob/main/skills/seo-audit/SKILL.md), [AI search](https://github.com/coreyhaines31/marketingskills/blob/main/skills/ai-seo/SKILL.md) and [Daniel Agrici's SEO skill](https://github.com/AgriciDaniel/claude-seo/blob/main/skills/seo/SKILL.md).
