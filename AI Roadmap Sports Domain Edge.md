# AI Roadmap: Using the Football and Ice Hockey Domain

Dec 7, 2026 · companion to "AI Engineer Roadmap Nov 2026 to Nov 2027.md"

## The one idea

Build your AI portfolio on football and ice hockey data. You know the rules, the data and its edge cases (overtime, shootouts, VAR reversals, stat corrections), so you can tell when the AI is wrong. That makes your evals real instead of guessed. It also gives you a story that candidates with a generic "PDF chatbot" project don't have.

## Projects mapped to the roadmap

| Roadmap project | Phase | Sports version |
| --- | --- | --- |
| 4. Fine-tuned open model | 4 | Fine-tune an open model to write match summaries or tag match events (goal, penalty, power play, offside) from play-by-play text. Your labelled examples are the eval set. |
| 5. RAG with evals | 4 | "Match intelligence assistant": index rulebooks (IFAB Laws of the Game, IIHF and NHL rules), match reports and player stats. Answers "Why was that goal disallowed under Law 11?" or "Compare Team X's power-play conversion over the last 10 games." Golden set of 50+ questions you can check yourself. |
| 6. Production agent (capstone) | 5 | Pre-match preview agent. It calls fixtures, live score and player data APIs as tools (the kind of backend APIs you already build), reasons over the data, and writes a preview with cited stats. |
| 7. Data pipeline for AI | 7 | Ingest new match reports and stat corrections after each game so the Project 5 index stays fresh. |

## At work (most valuable)

Pitch one small AI feature at your current company, for example:

- auto-generated match summaries
- commentary or event tagging
- semantic search over match events

One line like "Shipped an LLM feature to production on a sports platform" beats any side project on a resume. It also strengthens the roadmap's Plan B (an internal move into AI work).

## Job search

- **Interview line:** "I was a backend engineer in sports tech. I knew the data, the edge cases and the users, and I used that to build and evaluate AI systems that are actually correct, not just ones that demo well."
- **Extra targets:** add sports-tech and sports-data companies alongside the main target list. Your domain is a direct advantage there.

## Data sources to check

- Public football event data (e.g. StatsBomb open data)
- NHL public stats endpoints
- Official rulebooks (IFAB, IIHF, NHL)

Check the licences before publishing anything built on them.
