# Changelog

## 2026-12-30: the two request forms, price by order quantity readable on a phone

Approved by Jered on December 30, 2026 ("Fix both forms"). Layout only. Only design-tools/request-a-part.html and
design-tools/request-a-transformer.html changed.

- The same two style lines the six designers got earlier today: in a box 460 px wide or less, the price table runs
  down the page, one order quantity to a row, so the price for the largest order no longer runs off the edge.
- The calculations, prices, request text and PDF code are the same, byte for byte.

## 2026-12-30: price by order quantity readable on a phone

Part of the same phone-layout fix ("Fix both phone layouts", "Fix all five"). Layout only, from
magnetics-design-engine PR 22. The six designers with a price table changed: choke-designer, dc-inductor,
llc-transformer, mf-transformer, lcl-reactor and cm-choke.

- In a narrow box the table's last column, the price for the largest order, ran off the right edge. When the box is
  460 px wide or less, the table now runs down the page instead, one order quantity to a row.
- Two style lines in each page. The two request forms carry the same table and are not changed.

## 2026-12-30: the other five designers readable on a phone held sideways

Approved by Jered on December 30, 2026 ("Fix all five"). Layout only, from magnetics-design-engine PR 21.
Only design-tools/choke-designer.html, dc-inductor.html, llc-transformer.html, mf-transformer.html and
planar-transformer.html changed.

- On screens 861 to about 1,060 px wide, such as a large phone held sideways, a design's details ran off the
  right edge. They now sit under the drawing from 861 to 1,080 px, as on the LCL reactor and common-mode choke
  pages. Narrower and wider screens are as before.
- One style line in each page. The calculations, prices and PDF code are the same, byte for byte.

## 2026-12-28: LCL reactor and common-mode choke designers readable on a phone

Approved by Jered on December 28, 2026 ("Fix both phone layouts"). Layout only, from magnetics-design-engine PR 20.
Only design-tools/lcl-reactor.html and design-tools/cm-choke.html changed.

- A design's details ran off the right edge on a phone, and on screens 861 to about 1,060 px wide, such as a large
  phone held sideways. They now sit under the drawing up to 700 px and from 861 to 1,080 px. Wider screens are as before.
- Two style lines in each page. The calculations, prices and PDF code are the same, byte for byte.

## 2026-12-28: medium-frequency transformer designer asks which side the series inductor sits on

Approved by Jered on December 28, 2026 ("Fix it and put it live"). Built from magnetics-design-engine PR 18.
Only design-tools/mf-transformer.html changed.

- The tool took the core's flux from the DC-link voltage alone. With the series inductor on the DC-link side
  the battery's highest voltage times the turns ratio sets it instead, up to 25% more in the page's own example.
  The page now asks for the side. "Not decided yet, or on both sides" is the default, and every design then holds
  with the inductor on either side.
- The outer legs and yokes also carry the transformer's leakage flux, so they are now worked out separately
  from the core inside the windings. This moves battery-side results a little too.
- CLLC designs, and DAB designs that use the leakage as the inductor, are sized for the higher of the DC-link
  voltage and the battery's highest voltage times the turns ratio.
- The page, the copied text and the PDF design sheet say which side the figures assume and give the inductor's
  value for that side. Core loss is shown at the worst point and at its highest (light load).
- The barrier between the windings must be above zero. The stated agreement of the DAB current with the
  simulation is corrected from 0.1% to 0.2%.
- 100 kW example, first design, at the built-in copper price: before, 10:8 turns, 0.29 T, 296 W, €680. Battery
  side now: same design, 0.30 T, 293 W, €680. DC-link side or not decided: 8:7 turns, 0.29 T, 263 W, €715.
- 30 kW CLLC example, first design: €337 -> €344, 0.20 T -> 0.18 T, 139 W -> 115 W.
- On a phone, a design's details (flux, losses, inductor) ran off the right edge of this page, before this change
  too. They now sit under the drawing. Built from magnetics-design-engine PR 19.

## 2026-12-28: planar transformer designer replaces the first planar calculator

Approved by Jered on December 28, 2026 ("Put it live"), after he asked for the calculator that went
live with pull request 25 to be fixed and made better. Built from magnetics-design-engine PR 17.

- design-tools/planar-transformer.html is now built from magnetics-design-engine (`planar-transformer/`),
  like the other designers. It gives ranked layer stacks with copper and core loss, hot spot, leakage,
  capacitance, efficiency, size and weight, a checks table that says "Not checked" where we can't
  stand behind a figure, advice when nothing fits, the PDF design sheet, the send box with the NDA
  line, remembered inputs and visit counting. Kept from the first version: the inductance tolerance,
  the source links and the current waveform chart. No price: it comes with a quotation.
- design-tools/sheet.html can now show a sheet without a price. The other eight tools' pages are not
  touched, and their sheets come out byte for byte the same with the new script.
- tools.html: the planar card, index line, introduction and note describe the new tool.

## 2026-12-21: reactor designer uses the mill's guaranteed steel stacking

Approved by Jered on December 21, 2026 ("yes, go ahead"). The grid filter reactor designer assumed its
two silicon steels stack to 96% (0.35 mm, 35HX300) and 94% (0.20 mm, 20HX1200). Nippon Steel's grade
table guarantees at least 95% and 93%, so the page now uses those minimums.

- 1 MVA, 690 V example at 200 sets: inverter side €2,503 -> €2,487 (same design), grid side
  €1,876 -> €1,937 (new design), both together €4,380 -> €4,423.
- The 100 kW example uses neither steel and is unchanged. No cost input, limit or wording changed.
- Built from magnetics-design-engine PR 16. Only design-tools/lcl-reactor.html changed.

## 2026-12-21: supply agreement length (company page)

Approved by Jered on 21 December 2026 ("Change it", then "yes both"). The company page's
customer steps said a supply agreement runs "two to three years". It now says "five years from
series approval of parts from our cell", matching customer term sheet v2. Five years is the
opening position and may be negotiated down. Text change only; nothing else on the page changed.

## 2026-12-21: pre-outreach fixes (from the review of ChatGPT's website recommendations)

Approved by Jered on 21 December 2026 ("Make all seven"). Review with the reasons for each change:
Claude Doc "Website review: ChatGPT's 11 recommendations, with verdicts and plan (Dec 21)".
Text and display changes only. No calculation, catalogue, price assumption, pricing method or
page layout changed. Brand, colours, navigation, the six tools, free access, browser-side
calculation, the investor page and "Every part on the record" are unchanged.

### 1. Current versus planned (index.html, company.html)
- "Samples in days, not weeks" replaced by "Designs in days, samples in weeks". The plan gives
  2 to 4 weeks for small parts and 4 to 6 weeks from design to sample (capability sheet, Dec 15).
- "with samples in days" (homepage EV card, company page) now "with a priced design in days".
- Production cell described as planned for 2028 (homepage step 2, "What we build", company page
  quote), and samples before then as built in our sample lab or a partner winding shop.
- Test record per part written as planned ("will carry").
- New "Where we are today" line on the homepage and an extra sentence in the company page's
  "Today" note: co-design, quotes on drawings and engineering samples now; production from 2028.

### 2. Team (company.html)
- Founder bio placeholder, the design expert and the production lead now use the Seed Pitch v2
  slide 17 wording, with Jered's permission (21 Dec 2026): "Design expert · In talks" and
  "Production lead · In talks". No names.
- Advisers: University of Belgrade only (Niš removed), as in the Seed Pitch v2.

### 3. Second source and step-in right (company.html)
- "We start as a second source. The part's design and process stay ours, and the customer gets
  exclusive supply of it." is now: your converter design stays yours, our part design and process
  stay ours, exclusive supply for a set period, and the right to have the part made elsewhere if we
  fail to deliver. Wording from the capability sheet's settled terms. Sample and engineering-charge
  wording unchanged.

### 4. Margin no longer shown on the six designers (design-tools/*.html)
- Price bar: "Scrap", "Overhead", "Setup" and "Margin" (or "Scrap, overhead, setup" and "Margin")
  merged into one segment, "Scrap, overhead, setup and margin". Same total, same price.
- "Margin (%)" and "Factory overhead (%)" removed from the editable price assumptions (kept as
  hidden inputs with the same ids, so the calculation reads the same values from costs.ini).
- Reactor designer: "close to our business plan's €2,400, 60% and 12 hours" removed.
- Built from magnetics-design-engine (templates and website/build/skin.py) with
  `sh website/build/build.sh`; before the change the build reproduced the live pages byte for byte.

### 5. Homepage (index.html)
- Technical headline in the hero: "Custom power magnetics, engineered for your converter."
- New "Design a grid filter reactor" button beside the PFC and LLC request buttons.
- Hero label "Built in Serbia" now "Belgrade, Serbia"; page title "made in Serbia".

### 6. Investor and company figures synced to Seed Pitch v2 (investors.html, company.html)
- 33 product categories -> 75 product ideas in two independent scans.
- 10 years modelled -> 7 years (2027 to 2033), loan cover tested year by year.
- Timeline 2028–30 / 2031–36 -> 2028–29 / 2030–33, with the deck's gates (the automation gate
  in words, without the figure).
- Chinese leader: about €600 million -> about €570 million of magnetics a year.

### 7. Small fixes
- Request forms: "The three below" now matches the number of designs shown.
- Every send box: "for a first engineering review", and "If you need an NDA before you share
  drawings, say so and we will sign one with you first."
- Company page: new "Testing and quality" section (planned): every part tested, every part
  traceable, first-article documents before series supply, ISO 9001 targeted for late 2027.

### Tests
- Every inline script in the changed pages passes `node --check`; every changed page's tags balance.
- Design-tool pages rebuilt from source; the diff against the live pages shows only the lines above.
- To do after merge: open every page on the live site at desktop and phone width, run each
  designer once and send one test design.

## 2026-12-21: design expert wording

Company page, design expert card: now "A Serbian power-magnetics engineer with experience in
medium-frequency and DAB transformers, common-mode chokes and high-frequency inductors."
(Jered's own wording, 21 Dec 2026.) The card's "In talks" label is unchanged.

## 2026-12-21: free samples on the designers' price note

Every designer, both request forms and the design sheet: the price-by-quantity note said
"Engineering for a new design and samples are quoted separately." It now says "Samples are free;
an engineering charge for a new design, agreed in writing before the samples, is added to a first
order above a minimum.", matching the company page. Jered's decision, 21 Dec 2026. Built from
magnetics-design-engine website/build/sheet.js.

## 2026-12-21: free samples for qualified projects

Every free-sample line on the homepage, the company page, the designers, the request forms and the
design sheet now says "for qualified projects", as in Funding Strategy v2 (a real programme with
volumes and a timeline). Jered's decision, 21 Dec 2026.

## 2026-12-21: homepage automation line

- index.html, the two-families paragraph: "We add automation only for parts with signed orders behind them" now reads "We add an automated line for a part family only once signed orders are behind it", matching the deck (one automated line per part family, each against its own signed orders). Jered's decision.

## 2026-12-21: tools page top list matches the cards

- tools.html, list at the top, EV charging & power supplies: each request form now sits right after its designer (PFC choke, Request a PFC choke, LLC transformer, Request an LLC transformer), the same order as the cards below. No wording changed. Jered's ask.

## 2026-12-21: solar and storage tools in priority order

Tools page, list and cards: grid filter reactor first, then the medium-frequency transformer, the DC
inductor and the common-mode choke (was DC inductor, reactor, MF transformer, CM choke). Order
follows the plan: reactors lead (largest family in model v9), the MF transformer is paired with them
as a first product, CM chokes have zero volume until customers confirm. Jered's decision, 21 Dec 2026.
No wording changed.
