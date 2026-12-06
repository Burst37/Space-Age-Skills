# Bulk local-business leads

## Verbatim (Bay Area plumbers demo)

Spoken to Claude. Auto-captions; lightly punctuated only.

> Hey Claude, are you able to find a bunch of different plumbing companies in the San Francisco area? If you could find at least 20 different plumbing companies in the area, if you can find more, that would be great. And I'd also like you to find a verified contact email for these companies as well. That's going to be the best contact email that we can reach out to. We essentially do marketing services for plumbers. So, I want you to find these plumbing companies, find the best person to reach out to for pitching these marketing services to, whether it's their growth manager or their marketing manager or maybe the CEO as well. Whoever's email that we can get to, if we can get a verified email from them as well, that would be perfect. Please make sure to use the Firecrawl MCP that we have here in order to do this search across all the different plumbing companies, finding the companies, but then of course finding the individuals that we want to contact, and then of course finding their emails to contact to, and ensuring that they are verified and deliverable for us to do a marketing campaign, an email marketing campaign towards.

## Reusable template

```
Use the Firecrawl MCP to find at least {n} {industry} companies in {geography}. More is fine if they are real matches.

For each company, find the best person to pitch {offer} — prefer {roles}, or the CEO if those roles are not available. I need a verified, deliverable individual work email, not a general inbox.

Search companies first, then the individuals, then their emails, and verify deliverability. Write a CSV grouped by:
- A: verified, safe to send
- B: likely good
- C: check company / no email
- excluded or not found

Do not guess addresses. Only mark A as ready to send.
```

In the demo (`{n}=20`, plumbing, San Francisco / Bay Area, marketing services for plumbers): 31 companies came back with decision-maker emails — 15 tier A, 12 tier B, plus a C/"check" group and some exclusions. The earlier search pool was 282 Bay Area plumbing decision-makers, so the 31 were a slice. The speaker also said the same approach worked for niche companies in Australia. For larger runs, ask for 100 or 200 and let the agent keep going.
