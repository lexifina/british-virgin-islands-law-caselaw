# British Virgin Islands: case law in git

Judgments of the Eastern Caribbean Supreme Court in and for the Territory of the Virgin Islands (the High Court of Justice and the Eastern Caribbean Court of Appeal), and of the Privy Council on appeal, as the Eastern Caribbean Supreme Court publishes them on [judgments.eccourts.org](https://judgments.eccourts.org/category/territory-of-the-virgin-islands/) and, for Privy Council judgments the ECSC site does not carry, as the Judicial Committee publishes them on [jcpc.uk](https://jcpc.uk/): one file and one commit per decision, dated noon America/Tortola on the day of judgment the court records.

**What is in it now:** 1287 decisions (855 High Court, 393 Court of Appeal, 39 Privy Council), 1992 to 2026, under `high-court/`, `court-of-appeal/`, `privy-council/`, by year. The ECSC site lists 1437 Virgin Islands entries; the rest are listed below. jcpc.uk lists 59 appeals from the Virgin Islands since 2009: 30 are added from it (the text layer of the judgment PDF, `Source:` the case page), 11 were already here from the ECSC site, and the rest are pending, protected or share one judgment with another appeal.

The text is the court site's own text of each judgment, as its WordPress API serves it, or, where the site serves no text, the text layer of the linked PDF; 11 judgments whose PDF is page scans with no text layer are read by OCR (Tesseract, locally) and say so in their header and commit (`Text-source: text by OCR ...`); their text is checked against the vocabulary of the court's typed judgments and the year of judgment, and goes through the same protection, but is not proof-read; otherwise nothing is checked against the PDF. Each commit carries `Court:`, `Decided:`, `In-force:`, `Text-source:`, `Source:` and `Source-pdf:` trailers, and `Case-number:` where the site records one.

## Left out

163 protected matters are not taken: children, adoption, family and matrimonial disputes (including parties who share a surname), sexual offences and anonymised parties, judged from the title, the case number and the first page. They are not listed here.

- Sphereinvest Global High Yield Fund Ltd et al v Eximtech Investments Ltd et al (https://judgments.eccourts.org/sphereinvest-global-high-yield-fund-ltd-et-al-v-eximtech-investments-ltd-et-al/): no day of judgment recorded
- The Queen v Rodney Simmonds Jr et al (https://judgments.eccourts.org/the-queen-v-rodney-simmonds-jr-et-al/): the PDF is page scans with no text layer (not OCRed)
- The Queen v Andre Penn (https://judgments.eccourts.org/the-queen-v-andre-penn/): the PDF is page scans with no text layer (not OCRed)
- Vendort Traders Inc v Evrostroy Grupp LLC (https://judgments.eccourts.org/vendort-traders-inc-v-evrostroy-grupp-llc/): the PDF is page scans with no text layer (not OCRed)
- January 28th – 30th, 2008 (https://judgments.eccourts.org/january-28-30-2008/): not a judgment category (digest or other)
- June 2nd – 4th, 2008 (https://judgments.eccourts.org/june-2-4-2008/): not a judgment category (digest or other)
- September 22nd – 25th, 2008 (https://judgments.eccourts.org/september-22-25-2008/): not a judgment category (digest or other)
- January 15 – 19, 2007 (https://judgments.eccourts.org/january-15-19-2007/): not a judgment category (digest or other)
- Ray George v Attorney General of the Virgin Islands (https://judgments.eccourts.org/ray-george-v-attorney-general-of-the-virgin-islands/): not a judgment category (digest or other)
- Transworld Metals SA (Bahamas) et al v Bluzwed Metals Ltd (BVI) et al (https://judgments.eccourts.org/transworld-metals-sa-bahamas-et-al-v-bluzwed-metals-ltd-bvi-et-al/): no day of judgment recorded
- Fortune Bright Global Limited v Central Shipping Co Limited (https://judgments.eccourts.org/fortune-bright-global-limited-v-central-shipping-co-limited/): no day of judgment recorded
- John Shrimpton et al v Dominic Scriven et al (https://judgments.eccourts.org/john-shrimpton-et-al-v-dominic-scriven-et-al/): no day of judgment recorded
- Zephaniah Donovan v Ivan Dartly Stevens (https://judgments.eccourts.org/zephaniah-donovan-v-ivan-dartly-stevens/): the PDF is page scans with no text layer (not OCRed)
- Omar Wallace Hodge v John Mark Ambrose Herdman (https://judgments.eccourts.org/omar-wallace-hodge-v-john-mark-ambrose-herdman/): the PDF is page scans with no text layer (not OCRed)
- Simon Frett et al v Alice Thomas et al (https://judgments.eccourts.org/simon-frett-et-al-v-alice-thomas-et-al/): the PDF is page scans with no text layer (not OCRed)
- Rex v Vicardo Farrell, Kareem Durant and Dakheme Cheltenham (https://judgments.eccourts.org/rex-v-vicardo-farrell-kareem-durant-and-dakheme-cheltenham/): the PDF is page scans with no text layer (not OCRed)
- Happy Lion Ventures Limited et al v RZ3262019 Limited (https://judgments.eccourts.org/happy-lion-ventures-limited-et-al-v-rz3262019-limited/): no day of judgment recorded

## Sources

| Source | Kind | Notes |
| --- | --- | --- |
| [Eastern Caribbean Supreme Court, judgments](https://judgments.eccourts.org/category/territory-of-the-virgin-islands/) | Judgments (text as served, PDFs) | Read on 27 November 2026 through `/wp-json/wp/v2/posts?categories=40`; robots.txt allows all; no terms of use for the judgments were found |

Built by `tools/caselaw_build.py` from the saved API response (`tools/caselaw_fetch.py`). Not legal advice and not an official publication. Licence: see `LICENSE`.
