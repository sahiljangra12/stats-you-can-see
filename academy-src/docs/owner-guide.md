# Guide for the owner

## What runs by itself
| Workflow | When | What it does |
|---|---|---|
| Academy daily | 2:07 at night, New York time, also in summer | Checks the site, looks for new papers, confirms books, writes a report, prepares a branch `academy-auto` |
| Academy audit | Sundays 3:23, and the first of each month 3:41 | Visits outside addresses, checks papers for retractions, checks packages, monthly the whole browser test |
| Academy checks | Every proposed change | All tests. Red means: do not merge |

Scheduled workflows start only after these files are on the branch `main`. GitHub can start them some minutes late, and switches schedules off in a public repository after 60 days without any commit.

**Pause everything the robot does:** set `"paused": true` in `academy-src/automation/limits.json`.
**Pause one workflow:** GitHub > Actions > choose it > three dots > Disable workflow.
**Start one now:** GitHub > Actions > choose it > Run workflow.
**Let the robot open its own requests (optional):** Settings > Actions > General > “Allow GitHub Actions to create and approve pull requests”. Without this it only prepares the branch.

## What needs your yes
Merging anything into `main` (this publishes it), new lessons and films, a change to an original episode, any cost, any new outside service, opening a community.

## Cost
0. GitHub Actions is free for public repositories, the site has no server, and no paid AI service is called. Limits for the robot are in `limits.json`, and no job can write to that file without your merge.

## Going back
- Before merging: close the pull request. Nothing has changed.
- After merging: on GitHub open the merged pull request and press **Revert**, then merge that. Or: `git revert -m 1 <merge commit>`.
- The state before the Academy is commit `e5d64f6cdd40c0a7bfc980c737e2d05133945585`.
