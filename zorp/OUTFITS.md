# Zorp wardrobe + daily outfit log

Rule: ONE outfit per day. Both of that day's shorts use the same outfit (same `cost` + same `o.hat`/`o.prop`).
Never repeat the previous day's outfit; avoid repeating any outfit within 7 days.
Santa cap (`o.hat:'santa'`) + a Christmas tree in the background ONLY on Dec 20, 21, 22 and 25. Never on other days.
Pick an outfit that fits the day's topic when possible (chess -> chess sweater, money/odds -> trader, cooking fact -> chef).

## Wardrobe (alien.js ZCOST + hats/props)
- anchor (news-anchor suit + earpiece)  — used for the channel intro
- chess (oxblood chess sweater)
- trader (teal jacket + headset)
- tux (tuxedo, red bow) — pair with hat:'top'
- cowboy (vest, bandana) — pair with hat:'cowboy'
- chef (chef jacket) — pair with hat:'chef'
- boxer (red satin robe, gold trim, gloves) — pair with acc:headphones
- hawaii (flower shirt) — pair with hat:'lei'

When the 7 are used up inside a week, ADD a new outfit to `zorp/alien.js` (new ZCOST entry + its body
accessory branch, built with the explainer-assets order: silhouette, one top-left light, depth cues,
3-5 accents). Ideas: lab coat + goggles, astronaut suit, detective trench coat + hat, hoodie + headphones,
sports jersey, pilot jacket, raincoat, varsity jacket, king robe + crown, scientist, DJ, farmer overalls.
Keep the face, head, eyes and colours of Zorp exactly the same; change only clothes/hat/prop.
Commit new outfits back to the branch so the wardrobe grows.

## Log (append one line per day: date | outfit | hat/prop | videos)
2026-12-09 | anchor | - | intro (ZFO_01)
2026-12-09 | chess | - | Odds Race: Gukesh 29%->1.2% ; Internet Split: Game 11 comments
2026-12-09 | chess | - | Odds Race: Bitcoin dip-to-$40k 5%->75%->36% ; Odds Race: Fed hike 38%->98%
2026-12-09 | chess | headphones | Odds Race: AOC 2028 nominee 16%->1% ; Cause cards: Tesla-SpaceX merger collapse
2026-12-10 | tux | hat:top | Odds Race (scoreboard): Mamdani TIME Person of the Year 17%->88%
2026-12-11 | trader | headset | Odds Race (result): TIME Person of the Year - Mamdani 87% lost, Amodei 2% won
2026-12-11 | trader | headset | Odds vs Bets: Fury 59.5% market vs 67% of bets on Joshua
2026-12-11 | zoo | hat:safari | Trending story: Punch the monkey (Ichikawa zoo) dies at 1
2026-12-14 | boxer | headphones | Trending story (z1): UFC 335 Diego Lopes KOs Oliveira in 58s, +136 underdog
2026-12-15 | cowboy | hat:cowboy | Trending story (z1): Littler Ally Pally wasp conspiracy theory
2026-12-16 | hawaii | lei+headphones | Trending story (z1): GTA 6 $3.79B day-one record
2026-12-17 | chef | hat:chef | Trending story (z1): IPL 2027 auction Pathirana Rs 28 crore record
2026-12-21 | tux | hat:santa | Trending story (z1): HBO Harry Potter - 32,000 kids auditioned, Christmas Day premiere
2026-12-22 | anchor | hat:santa | Trending story (z1): Avengers: Doomsday $365M record domestic opening
2026-12-25 | chess | hat:santa+headphones | Trending story (z1) + (z2): Christmas Day
