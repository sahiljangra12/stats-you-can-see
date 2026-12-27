# Going back

The state before this work is commit `e346d0c` on `main` (local tag `baseline-2026-12-26`).

**Before the merge** nothing has to be undone. The public site does not change until the pull request is merged. Close it if it is not wanted.

**After the merge**

1. On GitHub, open the merged pull request and press **Revert**. This makes a new pull request that takes everything back. Merge it.
2. Or on a computer: `git revert -m 1 <merge commit>` and push. No force-push is needed.
3. GitHub Pages shows the old version after one or two minutes. The service worker fetches pages from the network first, so visitors get it at their next visit.

Datawise and Data AI Studio can be taken back independently. Without the Studio part, the button "Open in Data AI Studio" opens the normal Studio, and the download of the project still works. Without the Datawise part, the Studio page `#/datawise` still opens. Its links to the clarifications would then open the lesson itself.

**Learners lose nothing.** The new features only add keys to the browser storage: `sl:path`, `sl:mis`, `sl:film`, `sl:rate`, `sl:size`. Old progress is not touched, and the old version ignores the new keys.

**Only one part?** The new pages stand alone: `mistakes/`, `about/corrections/`, `my-learning/paths/`, `research/datasets/`, `research/reproduce/`, `integration/`. To remove the lesson tools, take `"work.js"` out of `redesign/lessons.py` and build.
