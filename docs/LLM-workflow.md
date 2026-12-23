# How to learn with an LLM

Use an approved tool for work within its permitted scope. Read the diff and commands before running them. Never paste private images, sensitive file paths, credentials or company records into an external assistant. Recreate private failures with synthetic examples. Keep an approved copy of evidence in the right environment.

## One cycle per important decision

1. **Predict.** Write your expected result or likely failure and one reason before seeing the assistant's answer. A rough sketch is fine.
2. **Ask for teaching.** “I understand video inference but struggle with box coordinates. Give one example with unequal image dimensions. Ask me for the next step and wait. Do not solve my fixture.”
3. **Specify the job.** Give the interface, units, allowable inputs, resource limits and acceptance test. Ask for a small patch, its assumptions and a list of what remains untested.
4. **Challenge the answer.** “Find the smallest input that could make this pass ordinary tests and still be wrong. Explain which claim that input tests.” Run it. Preserve a failing case if one exists.
5. **Verify independently.** Use a hand calculation, original source, trusted reference implementation, actual execution or device trace. A second chatbot agreeing is insufficient. If the suggestion works, state exactly what you verified. Do not fabricate a tool mistake.
6. **Explain and transfer.** Close the chat for a short explanation. Predict the effect of a new input. Then use your tools to implement and verify the change. Describe which assumption broke or held.

## Change how you ask as the work progresses

| Stage | Ask the tool to help with | Evidence you must supply |
|---|---|---|
| Data | Suggest search terms, possible label mistakes and leakage tests. | Original source and usage evidence, a hand-reviewed sample and a deliberately leaking split. |
| Training | Compare two resolved configurations and identify confounders. | Initial state, actual loading logs, fixed split, training curves and checkpoint restoration. |
| Diagnosis | Rank three explanations and give a cheap test that could reject each. | Perform the most informative test first. Record what the result rules out. |
| Internal analysis | Reason over a synthetic example of a distribution shift. | Approved analysis on the real development set. Keep the test set sealed. |
| Deployment | Critique the timing boundary, preprocessing and device-specific build plan. | Device logs, matched outputs, dropped frames, latency percentiles and repeat runs. |
| VLMs | Draft prompt variants and malformed example outputs. | Pinned revisions, hand-reviewed labels, held-out results and raw parse failures. |
| Handover | Draft a README from actual command logs. | A second person follows it from a clean checkout and reports missing steps. |

## What to document

For each substantial AI-assisted decision, fill one row in reports/ai-decisions.csv. Link a short sanitized prompt or summarize it. Keep the actual test and command output. No chat transcript is required. Once a week compare two prompt approaches on the same small problem, such as a vague request versus an explicit specification. Compare hidden test failures, repair time and remaining uncertainty. Adapt the next prompt based on the outcome.
