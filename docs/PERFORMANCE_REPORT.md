# Performance

Measured on a local server in Chromium, phone size, processor slowed down four times, one run for each page. The numbers show the difference between two versions, not the speed on a real network. Small differences in time are chance.

| Page | Requests before / after | KB before / after | Largest content (ms) before / after | Layout shift before / after |
|---|---|---|---|---|
| index.html | 20 / 20 | 527 / 547 | 384 / 420 | 0.036 / 0.048 |
| curriculum/ | 11 / 11 | 345 / 354 | 372 / 412 | 0 / 0.003 |
| episodes/16/index.html | 35 / 38 | 1327 / 1367 | 836 / 496 | 0.022 / 0.026 |
| notes/16/ | 17 / 17 | 447 / 457 | 540 / 304 | 0.049 / 0 |
| playground/regression/ | 13 / 13 | 276 / 286 | 332 / 276 | 0 / 0 |
| research/ | 11 / 11 | 278 / 288 | 364 / 252 | 0 / 0 |
| mistakes/ | new / 13 | new / 361 | new / 204 | new / 0 |
| about/corrections/ | new / 15 | new / 598 | new / 336 | new / 0 |
| research/datasets/ | new / 10 | new / 409 | new / 220 | new / 0 |
| my-learning/paths/ | new / 13 | new / 321 | new / 176 | new / 0 |

- Existing pages grew by 10 to 40 KB. Lesson pages load two more scripts.
- Films are loaded only after a press, as before.
- The shared file for the Studio (113 KB) is only loaded when a project is downloaded.
- Not measured: real phones, slow networks, Lighthouse scores.
