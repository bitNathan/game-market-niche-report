# Readme

Generate a report on indie game trends, market state, and niches; then report how a proposed game ties into this status.

Expansion to basic claude itch research skill - fetches xml pages directly and compares to an existing claude doc each day

## Architecture

- Use python scripts to grab rss / Atom feeds and API endpoints for stats
- run using github actions
- Each run generates or appends to JSONL files, then aggregates into basic stats, summary, and a hosted static html doc/dash 
- Create a `.db` release for querying historical data and archive some / all of the report above for the same
- Claude skills
    - Skim current report, compare with previous, compare JSONL diff, and query db for finding trends based on periodic changes
    - Ingest a game design / proposal doc and compare with historical date to report on the games potential market, niche, performance, and prior art

### Sources
- use game rss feeds here https://github.com/dante0747/gamebeeper.gg/blob/main/data%2Ffeeds.json
- Markan MCP graphQL called for Steam info
- Itch xml pages

## Prior art and sources

- [ ] read chimi-scraper (npm)
- [x] read https://jeffzzq.itch.io/work-life/devlog/788676/work-life-22-tags-on-itch
- [x] check / read https://dominosxpizza.itch.io/itchio-popular-pages-dataset as opposed to grabbing itch xml

https://github.com/piqoni/matcha
https://github.com/yinan-c/rss-gpt
https://hiimmuc.github.io/projects/ai-digest-daily/
https://awesome.ecosyste.ms/projects/github.com%2Feyeseast%2Ffeed-to-sqlite
https://githubnext.com/projects/flat-data/
https://www.pkgstats.com/pkg:@witchpot/steamboard-mcp
https://glama.ai/mcp/servers/GC108/steamforecast-mcp
https://tmhsdigital.github.io/Steam-Cursor-Plugin/