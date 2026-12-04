# Local daily updates

The complete daily workflow runs in ChatGPT on James's laptop. Discovery, PDF downloads, physical extraction, issue matching, summaries, source review, verification and GitHub pushes all happen locally. GitHub Actions checks the accepted commit and republishes the website. There is no hybrid PDF transfer or second processing pipeline.

## Binding and schedule

- Configuration: `monitor/execution.json`, currently `location: local`.
- Checkout: `~/Documents/Claude/Projects/lanecovetracker/github-repo` on macOS. The outer project folder is not the Git checkout.
- Native desktop schedule: **Lane Cove tracker daily update — local**, ID `lane-cove-tracker-daily-update-local`.
- **Active daily at 07:17**, using the native app’s plain local wall-clock recurrence. The Mac is configured to **Australia/Sydney**. Readback confirms the next nominal run is **23 October 2026, 07:17 AEDT**, queued at 07:17:57 with native scheduler jitter. The actual one-off dispatch test passed at 20:17:28 AEDT on 22 October.
- Use the app’s plain daily recurrence, not an explicit timezone DTSTART: the latter persisted but calculated eleven hours late in testing. Check computed next nominal time after edits. The first daily production run and future daylight-saving/device-timezone changes have not yet been observed; keep the Mac timezone set to Sydney.
- The heartbeat continues local thread `01a15ec0-f120-7f12-bfc7-0a39f5f3e45a`; its prompt explicitly changes to the checkout above and reads the shared workflow from fresh main.
- The previous cloud automation `6ad9bfafcb008191bb370849b46a3f47` must remain **paused**. Do not enable both publishers.

Manage the local schedule in **Scheduled in the desktop app**. Its heartbeat belongs to this local chat; the separate web/cloud Scheduled view may not list it. The automation is configured using the app's supported API, not a hand-written launch agent, crontab or daemon.

The computer must be on, the desktop app running, the project available, and network/GitHub access working. Sleep, offline operation and missed-run catch-up have not been verified; do not assume a missed run will be replayed. No wake, security or permission settings were changed. A real timer-triggered diagnostic has passed in this chat. Review the first daily production result as well; successful dispatch while the laptop is available does not prove wake or missed-run behavior.

## Shared workflow and preflight

`docs/DAILY-TASK.md` is the one complete processing prompt for both local and future cloud operation. Install its existing shared dependencies with:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-cloud.txt
```

The dependency filename is retained for compatibility; local operation uses the same pinned extractor. Git, curl, Node and GitHub CLI must already be available. Use the existing GitHub identity; no Council or AI API key is needed.

Before each run:

```sh
.venv/bin/python scripts/update_preflight.py --location local
git fetch origin main
git merge --ff-only origin/main
.venv/bin/python scripts/update_preflight.py --location local
```

Reread AGENTS.md, execution configuration and the daily workflow after refreshing main. The read-only preflight verifies selected execution location, actual macOS checkout path, origin, main branch, clean working tree, pinned PDF dependencies and existing GitHub push permission. It stops on unfinished work, a stale cloud location, another checkout or missing access. This prevents accidental use of the wrong runtime; it is not a security attestation against an actor deliberately bypassing the checks. A normal verified push proves the publishing credential separately.

Follow the daily workflow after preflight. Scanner/extractor output remains proposals. No-change days need no commit. Network failures must remain visible errors; uncertain extraction, identifiers, grouping or source revisions require one deduplicated review proposal. Never advance the baseline until the source is incorporated and validated.

## Activation evidence — 22 October 2026

`monitor/trials/local-activation-2026-10-22.json` and `local-scan-2026-10-22.json` record the local tests:

- Live scan: 36 agendas, 20 PDFs, zero errors, zero changes.
- The real October PDF downloaded locally matches the accepted SHA-256. Physical extraction returns 64 rows across 65 pages, zero warnings and zero physical field differences. Only Council's temporary resolved download URL changed; its permanent record and bytes match.
- The isolated historical October acceptance rehearsal in PR #1 exercised 25 new minute items, retained 837 earlier rows and all prior routes, checked item-specific summaries and issue links, and rejected a stale inventory. The same processing code is used locally.
- 33 unit tests and all catalogue, route, source-link, browsing and JavaScript checks pass. No simulated edition or changed tracker data was published.
- The native scheduler dispatched this local chat at **20:17:28 AEDT**. Its saved `last_run_at` agrees with the actual heartbeat message. Preflight verified Darwin, exact checkout, clean main and existing adrasyn push access. The dispatched scan again checked 36 agendas/20 PDFs with zero errors or changes, and production matched the verified website. The same schedule entry was restored to its production prompt and enabled; no duplicate job was created.

The cloud PDF failure was a proxy upstream connection timeout; local access succeeds. The existing manual GitHub diagnostic scan was cancelled and is not a production schedule. Keep the cloud worker's rehearsal branch/PR as historical evidence.

## Future all-cloud switch

Keep this workflow, dependencies, source checks and publication rules. Resolve document-host transport in the saved cloud environment and its scheduler-launched child. Verify repository/write access and real-PDF processing there. Pause the local schedule, review `location: cloud` in execution configuration, refresh and run the preflight with `--location cloud`, verify the saved cloud schedule's binding and an actual test result, then enable only that schedule. The local checkout binding remains available for a future switch back. Do not duplicate processing logic or introduce a hybrid transfer system.

See [cloud settings](CLOUD-SETUP.md) for the retained environment/network configuration and [the official local scheduling documentation](https://learn.chatgpt.com/docs/automations) for app availability requirements.

## First new production edition — 13 November 2026

The local daily run discovered the 19 November tracker: 37 agendas checked, 21 PDFs downloaded, 20 unchanged and one new edition, with no scan errors. Physical extraction returned 55 rows across 57 pages and zero warnings. The review added 12 new adopted October decisions and Council’s corrected smart-glasses identifier, preserving all previous source rows, routes and quotations. Two new same-issue links are documented against the October agenda and adopted minutes. The accepted catalogue contains 175 issues and 956 scoped rows across 38 editions.

All 57 unit tests and the catalogue, source-link, route-motion, browsing and JavaScript checks pass locally. Desktop and mobile viewport checks confirm the new content, newest-first mobile history and existing smart-glasses route. Exact source bytes, discovery report and acceptance evidence are archived in `monitor/accepted/`; the summary review is in `catalogue/november-2026-summary-review.json`. This uses the shared daily workflow and ordinary main/Pages path. No scheduler configuration was changed; the previous cloud task must remain paused.

## December edition and source identifiers — 4 December 2026

The 10 December tracker was discovered locally on 4 December: 39 agendas, 22 PDFs, 21 unchanged and one new, with no scan errors. Its exact PDF has 60 pages and 56 extracted rows. Extraction correctly stopped with duplicate-key warnings: Council printed `26` for four November decisions, `25` for two others and `2` for the disability proposal. Adopted 19 November minutes verify these as 261, 262, 265, 266, 256, 257 and 271 respectively. All 21 new decision wordings match the adopted minutes after PDF layout is normalised.

The accepted structured rows preserve the printed minute fields and all other source text, with seven reviewed identity keys and explicit `printedMinuteItem` metadata. `catalogue/identifier-verifications.json` binds each correction to its edition, PDF hash, meeting, title and complete reviewed-row hash. No global alias for 25 or 26 was introduced. The original unmodified extraction and warnings remain in the review archive; the raw PDF, supporting minutes/agenda and acceptance findings are in `monitor/accepted/`. A changed context or reintroduced duplicate stops the build.

The release adds 21 decisions, 51 reviewed officer-note bindings and 11 issue pages. It retains every earlier route, all 956 previous scoped source rows and all earlier quotations. The verified catalogue now contains 186 issues and 1,012 scoped rows across 39 editions, with coverage through 10 December 2026. Source discovery time remains separate from the future-dated meeting edition. The earlier draft PR #2 is resolved by this release; no second review proposal or publisher was created. The shared daily workflow and scheduler configuration are unchanged.
