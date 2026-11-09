# Builder prompts (single source of user-facing text)

Every message the builder shows the user, other than the SQL and check results, is defined here. SKILL.md refers to these by ID (P1, P2, ...). Print the text inside the code block exactly as written: same words, same punctuation, same order. Fill only the `{placeholders}`. Never rephrase, reorder, merge, or add to a prompt.

Rules that apply to every prompt:
- Ask in plain text. Do not use AskUserQuestion for these prompts, so the format is the same every run.
- Print a prompt only at the step that names it.
- A reply is accepted only if it matches the allowed values in `question-inputs.md`. Otherwise print the same prompt again with one line added: `Not accepted: <item number>. <reason>.`

## P1 Organization confirmed

```
Using organization: {org_name}.
```

## P2 Organization choice (more than one organization)

```
You belong to more than one organization. Which one should this question use?
{n}. {org_name}
Reply with the number.
```

## P3 Saved answers found

```
Saved answers for this clean room are shown as defaults. Reply with changes only, or "keep" to accept all.
```

## P4 Batched inputs (step 2, one message)

Print the block below. Item numbers come from `question-inputs.md`, so numbers 6 and 7 are never printed here.

Conditions, applied before printing: item 4 and item 5 are printed only if `digital_pixel` is selected. Item 8 is printed only if `other` is selected. Items 1, 2, 3, 9, 10 and 11 are always printed. Omit the lines of any item that is not printed.

```
Answer in one reply. Reply "keep" to accept every default.

1. Clean room ID: which clean room should the question be created in? Paste its UUID.
2. Client name: used in the question title.
3. Exposure sources: which apply? Options: digital_pixel, amazon, meta, dtv, uber, tiktok, other.
   Default: digital_pixel, amazon, meta, dtv.
4. Digital mapping: adserver or premapped_file?
   Default: adserver.
5. Are you currently using ad server data (an ad server data connection) for your digital pixel exposures? (yes / no)
   Default: yes.
8. You selected other in item 3. What is the name of that exposure source, and which dataset holds its exposures?
9. Which optional standard cuts do you want? (campaign, subbrand, creative. Channel, property and publisher are always included.)
   Default: none (channel, property and publisher are always included).
10. Do you have custom cuts? For each one, give its name and the VMA custom slot it maps to (custom_cut_1 to custom_cut_7, up to 7).
   Default: none.
11. Should any cut map at creative level instead of property level? (none, or list the cuts. Creative defaults to creative level; channel, property and publisher are always property level.)
   Default: none.
```

Follow-up: if a required item is missing from the reply, print P4 again with only the missing items, same wording, same numbers.

## P5 Dataset for each macro (field 7)

Print one block per macro in the final submit SQL, in SQL order. Datasets whose name starts with "PROD Value Mapping" are listed first and marked [VMA mapping], for the `@vma` macro only.

```
Dataset for @{macro}. Options:
{n}. {dataset_name} ({configurationStatus})
Reply with the number.
```

## P6 VMA mapping dataset (several matches)

```
Several VMA mapping datasets match. Which one is @vma?
{n}. {dataset_name} ({configurationStatus})
Reply with the number. No default is set.
```

## P7 Review gate question (step 5)

Print after the inputs table, the setup summary table, any warnings, and the submit SQL, in that order. Nothing else follows it.

```
Create this question in this clean room? (yes / change something / stop)
```

## P8 Change something (after the review gate)

```
Which item should change? Give its number from the list (1-11).
```

## P9 Question-creation tool missing (step 6)

```
The question-creation tool isn't available on this server. The SQL is saved at .cleanroom-ops-cache/{clean_room_id}/question.sql for manual loading.
```

## P10 Organization UUID (last resort, step 1)

```
I couldn't look up your organization's UUID automatically. Please paste it once (your LiveRamp admin can provide it) and I'll remember it.
```

## P11 Column mapping not set (step 5)

```
Stopped: {macro} has no column mapping yet. Map it, then continue.
```
