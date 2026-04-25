# Samples

This repository includes a small markdown-based sample corpus for simulating the core newsletter workflow before connecting real email data or automation tools.

## Contents

- `samples/newsletter-april-edition.md` - A sample outbound newsletter email for the "AI Coaching Newsletter" April Edition.
- `samples/emails/` - Synthetic subscriber replies to the April newsletter.

## Current Sample Set

The first sample batch contains one outbound newsletter and ten inbound replies. The reply set intentionally includes useful, messy, and operational messages:

- Positive feedback from a coaching practitioner.
- Skeptical feedback about privacy and confidentiality.
- A direct unsubscribe request.
- An out-of-office auto-responder.
- A mailbox bounce.
- A frustrated negative response.
- A sales inquiry from an HR leader.
- A low-information acknowledgement.
- A request for a reusable resource.
- A confused or misdirected forwarded reply.

## Generation Process

These samples were generated from the following project prompt:

```text
Create samples/ and add a sample newsletter email for "AI Coaching Newsletter", "April Edition".
Create samples/emails/ with 6-12 markdown examples of newsletter subscriber replies.
Include useful replies, bad replies, auto-responders, bounces, and common emotional or operational responses.
Write SAMPLES.md at the project root referencing the folders and describing the process and criteria used.
```

## Criteria

The sample files are designed to support early development and testing of newsletter-agent behavior:

- Use markdown so samples are easy to inspect, diff, and edit.
- Keep examples synthetic and avoid real personal data.
- Include frontmatter metadata for simple parsing and filtering.
- Cover a range of reply categories, not only positive engagement.
- Include non-human messages such as bounces and auto-replies.
- Include low-signal and messy replies because real inboxes contain them.
- Make the newsletter realistic enough to test summarization, routing, classification, and response drafting.

## Suggested Uses

- Test email classification by `response_category` and `sentiment`.
- Prototype reply triage rules, such as unsubscribe handling, bounce suppression, sales routing, and feedback capture.
- Generate evaluation fixtures for future newsletter automation.
- Use the outbound newsletter as source context when testing whether replies are relevant to a specific campaign.
