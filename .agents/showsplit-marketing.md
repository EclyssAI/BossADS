# Product Marketing Context — ShowSplit (en-US, US market)

**Version:** v1 · 2026-12-02 · Source of truth: repo EclyssAI/LiveSplit-Fundacion (`PROJECT_STATE.md`, `docs/brand/BRAND_KIT.md`,
`docs/marketing/LAUNCH_PACK.md`, `marketing/` growth operation). If this file and that repo disagree, the repo wins.

## Product
- **What:** web tool that turns a Whatnot **Weekly Orders Report** into one statement per consignor: split rule printed,
  Order ID on every line, platform fees from the file (estimates labelled), late refunds carried to the next statement
  and linked to the original sale, closed statements immutable, NOT FINAL while an item cost is unknown, PDF/CSV export.
- **Public demo:** https://showsplit-demo.vercel.app — SYNTHETIC sample data only; **uploading real files is off**
  ("compatibility with real Whatnot files is still being validated").
- **Price:** planned US$9.99/month. **Nothing is charged; no checkout exists.** Early-access list is CLOSED until the
  owner approves storage. Goal: US$1k MRR (long term). Solo, independent operator, R$0 budget, no paid traffic.
- **Hero line:** "One Whatnot report in. Every consignor statement out."

## Customer
US Whatnot sellers of cards/TCG/collectibles who **sell for others** (consignment): small card shops, mid-volume sellers,
breakers handling others' product. Not buyers/collectors in general. Not developers.
Core job: "Settle up with every consignor from my weekly report — and know what I actually kept."

## Voice
Careful bookkeeper at the card show: exact (cents, Order IDs), plain (show, split, 70/30, payout), fair to both sides,
modest (say what it doesn't do). Sentence case, short sentences. No "seamless/powerful/AI/#1", no user counts, no testimonials.

## Never claim
Automatic payouts, "pays your consignors", tax-ready, audit-proof, verified Whatnot fees, consignor portal, real time,
partnership/affiliation with Whatnot, income or time saved, lifetime free, discounts, a launch date.
Always: "Independent tool, not affiliated with Whatnot, Inc." · "Sample data" on demo footage · "kept so far / not final", never "profit".

## Operation (where things live in LiveSplit-Fundacion/marketing/)
research/ (communities, discussions, keywords, creators, content intelligence) · videos/ (+ `src/build.cjs` recorder) ·
carousels/ (+ `src/render.cjs`) · captions/ · calendar/ · distribution/ (LINK_REGISTRY.csv: every link carries `src` +
UTMs) · analytics/ (POST_LOG.csv, LEARNING_LOOP.md, weekly_review.py) · strategy/ · reports/.

## Learnings
(empty — add only owner-approved, evidence-backed learnings after the first weekly review)
