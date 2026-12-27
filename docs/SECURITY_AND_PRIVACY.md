# Security and privacy

| Question | Answer |
|---|---|
| Accounts, tracking, advertising | none, as before |
| Where does the learner's work stay? | in the browser of the learner |
| What goes to Data AI Studio? | the number of the lesson and the chosen mode, after a preview. Observed in the browser: one request, for the public CSV |
| What comes back? | a file that the learner saves and opens himself |
| Can a foreign file do harm? | Results and projects are checked for their kind, version, size and number of the lesson, and are shown as text, never as HTML. Tested with wrong files and with HTML in the notes |
| Can a changed dataset slip in? | No. The Studio compares the SHA-256 and refuses it |
| Can an address do harm? | Only numbers from 1 to 29 and three words are accepted. Tested with others |
| Keys and secrets | none in the code. None were changed |
| Automation | The permissions of all workflows are unchanged. One test step was added to `academy-checks.yml`, which can only read |
| AI | Datawise Lab uses none. In the full Studio its existing settings apply |

New keys in the browser storage: `sl:path`, `sl:mis`, `sl:film`, `sl:rate`, `sl:size` in Datawise, `datawise-lab-v1` in the Studio. "Backup and reset" in My Learning includes the first five.

Known point: both sites live under one web address, so technically their scripts could read each other's storage. Neither does. Separate addresses would remove even this.
