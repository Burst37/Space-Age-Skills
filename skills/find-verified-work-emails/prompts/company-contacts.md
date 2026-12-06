# Best contacts at one company

## Verbatim (Flexport demo)

Spoken to Claude after pasting/providing the company page. Auto-captions; lightly punctuated only.

> Hey Claude, can you use the Firecrawl MCP to find me the best contact emails at this company? So if we can get the CEO email, if we can get the email of the marketing person, or whoever is going to be most likely to respond to us, that's the kind of emails that we're going to be looking for here. Essentially, we want to pitch some marketing services to them. So we want to get whoever's going to be the best at this company to contact for a potentially taking them on a marketing retainer to sell them some services. So if you can get the best emails for that, that'd be great. Thank you. And just to make it clear, I am of course looking for individual emails, not too old of general emails, but the individual emails that we are likely to get a response from.

"Not too old of general emails" is almost certainly "not those old general emails" (info@ and the like).

## Reusable template

```
Use the Firecrawl MCP to find the best contact emails at {company}. {company_url_or_page}

I want individual work emails — not general inboxes — for the people most likely to respond to this pitch: {offer}. Preferred roles if available: {roles}.

Return only verified, deliverable work addresses. Rank the best first touch, then 2nd/3rd/4th fallbacks. If someone is found but the email is hidden or missing, list them and any extra credit cost to reveal. Do not guess addresses.
```

In the demo (Flexport, YC W2014), Apollo returned six verified work emails (Director of Growth, Head of Marketing Communications, Head of Marketing, Marketing Manager, Product Marketing / Growth Manager, Founder & CEO). The agent ranked Christopher, Director of Growth Marketing, as the best first touch. Some other people were found with no email on file, or with an email that could be revealed for 30 more credits.
