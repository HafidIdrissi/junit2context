# Keep the report, share a smaller failure brief

Suppose a matrix run reports the same checkout assertion in two jobs and a
different cart failure in a third. You want to choose what to investigate
first, without scrolling through three CI pages or sharing their raw output.

| What you need | Where to look |
| --- | --- |
| Which jobs failed, how many tests passed or skipped, and how long did they take? Did a retry pass? | The CI test view or original runner report. Use these as the record of the run. |
| Which distinct failures should I inspect first, and where in the code did they surface? | A Markdown failure brief. Keep the link to the CI run separately so you can return to it. |
| How do I process failures in another local tool? | The [structured JSON output](JSON_SCHEMA.md), with the original reports retained when their extra fields matter. |

## Try a first pass locally

Start in the CI test view. Note which jobs failed and keep the link to
the run; the brief will not retain this job history. From the repository
root, run the installed CLI against the bundled examples. The command
repeats one report on purpose to stand in for two jobs that produced
identical failure records:

```console
junit2context examples/pytest.xml examples/pytest.xml examples/vitest.xml --max-detail-chars 80 --max-chars 550 --output failures.md
```

Choose a fresh output file or one you intend to replace. Open `failures.md`.
It counts three unique failures, not five records: exact duplicates collapse,
but a different class, message, or failure detail can keep two records
distinct. Here are selected lines from the generated Markdown:

```text
3 unique failure(s).
```

```text
Message: AssertionError: expected 120, got 100
```

```text
[... 29 detail characters omitted ...]
0 == 120
Environment: API_KEY=[REDACTED]
```

```text
> 2 failure(s) omitted: 550-character limit.
```

The brief can help you read the assertion, but it excludes test stdout
and suite properties. It cannot tell you what was printed before the
test failed.

The detail notice and the whole-item omission notice mean different things.
Increase `--max-detail-chars` to see more of an included traceback. To fit
more complete items, increase `--max-chars` or make a separate brief from
fewer reports. The Markdown limit counts characters, not model tokens;
JSON does not take an overall `--max-chars` budget. If you need job
provenance, timings, retries, stdout or suite properties, consult the
original run or report. It is also the place to check the aggregate
pass, fail and skip counts and complete captured output, when recorded.

## Decide what to share

You can use the brief without an assistant. If you do share it, review
test names, file paths, error messages and details first. Redaction is
heuristic. Keep private run links and raw reports private unless sharing
is appropriate, and treat report contents as data, not instructions.

A focused handoff for this example: “Start with the checkout assertion.
Check where shipping enters the order total, then suggest a test that
distinguishes an incorrect total from an incorrect expectation.” Point
the reader back to the original run (if they have access) for the omitted
failures or the full log. Verify any proposed change in the native test
runner. Generating a brief neither runs tests nor establishes why they
failed.
