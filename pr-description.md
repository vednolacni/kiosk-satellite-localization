<!-- Title: Add Slovenian (sl) translation -->
<!-- Fill in the three places marked TODO before submitting, then delete this comment. -->

Closes #24

## Translation

- Language tag: `sl`
- English source revision (sync with current `main` before requesting review): `3ef17f35af37763917a1e58bd10cf6fec3766600` (repository `main` at `dcc0aac`)
- Screens or messages changed: new language, the complete catalog (217 files, 6,222 messages). Only `translations/sl/*_sl.arb` is added; nothing in `source/`, `metadata/`, `.github/` or `CREDITS.md`.
- Fluency and regional variant: native Slovenian speaker; standard Slovenian, no regional variant.
- Other people who contributed wording, if any: none.
- AI or machine translation assistance, if used (product, account type, terms link and scope): Claude by Anthropic, used through Claude Code. Account type: TODO (e.g. Claude Pro / Max / Team). Terms: TODO (consumer accounts: https://www.anthropic.com/legal/consumer-terms; Team or Enterprise: https://www.anthropic.com/legal/commercial-terms). Scope: Claude drafted the translations from the English source, its context notes and a Slovenian glossary that I approved, and ran a second review pass. I made the terminology decisions and reviewed every message for meaning, grammar and consistency.
- Optional training and content sharing disabled before use (or disclose earlier use): yes, the option to use my chats to improve Claude was turned off before any project material was used.

## Validation

- Validation result (new languages must cover the complete current catalog):
  - `python3 tools/catalog.py validate`: passes (exit 0).
  - `python3 tools/catalog.py validate --base-ref <main> --head-ref <this branch>`: `sl: new language; 0 missing; 0 source changes need review`.
  - `python3 -m pytest tests`: 118 passed.
  - Extra checks of my own: placeholders, URLs, line breaks, Slovenian quotation marks »…«, single-character ellipsis, no en or em dashes, spaces before % and units.
- Screens checked in the app, if any: none yet.
- Wording or layout that needs reviewer input:
  - **Plural forms** (see #24): ICU plurals are not supported, so the 76 messages whose grammar depends on a number are rephrased to read correctly for any number, e.g. `{count} views` → »Pogledi: {count}«, `{count} min ago` → »pred {count} min«. All of them are listed below.
  - Product and feature names stay in English and are not declined: Home Assistant, Kiosk Satellite, Voice Satellite, ESPHome, Ground Control, Voice Match, Vision Match, Compass, Music Assistant, Immich, Sonos and others. Case is carried by a common noun before them (»v sistemu Home Assistant«).
  - Some Slovenian labels are longer than the English ones (for example »Način varčevanja z baterijo« for Battery Saver Mode). I'm happy to shorten any that don't fit.

<details><summary>Messages rephrased because of plural forms (76)</summary>

| File | Key | English | Slovenian |
|---|---|---|---|
| `alarms` | `alarmsEaseHint` | Grows to the alarm volume over {seconds} seconds. | V {seconds} s naraste do glasnosti alarma. |
| `alarms` | `alarmsSunriseHint` | The screen brightens over {minutes} minutes before it rings. | Zaslon se pred zvonjenjem postopno posvetli v {minutes} min. |
| `calendar` | `calendarMore` | +{count} more | Še {count} |
| `calendar` | `calendarWidgetTodoToday` | {count} to do today | Opravila za danes: {count} |
| `camera_view_status` | `cameraViewerConnectionRetry` | Connection failed. Retrying in {seconds}s | Povezava ni uspela. Nov poskus čez {seconds} s |
| `camera_view_status` | `cameraViewerHaRetry` | Cannot reach Home Assistant. Retrying in {seconds}s | Home Assistant ni dosegljiv. Nov poskus čez {seconds} s |
| `camera_view_status` | `cameraViewerLoginRetry` | The camera server rejected the login. Retrying in {seconds}s | Strežnik kamer je zavrnil prijavo. Nov poskus čez {seconds} s |
| `camera_view_status` | `cameraViewerMissingRetry` | Stream not found on the camera server. Retrying in {seconds}s | Pretoka ni na strežniku kamer. Nov poskus čez {seconds} s |
| `camera_view_status` | `cameraViewerServerRetry` | Cannot reach the camera server. Retrying in {seconds}s | Strežnik kamer ni dosegljiv. Nov poskus čez {seconds} s |
| `camera_view_status` | `cameraViewerStartDelayedRetry` | The camera server could not start this stream. Retrying in {seconds}s | Strežnik kamer ni mogel zagnati tega pretoka. Nov poskus čez {seconds} s |
| `dashboard_picker` | `dashboardPickerPageCount` | {count} pages | Strani: {count} |
| `dashboard_picker` | `dashboardPickerSelected` | {count} selected | Izbrano: {count} |
| `dashboard_picker` | `dashboardPickerViewCount` | {count} views | Pogledi: {count} |
| `entity_picker` | `entityPickerShowing` | Showing {count} of {max} | Prikazano {count} od {max} |
| `esphome_entity_picker` | `esphomeExcludedCount` | {count} excluded | Izključeno: {count} |
| `file_manager` | `filesUploadedCount` | {count} files uploaded | Naložene datoteke: {count} |
| `fleet_profiles` | `fleetCountSettingsLeftOut` | {count} settings left out | Izpuščene nastavitve: {count} |
| `fleet_status` | `fleetCountDaysAgo` | {count} days ago | pred {count} d |
| `fleet_status` | `fleetCountHAgo` | {count} h ago | pred {count} h |
| `fleet_status` | `fleetCountMinAgo` | {count} min ago | pred {count} min |
| `gesture_descriptions` | `gestureDescribeClaps` | {count} claps | Ploski: {count} |
| `gesture_descriptions` | `gestureDescribeCornerHold` | Hold the {corner} corner for {seconds}s | Pridržanje v kotu {corner}: {seconds} s |
| `gesture_descriptions` | `gestureDescribeCornerTaps` | {count} taps in the {corner} corner | Dotiki v kotu {corner}: {count} |
| `gesture_descriptions` | `gestureDescribeFingerDouble` | {count}-finger double tap | Dvojni dotik · število prstov: {count} |
| `gesture_descriptions` | `gestureDescribeFingerHold` | {count}-finger hold for {seconds}s | Pridržanje · število prstov: {count} · trajanje: {seconds} s |
| `gesture_descriptions` | `gestureDescribeFingerTap` | {count}-finger tap | Dotik · število prstov: {count} |
| `gesture_descriptions` | `gestureDescribeFingers` | Show {count} fingers | Pokaži prste: {count} |
| `gesture_hand_tester` | `gestureHandsCount` | {count} hands in view, reading the larger one. | Število rok v kadru: {count}. Upošteva se večja roka. |
| `intercom_calls` | `intercomAnnouncingMany` | Announcing to {count} kiosks | Razglas za kioske: {count} |
| `intercom_calls` | `intercomAnswersIn` | Answers in {seconds} s | Samodejni sprejem čez {seconds} s |
| `intercom_calls` | `intercomManyReady` | {count} kiosks are ready. | Pripravljeni kioski: {count}. |
| `intercom_calls` | `intercomRangFor` | Rang for {seconds} seconds. | Zvonilo je {seconds} s. |
| `logs_general` | `logsEntries` | {count} entries | Vnosi: {count} |
| `music_library` | `libraryTrackCount` | {count} tracks | Skladbe: {count} |
| `remote_connection` | `remoteUpdatedHelp` | The device is now running version {version}{build}. This page belongs to the previous version and will reload in {seconds} s. | Na napravi zdaj deluje različica {version}{build}. Ta stran pripada prejšnji različici in se bo znova naložila čez {seconds} s. |
| `remote_overview_attention` | `overviewOutdatedMany` | {count} followers run another release | Sledilci z drugo izdajo: {count} |
| `remote_overview_health` | `overviewFilterDisabled` | Filtering disabled, view uses {count} entities | Filtriranje je onemogočeno, entitete v pogledu: {count} |
| `remote_overview_health` | `overviewRunningMany` | Running - {count} features | Deluje (funkcije: {count}) |
| `remote_overview_health` | `overviewWatchingMany` | Watching {count} entities | Spremljane entitete: {count} |
| `settings_camera_snapshot` | `cameraDaysAgo` | {count} days ago | pred {count} d |
| `settings_camera_snapshot` | `cameraHoursAgo` | {count} hours ago | pred {count} h |
| `settings_camera_snapshot` | `cameraMinutesAgo` | {count} minutes ago | pred {count} min |
| `settings_camera_snapshot` | `cameraSecondsAgo` | {count} seconds ago | pred {count} s |
| `settings_camera_status` | `cameraViewers` | {count} connected viewers. Actual video: {resolution}. | Povezani gledalci: {count}. Dejanska ločljivost videa: {resolution}. |
| `settings_camera_streaming` | `cameraRejectedCount` | {count} camera sizes are excluded because the encoder cannot use them at these settings. | Število izključenih ločljivosti kamere, ki jih kodirnik pri teh nastavitvah ne podpira: {count}. |
| `settings_camera_streams_imports` | `cameraStreamsImportCounts` | {added} added, {missing} missing. | Dodane kamere: {added}. Manjkajoče kamere: {missing}. |
| `settings_camera_streams_sources` | `cameraStreamsManyUnusedCameras` | {count} cameras are not in any view. | Kamere, ki niso v nobenem pogledu: {count}. |
| `settings_camera_streams_views` | `cameraStreamsManyCameras` | {count} Cameras | Kamere: {count} |
| `settings_device_configuration` | `deviceAppliedReload` | Applied {count} settings. The page may reload. | Uporabljene nastavitve: {count}. Stran se bo morda znova naložila. |
| `settings_device_configuration` | `deviceAppliedSettings` | Applied {count} settings. | Uporabljene nastavitve: {count}. |
| `settings_device_updates` | `updateDownloadStalled` | The download stalled: no data arrived for {seconds} seconds. | Prenos se je ustavil. Čas brez prejetih podatkov: {seconds} s. |
| `settings_device_updates` | `updateUploadSpace` | Not enough free space: the APK is {size} MB and the install needs about {required} MB, but the device has {free} MB free. | Premalo prostora: datoteka APK je velika {size} MB, namestitev potrebuje približno {required} MB, prostega prostora v napravi pa je {free} MB. |
| `settings_esphome_bluetooth_status` | `esphomeHoursAgo` | {count} h ago | pred {count} h |
| `settings_esphome_bluetooth_status` | `esphomeMinutesAgo` | {count} min ago | pred {count} min |
| `settings_esphome_bluetooth_status` | `esphomeNearbyCount` | Showing the first {count} of {total}. | Prikazano od začetka seznama: {count} od {total}. |
| `settings_esphome_bluetooth_status` | `esphomeSecondsAgo` | {count}s ago | pred {count} s |
| `settings_esphome_bluetooth_status` | `esphomeSlots` | Up to {count} devices can be connected at once through this proxy. Home Assistant routes further devices through other proxies. | Največje število sočasno povezanih naprav prek tega posrednika: {count}. Home Assistant povezave z dodatnimi napravami usmeri prek drugih posrednikov. |
| `settings_home_assistant_optimizations` | `haFiltered` | Filtered {percent}% of updates in the last minute ({dropped} of {total}). | Delež filtriranih posodobitev v zadnji minuti: {percent} % ({dropped} od {total}). |
| `settings_home_assistant_optimizations` | `haThreshold` | This view uses {count} entities, which crosses the filtering threshold. Filtering is disabled. | Število entitet v tem pogledu ({count}) presega prag za filtriranje. Filtriranje je onemogočeno. |
| `settings_home_assistant_optimizations` | `haWatching` | Watching {count} entities on this view. | Spremljane entitete v tem pogledu: {count}. |
| `settings_screensaver_clock` | `screensaverMaxCharacters` | Use at most {count} characters | Največje dovoljeno število znakov: {count} |
| `settings_screensaver_immich_source` | `screensaverMediaCached` | {count} cached, {size} | Predpomnjeno: {count}, {size} |
| `settings_screensaver_immich_source` | `screensaverMediaItems` | {count} items | Elementi: {count} |
| `settings_screensaver_media_camera` | `screensaverMediaCameras` | {count} cameras | Kamere: {count} |
| `settings_screensaver_media_gallery` | `screensaverMediaSelected` | {count} selected | Izbrano: {count} |
| `settings_screensaver_person_detection` | `screensaverDetectionHoursAgo` | {count} h ago | pred {count} h |
| `settings_screensaver_person_detection` | `screensaverDetectionMinutesAgo` | {count} min ago | pred {count} min |
| `settings_screensaver_person_detection` | `screensaverDetectionSecondsAgo` | {count}s ago | pred {count} s |
| `setup_navigation` | `setupStepProgress` | Step {current} of {total} | Korak {current} od {total} |
| `setup_voice_satellite` | `setupCustomizeRecommended` | Customize individual settings ({enabled} of {total} enabled) | Prilagodi posamezne nastavitve (omogočeno: {enabled} od {total}) |
| `todo` | `todoClearCompletedConfirm` | Remove {count} completed items? | Ali želite odstraniti dokončana opravila ({count})? |
| `todo` | `todoOpenCount` | {count} open | Neopravljeno: {count} |
| `todo` | `todoOpenLabel` | open | neopravljeno |
| `todo` | `todoOverdueShort` | {count} overdue | Zapadlo: {count} |
| `todo` | `todoToDoCount` | {count} to do | Opravila: {count} |
| `voice_match_enrollment` | `voiceMatchEnrollDoneDetail` | {seconds} s of speech added. | Trajanje dodanega govora: {seconds} s. |

</details>

## Font compatibility

See the [font review guide](https://github.com/jxlarrea/kiosk-satellite-localization/blob/main/docs/TRANSLATING.md#check-font-compatibility). Untested translations are welcome. New languages need a rendering review before shipping.

- Device rendering: not yet tested
- Remote admin rendering: not yet tested
- KS version, device model and Android version, if tested: n/a
- Remote browser and operating system, if tested: n/a
- Affected text, screens and screenshots, if there is a problem: n/a
- Earlier rendering review or related issue, if applicable: #24
- Suggested font, if needed: none expected; Slovenian uses the Latin script with č, š and ž (plus ć and đ in some names).

## Public credit

- Preferred name or pseudonym: TODO
- GitHub profile link, optional: https://github.com/vednolacni

## Before review

- [x] I read the contributor rulebook and can grant the required exclusive rights.
- [x] I preserved message IDs, placeholders and technical values.
- [x] I reviewed every changed translation for meaning and grammar.

