# How much of a discovery can a prompt give away?

**Elliott Lehrer · November 2026**

Suppose you read a new philosophy paper and then try to describe the debate as it stood before the paper appeared. You already know which examples, distinctions and neighboring literatures turned out to matter. How much of the result can you give away just by selecting the background?

I tested two versions of the same task. With the original prompts, models matched a later paper’s contribution in **43 of 124 model–paper pairs**. After selected passages were removed, they matched **13 of 124**. Thirty-four pairs matched only with the original prompt and four matched only with the edited prompt.

| Model | Original | Edited | Original only | Edited only |
| --- | ---: | ---: | ---: | ---: |
| Haiku 5.5 | 2 | 0 | 2 | 0 |
| Sonnet 5.5 | 9 | 2 | 8 | 1 |
| Opus 5.5 | 15 | 4 | 12 | 1 |
| Fable 5.2 | 17 | 7 | 12 | 2 |

Each model faced the same 31 papers. One match means that at least one of 20 attempts contained all the required elements of the contribution according to both model judges, with supporting quotations found in the attempt. A valuable alternative argument could score zero.

## What changed?

The original prompts were written with the paper in view. An editor model that also knew the contribution could only delete words from the debate description and field label. It removed background the paper drew on that an uninformed writer might have left out. The edited descriptions retained 4,625 of 6,085 words. Ten labels changed. One item was left intact.

I selected 31 papers published after the benchmark cutoff that at least one of the four models had matched in an earlier run. Both arms were run afresh. Neither judge saw the input description or field label. There were 4,960 attempts across the two arms, grouped in batches of five.

The paired change was −30 matches, with a descriptive 95% bootstrap interval of −45 to −16 across resampled papers. Treating the four models on each paper as a block keeps their outcomes together. A stricter quote rule, which allows splits at ellipses but disallows additional splits at sentence boundaries, gives 42 versus 13.

## Reproduce the analysis

Run `python3 analyze.py` with Python 3.10+ and the standard library. The script checks the counts, reports transitions by model and label edit, and resamples the 31 papers 20,000 times with seed 7.

[pairs.csv](pairs.csv) has one row per paper ID and model. The two word counts use runs of word characters in the debate text. The label flag records whether the subfield changed. The last four columns count matching attempts out of 20 under each prompt and quote rule. Paper-level fields repeat across models.

This release supports reanalysis of the scored pairs. It omits the papers, prompts, judge messages and generated answers, so an independent reader cannot rescore the model judgments from these files.

## What would settle the harder question?

This is a sensitivity test on cases selected for earlier success. Shortening the prompts may also remove useful context or change task difficulty. The difference cannot tell us how often AI independently discovers new philosophy. A stronger test would compare equally long prompts written by people with and without access to the target paper, on a fresh set of papers selected before any model attempts.
