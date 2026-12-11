# Local response logs

The app saves model responses here for local troubleshooting and usage review. The generated files are ignored by Git because response content can be sensitive and the files can accumulate over time. This README stays in Git so readers know what the ignored files are for.

## Daily files

After a successful model call, the app appends one JSON record to the file for the machine's local calendar day:

```text
responses-YYYY-MM-DD.jsonl
```

Each line is a standalone JSON object (JSON Lines). It contains the provider response and a `local_cost_estimate` with model, token counts, configured USD rates per million tokens, and estimated cost when usage and rates are available. The provider response includes its response ID, creation time, model, usage, and generated output.

## Why the logs are split by day

Think of this as a short trail from a user's question to an operator's review:

1. **The user gets an answer.** The app records the provider response and usage details after the interaction, so a maintainer can inspect what the model returned. The current log does not include the user's prompt or full conversation.
2. **The engineer narrows a problem to a day.** If an answer looks incomplete or surprising, open that day's file and inspect the response ID, model, output, and token usage. A daily slice is easier to scan than one ever-growing file.
3. **The operator reviews usage.** The per-response estimates make it possible to group or sum costs by day, spot unexpectedly token-heavy calls, and compare usage after a model or prompt change.
4. **The team manages local storage.** Separate files make older days easier to archive or remove when they are no longer useful. Rotation starts a new file each day; it does not automatically delete old files.

The filename uses the local timezone of the machine running the app. An older `responses.jsonl`, if present, is a pre-rotation log; new responses go into date-named files.

## Reading cost estimates

Rates come from the root `.env` and should match the selected model and provider. Estimates use reported input, cached-input, and output token counts when available. They are useful for local comparisons, but are not invoices and may exclude provider fees, special processing rates, or other adjustments. Update the configured rates when changing models or providers.

Do not commit generated response logs. They can contain user-specific or otherwise sensitive generated content. Review, archive, or prune them locally according to your retention needs.
