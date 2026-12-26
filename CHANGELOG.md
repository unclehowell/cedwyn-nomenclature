# Changelog

## [1.3.2] - 2026-12-26

### Added
- Two OCR search-result variants from the 1916 strayed-ewes notice (South Wales Daily News, 23 September 1916, p. 2, art. 010; CE-2026-0437; British Newspaper Archive search-result OCR as served, page image not seen): “Grest Mouse Farm” on the Tŷ Mawr (Great House) page (/c/great-house-farm/) and “John Willings” on The Williams–Buckler family page (/c/williams-family/). The owner identified the notice as John Williams of Great House Farm, Llandough (26 December 2026); the archive OCR garbles both names, so each is held as an OCR search variant in quarantine, not a separate place or person and not a form shown to have been printed.

### Validated
- Tŷ Mawr (Great House) 52 → 53 wordings; The Williams–Buckler family 7 → 8 wordings. No existing wording, status or source was changed.

## [1.3.1] - 2026-12-25

### Added
- New wording “Great llouse Farm” on the Tŷ Mawr (Great House) page (/c/great-house-farm/): the OCR reading of “Great House Farm” in the South Wales Daily News, 15 June 1916, p.6, “A VICIOUS DOG”, the £5 claim at Penarth for two sheep of John Williams, Great House Farm, Llandough (incident 13 April 1916; CE-2026-0124; British Newspaper Archive search-result OCR, page image not seen). Marked as an OCR variant held as a search form in quarantine, not a separate place or a name shown to have been printed: “llouse farm” llandough (1916) finds the report, while the exact phrase “great house farm” cannot match it.
- The Tŷ Mawr (Great House) page now also lists the four search forms already in the lexicon and the home-page table since 1 November 2026 (“ST 167 733”, “ST 168 733”, “ST 1681 7331”, “CF64 2NN”), so page and data agree.

### Validated
- Same concepts and pages (27 concepts; Tŷ Mawr (Great House) 51 → 52 wordings; usage 216 → 217 rows). No existing wording, status or source was changed. The variant sits in date order (1916) and is picked up by search from public/lexicon.json, with no second search_forms entry.

## [1.3.0] - 2026-11-07

### Added
- New entry "River Ely (Afon Llai)" (/c/river-ely/, lexicon id `river-ely`): the forms Ely and Afon Llai from Captain W. H. Smyth, *Nautical Observations on the Port and Maritime Vicinity of Cardiff* (Cardiff, 1840), p.13 and footnote, checked on the page image of the digitised copy; Alan Thorne, *Place names of Penarth* (1997), p.4, as a secondary source. Records what is not checked: a parliamentary version of the 1840 words, and the scholarly view of the derivation. Closes unclehowell/cedwyn-nomenclature#16.

### Validated
- No existing concept, variant or page was changed; 26 → 27 concepts. The new entry is found by the search box; the A–Z list on the landing page is left unchanged while the page edit freeze is on.

## [1.2.2] - 2026-11-02

### Added
- "Who uses this wording": three wordings that showed "no institutional use found yet" now list catalogue records from The National Archives' Discovery catalogue (exact wording, case and accents counted): "Llandough, Cardiff" (ADM 188/796/74967, [1917]), "Urban District of Penarth" (YHL/PO/JO/10/10/673/1063, 1920; YHL/PO/JO/10/11/355/784, 1954; MT 78/139/9, 1957) and "Parish of Llandough" (YHL/PO/PB/3/plan1888/G10, 1888, as "Parish of Llandough juxta Cardiff"). Earliest dated use updated for each.
- public/usage.json carries the same references. Same-name records for other places and personal names (Cedwin, Kedwyn, Cedwyn) were checked and not counted.

## [1.0.1] - 2026-10-24

### Improved
- Provide consistent visible keyboard focus for term links, alphabetical navigation, search and interactive controls.
- Refresh the stylesheet cache key and align the lexicon data version / generated date with the rerelease.

### Validated
- 25 concepts / 147 recorded variants: every variant has a terminology status and source-description; 146 have a URL. The `BP plc` entry is explicitly a Wiki label without a source URL, so it has not been promoted to a sourced record.
- No concepts, terms or underlying claims were changed.
