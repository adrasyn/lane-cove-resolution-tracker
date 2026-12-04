# December 2026 tracker: identifier review required

**Resolved on 4 December 2026.** Adopted November minutes verify all seven incomplete identifiers. The accepted edition, source-specific corrections and full validation are recorded in `monitor/accepted/10122026-e141b6e87250945a8bb736d2f25ceb72e6c25ad2e79826e203579b1b94c7f4b6-acceptance.json` and `catalogue/identifier-verifications.json`. The original blocked findings and unmodified extraction below remain as history.

Council published the 10 December edition, first seen 2026-12-03T20:17:28.848640+00:00. The scanner checked 39 agendas and 22 PDFs: 21 accepted hashes unchanged, one new PDF, zero scan/transport errors. Extraction staged 56 rows across 60 pages and exited 2 with duplicate-key warnings for 26/2026 and 25/2026.

Source: https://ecouncil.lanecove.nsw.gov.au/trim/GenDocLink.asp?RecId=93774/26

SHA-256: `e141b6e87250945a8bb736d2f25ceb72e6c25ad2e79826e203579b1b94c7f4b6`

## Confirmed physical source problem

Rendered PDF pages 8, 9 and 10 confirm these printed identifiers:

| Printed minute | Meeting | Report title | PDF pages |
|---|---|---|---|
| 26 | 2026-11-19 | Public Exhibition - Draft Use of Artificial Intelligence (AI) Policy | 8 |
| 26 | 2026-11-19 | 2026 Annual Community Satisfaction Survey Results | 8 |
| 26 | 2026-11-19 | Schedule of Ordinary Council Meetings and Public Forums for 2027 | 8 |
| 26 | 2026-11-19 | Draft Audit and Risk Committee (ARIC) Minutes - 29 September 2026 | 9 |
| 25 | 2026-11-19 | Mayoral Minute - Kindy Cove 50th Anniversary Milestone | 9 |
| 25 | 2026-11-19 | Mayoral Minute - Infrastructure Contributions | 9, 10 |
| 2 | 2026-11-19 | Public Exhibition - Draft Disability Inclusion Access Plan and Draft Disability Access Policy | 10, 11 |

Four distinct November decisions print 26 and two print 25. The accepted catalogue already uses 25/2026 for the February EV charging policy and 26/2026 for the February Draft Sydney Plan. Importing these rows by printed number/year would attach unrelated updates to those issues or overwrite evidence. The November disability proposal prints only 2; its intended number is also unverified.

The PDF bytes and unmodified extraction are preserved here. No identifier has been corrected by inference. Only pages 8–10 were visually reviewed; full source review and editorial processing remain pending. A separate Python urllib request for the December agenda returned 403; curl fetched it successfully. The scanner itself downloaded all PDFs without errors.

## Original review requirements (now completed)

1. Confirm the seven affected identities against adopted November minutes or a corrected Council PDF. Row order is insufficient evidence.
2. Preserve printed identifiers separately from verified identities. Any mapping must be specific to this edition/row; a global alias would corrupt the unrelated February decisions.
3. Complete physical review of all 60 pages, changes, source-bound summaries, evidence-based issue matching and independent inventory.
4. Run verification and visual checks; advance baseline only for incorporated, validated data.

At initial detection, the accepted 19 November release remained unchanged. The follow-up review completed these requirements and incorporated the edition without altering any earlier physical row or quotation. This same proposal is resolved by the December release.
