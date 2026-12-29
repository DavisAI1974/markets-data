# Where the keys are kept (names only, never a value)

Greg, 2026-11-24: "Write those into something so i don't have to keep finding them for you every chat".
His own rule, item 32 of the platform checklist: keys and tokens never in any file, print or commit. markets-data and
paper-trading-platform are public. So this file holds the NAMES and the PLACES. A session reads this file and checks
the place by name. It does not ask Greg for a key.

| Key | Name it is read by | Where it is kept | Who reads it |
| --- | --- | --- | --- |
| Pushover application token (application "Paper trade alert") | `PUSHOVER_APP_TOKEN` | GitHub: paper-trading-platform, Settings, Secrets and variables, Actions | every paper workflow and the run-end notice |
| Pushover user key | `PUSHOVER_USER_KEY` | the same place | the same |
| The same two, for a session | the same two names | the "Markets" cloud environment, as environment variables (Pushover takes them in the request body, so a network secret cannot carry them) | the agent budget hook; a test notice from a session |
| markets-data deploy key | `MARKETS_DATA_DEPLOY_KEY` | GitHub Actions secrets, paper-trading-platform | the workflows that push records |
| markets-data token | `MARKETS_DATA_TOKEN` | the same place | the stored-tape run |
| Capture key | `PAPER_CAPTURE_KEY` | the same place | recorder and checkpoint |
| Phone page writer token | `PAPER_RELAY_TOKEN` | the same place, and on Render | the runner's posts to the phone page |
| Phone page address | `PAPER_RELAY_URL` | GitHub Actions VARIABLE (not a secret) | the runner |
| Phone page password | `PAPER_VIEW_PASSWORD` | Render only | Greg's sign-in to the page |
| Databento | `DATABENTO_API_KEY` | GitHub Actions secrets; in a cloud session the proxy signs requests to hist.databento.com by itself | live recorder; sessions |
| tastytrade SANDBOX test keys | `TASTY_SANDBOX_*` | `tasty-sandbox.env` beside this file, on Greg's word ("they are only test keys") | sandbox only |

How a session checks, without printing a value: `test -n "$PUSHOVER_APP_TOKEN" && echo set`.

State on 2026-11-24, end of the twenty-second session: the two Pushover names were NOT set in the Markets environment
(checked by name). Greg showed both values in screenshots in that chat; Claude wrote them nowhere. A session cannot
enter them: the environment's own rule is that the person types a secret into its settings. Whether the GitHub
Actions secret `PUSHOVER_APP_TOKEN` holds the token of the application "Paper trade alert" cannot be read from a
session; the first run's start notice shows it.

## What a run of the stored tape reads (added 2026-11-24, twenty-third session)

Read from `purchased_mbo_paper.yml` and `.github/actions/markets-data/action.yml` on the platform branch. The
workflow reads every one of these from GitHub by itself. No session holds one, needs one, or asks Greg for one.

| Name | Needed for the stored-tape run (tape `purchased-archive`) | State, as far as it can be seen without the value |
| --- | --- | --- |
| `MARKETS_DATA_DEPLOY_KEY` | yes: it pushes the run's records | set: the verification runs used it and passed |
| `PUSHOVER_APP_TOKEN`, `PUSHOVER_USER_KEY` | yes: the runner refuses to start without them | recorded as set by Codex on 2026-11-23 |
| `PAPER_RELAY_URL` (a variable), `PAPER_RELAY_TOKEN` | yes: the runner refuses to start without the phone page | NOT listed when Codex looked on 2026-11-23; not seen since |
| `MARKETS_DATA_TOKEN` | NO: with the deploy key the push goes over SSH and the token is never read | does not matter |
| `PAPER_CAPTURE_KEY` | NO: only the `purchased-capture` and `live-capture` tapes read it | does not matter |
| `DATABENTO_API_KEY` | NO: only a live recording reads it | does not matter |
| any tastytrade or broker key | NO: the platform is our own; it sends no order anywhere | does not matter |

A session cannot list the secret names of the repository. A name that is missing shows itself in the run's first
minute: the runner refuses to start and says which name.

## The phone page on Render (added 2026-11-24, twenty-third session)

| Thing | Where it is |
| --- | --- |
| The service | Render, workspace "My Workspace", web service `ng-paper-viewer` (`srv-dc2kqjec6qcc73fbc48g`), https://ng-paper-viewer.onrender.com |
| `PAPER_VIEW_PASSWORD` (sign-in name `greg`) | that service's Environment page on Render. A random value made by Claude on 2026-11-24; his to change there |
| `PAPER_RELAY_TOKEN` | the same page. The same value must be entered as the GitHub Actions secret `PAPER_RELAY_TOKEN` of paper-trading-platform |
| `PAPER_RELAY_URL` | GitHub Actions VARIABLE of paper-trading-platform: `https://ng-paper-viewer.onrender.com` |

A session reaches Render through the Render connector on Greg's Claude account (render.com itself is blocked from
the session's network). State at the time of writing: the service is live; the two GitHub entries are not in yet.

## The model API key for a decider (added 2026-12-29 UTC, fifty-first session)

| Key | Name it is read by | Where it is kept | Who reads it |
| --- | --- | --- | --- |
| Anthropic API key | `ANTHROPIC_API_KEY` | NOWHERE YET (checked by name in the session: not set; no GitHub secret of that name is recorded) | the timed sample of the decider's question (`tools/decider/agent_sample.py`, planned); later a live decider |

What the session found on 2026-12-29: the session's secure form for a credential REFUSES Anthropic's own hosts (called once for `api.anthropic.com`; he was not asked), so the key cannot be a network secret of the environment. The host itself is reachable from the "Markets" environment (one request with no key: HTTP 401 from the site, "x-api-key header is required"). The environment's own documentation: a Claude API key can go only in an ENVIRONMENT VARIABLE of the environment, typed by him in its settings, readable by every command of its sessions, picked up by a NEW session; and in a session with limited network access the Claude API can refuse the key, so a program that needs it is better run outside cloud sessions. THE THREE PLACES IT CAN GO, his to choose: (1) the "Markets" environment, as the variable `ANTHROPIC_API_KEY` (as the two Pushover names are kept), used from the next session; (2) a GitHub Actions secret of that name on paper-trading-platform, beside his other keys, with the sample run by a workflow he starts; (3) his own computer, where he runs the sample's one command himself. A session never asks him to paste it into the chat and never writes its value.

CHOSEN BY HIM, 2026-12-29 UTC, fifty-second session ("Go with your recommendations on all three"; the decisions file): PLACE (1), the variable `ANTHROPIC_API_KEY` of the "Markets" cloud environment, typed by him in the environment's settings (the cloud environment menu of the session, the "Markets" environment, Edit, its environment variables; NOT its network secrets, which cannot hold a key for Anthropic's hosts). NOT THERE YET when this was written (looked at by name at the start of the fifty-second session: not set). A session started after he saves it picks it up; the session that is running does not. The key is made by him in the Claude Console (a separate account from claude.ai, with its own billing and credits); a key made for this alone can be switched off there without touching anything else. THE FIRST REQUEST OF THE TIMED SAMPLE SHOWS WHETHER THE API TAKES THE KEY FROM THIS ENVIRONMENT (limited network access); if it is refused: place (2), a GitHub Actions secret and a workflow he starts. A session looks for the key by its name only (`python3 -c "import os; print('ANTHROPIC_API_KEY' in os.environ)"`) and never prints, writes or asks for its value.
