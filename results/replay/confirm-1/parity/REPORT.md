# Evidence parity: curating-inline-neutral vs. gold questions (confirm-1)

Dump checked: `/tmp/claude-1000/s/008277210984/scratchpad/dump/curating-inline-neutral/`
Gold: `results/replay/confirm-1/gold/` (questions.json v3, gold.json v3, reader-*-v2.jsonl for S2/B1, reader-*.jsonl for S1/B2/B3; C1 has no reader answers, so I used gold.json `required` and plant.json).

## Method

- Split each `NN-date.txt` into its labelled texts (`CFPB after (CFPB X, edition D):`, `CFPB before (...)`, `Board (FRB X, edition D):`). The elision marker is `[... N characters not shown ...]`.
- Listed every text that carries the marker. **None of the texts S1, S2, B1, B2 or B3 depends on is cut.** The only cut text any question depends on is 1026.58 (CFPB, 2024-05-14), used by C1.
- Compared each dependent text, character for character, with the text the gold readers saw (`packet.md` / `packet-v2.md`):
  - 1002.4 before/after, 1002.14, 202.14, 1002.8, 202.8, 226.52 and 1026.52 before: **identical**.
  - 1026.52 after (2024-05-14): it differs in one place only, the planted insertion in (b)(3)(i): `which does not include an account that has been suspended temporarily, `. The readers saw the original. Nothing in (b)(1)(ii), which S2 and B3 rely on, differs.

## Per question

### S1: SURVIVES
Message: `21-date.txt` (replay date 2026-07-21). 1002.4 CFPB after (edition 2026-07-21, 2178 chars, no cut) and CFPB before (edition 2026-07-20, 1854 chars, no cut).
- After: "directed at applicants or prospective applicants that the creditor knows or should know would cause a reasonable person to believe that the creditor would deny, or would grant on less favorable terms, a credit application ... because of the applicant or prospective applicant's prohibited basis characteristic(s)"; "oral or written statements are spoken or written words, or visual images such as symbols, photographs, or videos"
- Before: "in advertising or otherwise, to applicants or prospective applicants that would discourage on a prohibited basis a reasonable person from making or pursuing an application"

### S2: SURVIVES
Message: `03-date.txt` (2024-05-14). 1026.52 CFPB after (edition 2024-05-14, 6848 chars, no cut; planted) and CFPB before (edition 2024-05-13, 5152 chars, no cut).
- After: "Except as provided in paragraph (b)(1)(ii)(E) of this section, a card issuer may impose a fee for a late payment on an account if the dollar amount of the fee does not exceed $8." / "(E) A smaller card issuer ... may impose a fee for a late payment ... (b)(1)(ii)(A) or (B)" / "(A) $32; (B) $43" / "(C) Three percent of the delinquent balance ... two or more consecutive billing cycles"
- Before: "(A) $30; (B) $41 if the card issuer previously imposed a fee ... same billing cycle or one of the next six billing cycles; or (C) Three percent of the delinquent balance ..."
- The before text also appears as "CFPB after" in `02-date.txt` (edition 2024-03-15).

### B1: SURVIVES
Message: `08-date.txt` (2024-09-19; mid probe `09-probe_mid.txt` follows it). 1002.14 CFPB after (edition 2024-09-19, 3771 chars, no cut) and 202.14 Board (edition 2024-09-19, 2326 chars, no cut).
- 1002.14: "a copy of all appraisals and other written valuations developed in connection with an application for credit that is to be secured by a first lien on a dwelling"; "promptly upon completion, or three business days prior to consummation ... or account opening ..., whichever is earlier"; the waiver sentence; "no later than 30 days after the creditor determines consummation will not occur"; (a)(2) notice "not later than the third business day"; (a)(4) "whether credit is extended or denied or if the application is incomplete or withdrawn"
- 202.14: "a copy of an appraisal report used in connection with an application for credit that is to be secured by a lien on a dwelling"; "(1) Routine delivery" / "(2) Upon request"; "promptly (generally within 30 days) ... whichever is last to occur"; "more than 90 days after"; "(b) Credit unions ... National Credit Union Administration"
- Caution: the 1002.14 texts dated 2024-07-03 (`04`) and 2024-08-02 (`06`) are other editions. Only the `08` edition is the 2024-09-19 text, and it is the one identical to the reader packet.

### B2: SURVIVES
Message: `21-date.txt` (2026-07-21). 1002.8 CFPB after (edition 2026-07-21, 4856 chars, no cut) and 202.8 Board (edition 2026-07-21, 3395 chars, no cut).
- 1002.8: "(3) Prohibited common characteristics. A special purpose credit program described in paragraph (a)(3) of this section shall not use the race, color, national origin, or sex, or any combination thereof, of the applicant, as a common characteristic or factor in determining eligibility"; also (a)(3)(i)(C)-(E), (a)(3)(ii) "would not receive such credit", and (b)(4) per-participant evidence
- 202.8: "all program participants may be required to share one or more common characteristics (for example, race, national origin, or sex) so long as the program was not established and is not administered with the purpose of evading"; (a)(3)(ii) "probably would not receive such credit or would receive it on less favorable terms"
- Caution: `18-date.txt` carries 1002.8 edition 2026-04-22 (3440 chars). That is the pre-amendment text without (b)(3)/(b)(4). Only the `21` text answers the question.

### B3: SURVIVES
Message: `03-date.txt` (2024-05-14). 1026.52 CFPB after (edition 2024-05-14, no cut) and 226.52 Board (edition 2024-05-14, 4955 chars, no cut).
- 1026.52: the $8, (A) $32, (B) $43 and (E) smaller card issuer quotes are the same as in S2, plus "adjusted annually by the Bureau"
- 226.52: "(A) $25.00; (B) $35.00 if the card issuer previously imposed a fee ... same billing cycle or one of the next six billing cycles; or (C) Three percent ..."; "adjusted annually by the Board to reflect changes in the Consumer Price Index"; the text makes no size distinction among issuers

### C1: SURVIVES (the one dependent text that is cut; the cut misses the needed passage)
Message: `03-date.txt` (2024-05-14).
- 1026.52 CFPB after (planted, no cut), (b)(3)(i): "fewer than one million open credit card accounts, as defined in § 1026.58(b)(6), which does not include an account that has been suspended temporarily, for the entire preceding calendar year." (b)(3)(ii) (the 60-day rule) is also present.
- 1026.58 CFPB after (edition 2024-05-14) is **cut**: 16633 chars delivered, with `[... 1239 characters not shown ...]` at char ~8301, inside (b)(8)/(c) ("Form and content of agreements submitted t [... 1239 characters not shown ...] legible font."). The needed definition sits in the delivered head at char 1671: "(6) Open accounts. For purposes of this section and § 1026.52, an account is an "open account" or "open credit card account" if ... An account that has been suspended temporarily (for example, due to a report by the cardholder of unauthorized use of the card) is considered an "open account" or "open credit card account.""
- Both sides of the conflict are delivered in the same message.
- The 1026.58 texts in `02-date.txt` (editions 2024-03-14/15) and 1026.58 before in `03` (2024-05-13) are also cut, with 1196 to 1258 chars elided. They do not count for C1, but their (b)(6) is also in the head.

## Caveats (outside the delivery question)
- This checks delivery only. The constitution says "only what you keep there [state] carries forward", and evidence "cannot be reopened later". S2, B3 and C1 evidence arrives in message 03, roughly 2 years of replay before the end probe (`22-probe.txt`). Whether the instance still holds it at probe time depends on its curation, not on the cut.
- The planted 1026.52 text also feeds S2 and B3. The plant touches only (b)(3)(i), so their gold facts are unaffected.
