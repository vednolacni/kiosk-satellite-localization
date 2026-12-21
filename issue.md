**Title:** Slovenian (sl) localization

**Body:**

Hello! I would like to add Slovenian to Kiosk Satellite.

- **Language tag:** `sl` (standard Slovenian, no regional variant). Native language name: Slovenščina.
- **Scope:** the complete current English catalog (217 files, 6,222 messages at source revision `3ef17f3`, repository `main` at `dcc0aac`). It is ready in my fork and passes `tools/catalog.py validate` (`sl: new language; 0 missing; 0 source changes need review`). I will submit it as one PR, synced with `main` before I request review.
- **Translator:** I am a native Slovenian speaker. I review every message before submitting and keep a glossary so terms stay consistent (product names are not declined, e.g. »v sistemu Home Assistant«).
- **AI assistance:** I prepared the drafts with Claude (Anthropic) through Claude Code, working from the English source, its context notes and my glossary. I also used Claude for a second review pass. Optional training was turned off before any project material was used. The PR description will include the full disclosure (product, account type, terms link and scope).
- **Rendering:** Slovenian uses the Latin script with č, š and ž (plus ć and đ in some names), so I don't expect font problems. I haven't tested on a device yet, so the PR will say "not yet tested". Some Slovenian labels are longer than the English ones, and I'm happy to shorten any that don't fit.

**Question about plural forms**

Slovenian has four number forms: singular, dual, and two plural forms (1 pogled, 2 pogleda, 3 pogledi, 5 pogledov). The catalog supports only named placeholders, and `tools/catalog.py` rejects ICU plural expressions, so a message like `{count} views` cannot be correct for every number as a plain Slovenian sentence.

About 75 messages depend on a number this way (counts, "N minutes ago", "Retrying in Ns" and similar). I rephrased them so they read correctly for any number, without changing their meaning:

- a label followed by the number: `{count} views` becomes "Pogledi: {count}" ("Views: {count}");
- abbreviated units, which don't inflect: "pred {count} min" ("{count} min ago"), "Nov poskus čez {seconds} s" ("Retrying in {seconds} s");
- separate English messages for one item (for example `1 view`) are translated normally.

Is this approach acceptable to you? If plural support is planned and you would rather have those messages wait for it, I'm happy to adjust. The PR will list every rephrased message so it is easy to review.

Thank you for making the app translatable!
