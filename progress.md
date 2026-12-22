# Napredek slovenskega prevoda (sl)

## Faza 0: priprava (končano 2026-10-12)
- Fork: vednolacni/kiosk-satellite-localization, polna zgodovina (unshallow), remote `upstream` = jxlarrea/kiosk-satellite-localization.
- `main` hitro previt na upstream/main `9b48a06` in pushan v fork.
- Veja `sl` ustvarjena iz `main` (še ni pushana).
- Upstream: `translations/sl/` ne obstaja; ni issueja ali PR-ja za slovenščino (preverjeno na spletnem vmesniku GitHub: 3 zaprti issueji, 10 zaprtih PR-jev, iskanje »sloven« 0 zadetkov).
- Katalog: 197 datotek `source/*_en.arb` (ne 196), 3865 sporočil, revizija `28cb2bf843bd4b25fb6a3af1f7f60cffb6a5e25e`.

## Faza 1: pravila in glosar (potrjeno 2026-10-15)
- Prebrano: README.md, docs/TRANSLATING.md, docs/CONTRIBUTOR-RULES.md, docs/PR-ACCEPTANCE.md, docs/CONTRIBUTOR-AGREEMENT.md (razdelek 5), .github/pull_request_template.md, tools/catalog.py.
- Glosar: `glossary.md` (v1; uporabnik je naročil nadaljevanje s fazo 2, odločitve D1 do D16 veljajo kot predlagane).
- Osnutek issueja: `issue.md`.
- Git identiteta (lokalno v repozitoriju): vednolacni <123391433+vednolacni@users.noreply.github.com>.
- Zapiski so od 2026-10-15 na ločeni veji `sl-notes` v forku (worktree `/home/user/sl-notes`).

## Faza 2: prevod
- 2026-10-15: `main` in `sl` usklajena z upstream/main `ed3d5e0`; katalog: 198 datotek, 3951 sporočil, revizija `26898f4d573212a790b4709c2825622fa0230c5a`.
- Načrt serij: `batches.txt`; orodja: `tools/extract.py`, `tools/build.py`, `tools/check.py`; zastavice: `flags.tsv`.

| Serija | Datoteke | Commit | Validate | Opombe |
|---|---|---|---|---|
| B01 | 15 datotek, 230 sporočil (about_identity do drawer_updates) | glej `git log sl` | OK, check.py 0 težav | »Phrase« → »Besedilo« (sprememba glosarja) |
| B02 | 15 datotek, 347 sporočil (entity_picker do gesture_outcomes) | glej `git log sl` | OK, check.py 0 težav | 4 negotova mesta v floti (N) |
| B03 | 15 datotek, 231 sporočil (gesture_trigger_editor do plugins_actions) | `a0eb483` | OK, check.py 0 težav | zvočne oznake Hi-Res in kHz enake angleščini (O) |
| B04 | 14 datotek, 254 sporočil (plugins_general do remote_overview_controls) | `b31e358` | OK, check.py 0 težav | »asset« = sredstvo (N); »this release« v sestavi (N) |
| B05 | 14 datotek, 255 sporočil (remote_overview_health do settings_camera_streaming) | `4a68f59` | OK, check.py 0 težav | relativni časi in štetja preoblikovani (S) |
| B06 | 11 datotek, 278 sporočil (settings_camera_streams_errors do settings_device_permissions) | `eed489c` | OK, check.py 0 težav | tehnični identifikatorji v napakah pretokov ostanejo (baseUrl, serverId …) |
| B07 | 10 datotek, 270 sporočil (settings_device_remote_administration do settings_esphome_announcements) | `d52f499` | OK, check.py 0 težav | popravek GitHub sklona v plugins_repository_errors |
| B08 | 14 datotek, 223 sporočil (settings_esphome_bluetooth do settings_home_assistant_rotation) | `ea5c999` | OK, check.py 0 težav | ime HA nastavitve (D13) označeno |
| B09 | 12 datotek, 218 sporočil (settings_home_assistant_setup do settings_kiosk_permissions) | `ff29b9e` | OK, check.py 0 težav | pot v HA (D13) označena |
| B10 | 11 datotek, 171 sporočil (settings_lockdown_general do settings_media_player_sendspin) | `9a50012` | OK, check.py 0 težav | pot v vmesniku Music Assistant prevedena (O) |
| B11 | 12 datotek, 280 sporočil (settings_media_player_sonos do settings_screensaver_face_preview) | `41a3cd4` | OK, check.py 0 težav | ime Android nastavitve in »luč zaslona« označena |
| B12 | 12 datotek, 285 sporočil (settings_screensaver_general do settings_screensaver_media_home_assistant) | `3502541` | OK, check.py 0 težav | oblika datuma LLLL-MM-DD (N) |
| B13 | 13 datotek, 277 sporočil (settings_screensaver_media_local do settings_search_extras) | `724fedb` | OK, check.py 0 težav | pot v aplikaciji in »Občuti se kot« označena |
| B14 | 10 datotek, 302 sporočil (settings_voice_satellite_appearance do settings_voice_satellite_tester) | `e72436c` | OK, check.py 0 težav | pot v HA (D13) in stran »Home Assistant Setup« označeni |
| B15 | 10 datotek, 214 sporočil (settings_voice_satellite_timers do setup_permissions) | `d229103` | OK, check.py 0 težav | pot v HA za dolgotrajne žetone (D13) označena |
| B16 | 10 datotek, 116 sporočil (setup_qr_scanner do voice_timers) | `103da45` | OK, check.py 0 težav | zadnja serija; finančni izrazi označeni |

Faza 2 končana 2026-10-15: 3951/3951 sporočil v 198 datotekah, 187 zastavic (negotovo 38, preoblikovano zaradi števila 65, placeholder v sklonu 36, drugo 48).

## Faza 3: preverjanje (2026-10-15)
- `tools/verify.py` (neodvisen od check.py): 3951 sporočil, 0 napak, 33 upravičenih opozoril (angleški `...` proti `…`, pika zunaj »…«, imena in kratice enake angleščini).
- `tools/terms.py` in primerjava enakih angleških nizov: brez sklanjanja imen izdelkov in brez zavrnjenih različic; poenotena »Not available on this device.« in »Search settings« (commit `a142109`).
- `git fetch upstream`: upstream/main ostaja `ed3d5e0`. `catalog.py validate --base-ref ed3d5e0 --head-ref a142109`: `sl: new language; 0 missing; 0 source changes need review`, izhod 0. `catalog.py validate`: izhod 0.
- Avtorji commitov upstream/main..sl: samo vednolacni; Co-Authored-By: 0; spremenjene datoteke: samo `translations/sl/*_sl.arb` (198).
- `sl-review.xlsx` (`tools/review_xlsx.py`): veja `sl-review` (commit `5918dbd`) in poslana uporabniku.
- PR znotraj forka `sl` → `main`: https://github.com/vednolacni/kiosk-satellite-localization/pull/1 (198 datotek, 17 commitov, mergeable).
- Opomba: orodje GitHub ob ustvarjanju PR-ja samodejno doda podpis »Generated by Claude Code«; odstranjen s takojšnjo posodobitvijo opisa (pravilo 2). Upstream PR odpre uporabnik sam.
- Faza 3 končana; čakam na popravke uporabnika (faza 4).

## Faza 5: uskladitev z upstream `dcc0aac` (2026-12-21)
- Upstream je od `ed3d5e0` napredoval za 502 commitov: katalog 217 datotek, 6222 sporočil (prej 198/3951); dodani jeziki hu, it, pl, vi.
- Delo poteka na veji `claude/busy-ritchie-s5lswb` (iz `sl` + merge upstream/main `dcc0aac`); `sl` in PR #1 ostaneta nespremenjena do potrditve uporabnika.
- Odstranjenih 115 opuščenih sporočil in datoteka `settings_voice_satellite_migration_sl.arb` (vir odstranjen); 12 zastavic za odstranjene ključe izbrisanih.
- 10 sporočil s spremenjeno angleščino posodobljenih (serija C00, commit `2350674`).
- Novi izrazi: glosar razdelek 19.
- Manjka 2435 sporočil v 108 datotekah (20 novih): serije C01 do C09 (`batches/C0N.assign`), preverjanje vsake s `tools/checkbatch.py`.

| Serija | Sporočil | Commit | checkbatch | Zastavice |
|---|---|---|---|---|
| C01 | 317 | `a991328` | 0 težav | 26 |
| C02 | 252 | `bbb7939` | 0 težav | 13 |
| C03 | 261 | `d94ec0e` | 0 težav | 21 |
| C04 | 325 | `fa5d131` | 0 težav | 11 |
| C05 | 301 | `970a1d1` | 0 težav | 16 |
| C06 | 283 | `c65acec` | 0 težav | 21 |
| C07 | 263 | `a462211` | 0 težav | 17 |
| C08 | 307 | `7db11f3` | 0 težav | 20 |
| C09 | 126 | `f98b100` | 0 težav | 8 |

- Usklajevanje med serijami pred gradnjo: »hitri kontrolniki« sredi stavka z malo začetnico (C09), »Preklop profilov« (C09 po C08), »Vrnitev v središče« (C02 po C04), enotno sporočilo o odstranitvi (C05 po C04), `calendarTimeRange` = »od {start} do {end}«.
- Preverjanje: check.py 6222 sporočil 0 težav; verify.py 0 napak, 39 opozoril (… proti ., okrajšave, imena); `catalog.py validate` izhod 0; `validate --base-ref dcc0aac… --head-ref HEAD`: `sl: new language; 0 missing; 0 source changes need review`; `pytest tests`: 118 uspešnih. Spremenjene glede na upstream/main: samo `translations/sl/*` (217 datotek).
- Novi izrazi: glosar razdelka 19 in 20. Odprto za pregled uporabnika: zastavice N v `flags.tsv` in `sl-review.xlsx`.
- 2026-12-21: `sl` (f98b100), `sl-notes` in `sl-review` (3688cc6) potisnjene; opis PR #1 posodobljen (6222 sporočil, 327 zastavic). `main` v forku previt na upstream/main `dcc0aac`; PR #1: 217 datotek, 28 commitov.

## Faza 6: zunanji pregled (2026-12-21)
- Vhod: `review/315f13aa-Kiosk_Satellite_predaja_SL.md` (629 popravkov A, 73 predlogov B) in `review/81da3d42-povzetek…md` (22 zapisov, 16 podvojenih, 6 dodanih med predloge).
- Odločitve uporabnika: glosar razdelek 21 (G1 do G18); predlogi po priporočilih (49 sprejetih, 10 zavrnjenih; seznam v `review/odlocitve_data.json`); vseh 629 popravkov sprejetih.
- Vneseno 696 sprememb + 32 globalnih (G1, G2, G3); `settingAllowMixedContentDescription` preoblikovan, ker »https://.« podre preverjanje URL-jev; FOV označen kot enak angleščini.
- Commit `f69d796` na `sl`. check.py 0 težav, verify.py 0 napak, `catalog.py validate` izhod 0, base-ref: `sl: new language; 0 missing; 0 source changes need review`, pytest 118 uspešnih.
- 2026-12-21: `issue.md` posodobljen na 217 datotek, 6222 sporočil, revizija `3ef17f3`, 76 preoblikovanih sporočil (okoli 75); uporabnik ga odpre sam.
- 2026-12-21: uporabnik odprl upstream issue https://github.com/jxlarrea/kiosk-satellite-localization/issues/24 (še brez odgovora).
- 2026-12-22: upstream +9 commitov (`fc57f69b`): 39 novih in 1 spremenjeno sporočilo prevedeno (serija D01, Compass potegi, kartici Ventilator in Alarmi, nastavitve pojavnega okna); 6261/6261; `sl` in `main` v forku posodobljena; issue #24 še brez odgovora.
- 2026-12-22 (2.): vzdrževalec je issue #24 odobril in zaprl (»go ahead and open the PR«; preoblikovanje množinskih sporočil sprejeto, naprave bo preizkusil sam). Upstream `e81ec06`: +6 sporočil (serija D02, gumb za vrnitev), odstranjenih 8 (potegi z roko pred kamero, launcherPermissionsSearch); 6259/6259; `sl` = `5b5455c`. Naslednji korak: lastnik odpre upstream PR iz vednolacni:sl.
