---
name: studio-names-and-utms
description: Names every campaign, ad set, ad and file with one readable rule, and builds the UTM link for each ad so every sale traces back to the creator, hook and version. Use it before every build.
---

# Names + UTMs

Skill 32 of 40 · Launch · The AI UGC Studio by HeyOz

## What it does

Without names, the Lab can't tell which creator or hook won. This skill applies one naming rule everywhere and adds UTM tags, so a sale in Shopify or GA4 points straight to the ad that made it.

## Before you start

Read the Brand File first (BRAND-FILE.md). If it's missing, ask for it. You also need:

- list of passed files
- naming rule from the Brand File
- landing page URL

## Steps

1. Use one pattern: BRAND_FORMAT_CREATOR_ANGLE_HOOKVERSION_LENGTH_SIZE.
2. Name every file and every ad with it.
3. Name ad sets by audience and campaigns by goal and month.
4. Build each link with utm_source, utm_medium, utm_campaign and utm_content.
5. On Meta, you can use dynamic parameters such as {{ad.name}} in URL parameters so utm_content fills itself.
6. Paste the final URL in a browser and check the page and the tags load.

## Output

| File | Ad name | Ad set | Campaign | Final URL with UTMs |
|---|---|---|---|---|

## Rules

- Never invent results, reviews or numbers. Missing fact: ask, or write MISSING.
- AI creators explain and demonstrate. They never say they bought or used the product, and never describe a personal result.
- Names use only letters, numbers and underscores.
- Never rename a live ad: you lose the trail.
- The hook version is always in the name.

## Worked example

Example brand Solène: 30ml vitamin C serum, 9 ingredients, no fragrance, $40, for sensitive skin. All names and numbers are examples.

Solène (example): file and ad: SOL_UGC_Maya_Sting_H3_20_916. Ad set: US_Broad_F25-54. Campaign: SOL_Sales_Dec. URL: solene.com/serum?utm_source=meta&utm_medium=paid_social&utm_campaign=sol_sales_dec&utm_content={{ad.name}}

## Hands off to

- **Paused Build**: uses the names
- **Winner Log**: reads results by name

## Try it

Type this in Claude: "Use the Names + UTMs skill. Here's what I have: list of passed files; naming rule from the Brand File; landing page URL. Read my Brand File first."
