# Povzetek dosedanjega pregleda slovenskega prevoda Kiosk Satellite

## 1. Navodilo za nadaljevanje v novem pogovoru (kopiraj skupaj s prilogami)
> Nadaljuj pregled slovenskega prevoda aplikacije Kiosk Satellite na podlagi spodnjega povzetka ter priloženih datotek (`glosar.md`, `NAVODILA_ZA_PREGLED.md` in `del_NN_od_13.csv`).
> Tehnični pregled vseh 6.222 sporočil ter vsebinski pregled vseh 327 označenih sporočil iz `prevodi_sl_zastavice.csv` sta že opravljena.
> Zdaj prosim nadaljuj z ročnim jezikovnim in slovničnim pregledom preostalih 5.895 neoznačenih sporočil po delih (`del_01_od_13.csv` do `del_13_od_13.csv`), s posebnim poudarkom na:
> - ednini, dvojini in množini (tudi pri fiksnih številih),
> - doslednem upoštevanju `glosar.md` (zlasti D1–D16 in razdelkov 16, 17, 19, 20),
> - nesklanjanju imen izdelkov po D1,
> - ohranjanju placeholderjev v imenovalniku.
> Za vsak del vrni CSV z glavo `datoteka,kljuc,popravek,razlog`. Če česa ne veš z gotovostjo (kontekst, pomen, uradni prevod zunanjih aplikacij), to jasno izpostavi.

---

## 2. Obseg že opravljenega pregleda
- Prebrana sta bila `glosar.md` in `NAVODILA_ZA_PREGLED.md`.
- Opravljen je bil **avtomatski tehnični pregled vseh 6.222 sporočil** (`prevodi_sl_vse.csv`, 217 datotek v 13 delih).
- Opravljen je bil **vsebinski in slovnični pregled vseh 327 označenih sporočil** iz `prevodi_sl_zastavice.csv` (`drugo`: 108, `negotovo`: 101, `preoblikovano zaradi števila`: 76, `placeholder v sklonu`: 42) ter 6 neoznačenih primerov s številskimi placeholderji pred besedami.
- **Še ni opravljeno:** poln ročni jezikovni pregled preostalih 5.895 neoznačenih vrstic.

---

## 3. Rezultati tehničnega pregleda (vseh 6.222 sporočil)
- **Brez podvojenih ključev** `(datoteka, kljuc)` in **brez praznih slovenskih prevodov** (9 vrstic, ki se v nekaterih pregledovalnikih kažejo kot prazne v angleščini, vsebuje dobesedni niz `"None"` → `"Brez"`).
- **0 napak** pri: ujemanju placeholderjev, ravnih narekovajih `"`, neenakih `»`/`«`, treh pikah `...`, presledku pred `…`, prepovedanih pomišljajih (`–` in `—`), vezajih ` - `, nedeljivih presledkih (`U+00A0`), dvojnih ali odvečnih robnih presledkih, številu prelomov vrstic `\n`, presledkih pred `%`, `°C` in časovnimi enotami (`s`, `min`, `h`), spremenjenih URL-jih, angleških kraticah (`e.g.`, `i.e.`, `etc.`) ter začetnicah in pikah v `android_service`.
- **1 upravičena izjema brez presledka pri enoti:** `settings_navigation` / `nativeDashboardsCodeBadMediaQuery` vsebuje `(min-width: 768px)` (sintaksa CSS).
- **1 pripeta končnica za placeholderjem:** `player_controls` / `mediaAudioBitDepth` (`{bits}-bit` → `{bits}-bitno`) — preveriti spol samostalnika v vmesniku.
- **28 nizov, enakih angleščini** (vsi z zastavico `drugo`): mednarodni izrazi/enote/planeti (`Alarm`, `Radio`, `Album`, `Hi-Res`, `-80 dBm`, `-85 dBm`, `Video`, `Lava`, `Ocean`, `Neon`, `Kiosk`, `Markdown`, `100 Hz`–`10 kHz`, `48 kHz stereo`, `Mars`, `Jupiter`, `Saturn`, `Model`) in imena funkcij/orodij (`Recognition`, `Trimming`, `Wake Word Aligner`, `Isolation`, `Google Search`).

---

## 4. Ednina, dvojina in množina (ključne ugotovitve)

### Pravilno rešeni primeri:
- `alarms` / `alarmsVoiceHint`: *Potrebna sta načrt ... in pogovorni agent LLM* (dvojina m.)
- `settings_ground_control` / `settingVisionMatchPresenceSensorsDescription`: *doda senzorja »Presence« in »Looking at the kiosk«* (dvojina)
- `settings_device_configuration` / `deviceRestoreStorageHelp`: *dve napravi ne smeta uporabljati* (dvojina)
- `settings_search_extras` / `searchMasterVolume`: *sledita drsnika* (dvojina)
- `gesture_trigger_editor` / `gestureButtonDefaults`: *gumba za glasnost pa spreminjata* (dvojina)
- `remote_overview_controls` / `overviewBatterySaverWarnBoth`: *sta omogočeni možnosti* (dvojina ž. — glej vsebinsko opozorilo v razdelku 7!)
- `settings_screensaver_widget_editor` / `screensaverOverlayClockNote`: *pri ohranjevalnikih zaslona »Digitalna ura« in »Pretoki kamer«* (mestnik dvojine)
- `settings_home_assistant_optimizations` / `haFiltered`: *{percent} % posodobitev* (rodilnik množine za procent števnih elementov)

### Tvegana mesta:
- **Edninski ključi s `{count}`** (veljavni samo, če koda zagotovo vstavi izključno `1`):
  - `gesture_descriptions` / `gestureDescribeOneFinger`: `Pokaži {count} prst` *(brez zastavice)*
  - `settings_camera_status` / `cameraViewer`: `{count} povezan gledalec. Dejanski video: {resolution}.` *(brez zastavice)*
  - `settings_camera_streams_sources` / `cameraStreamsOneUnusedCamera`: `{count} kamera ni v nobenem pogledu.` *(brez zastavice)*
  - `settings_camera_streams_views` / `cameraStreamsOneCamera`: `{count} kamera` *(`negotovo`)*
  - `settings_screensaver_media_camera` / `screensaverMediaOneCamera`: `{count} kamera` *(`negotovo`)*
- `settings_esphome_bluetooth_status` / `esphomeNearbyCount`: `prvih {count}` ne deluje za `1`–`4` (popravek v CSV).
- `gesture_hand_tester` / `gestureHandsCount`: *»Rok v kadru: {count}, upošteva se večja.«* — preveriti, ali je `count = 1` sploh mogoč.

---

## 5. Že najdeni popravki in predlogi (CSV)

```csv
datoteka,kljuc,popravek,razlog
settings_esphome_bluetooth_status,esphomeNearbyCount,Prikazano od začetka: {count} od {total}.,ednina/dvojina/množina: »prvih {count}« ne deluje za 1 do 4
users,settingUsersAllowManualSwitchDesc,"Na tem kiosku prikaže izbirnik profilov v Hitrih kontrolnikih in v glavah pogledov za vloge, ki imajo omogočeno dovoljenje »Preklop profilov«.",spol in glosar (C09): neujemanje »omogočeno »Preklop«« ter velika začetnica »Hitri kontrolniki«
remote_connection,remoteConnectionLost,"Povezava z napravo {name} je bila prekinjena. Prikaz te strani se bo samodejno nadaljeval, ko bo povezava znova vzpostavljena.",nenaravno: »stran se nadaljuje«
setup_restore,setupFinishOnDeviceHelp,"Konfiguracija je uvožena. Odgovorite na pozive za dovoljenja na zaslonu tablice; postopek na tej strani se samodejno nadaljuje, ko se naloži nadzorna plošča.",nenaravno: »stran se nadaljuje«
plugins_general,pluginUninstallName,Ali želite odstraniti vtičnik {name}?,PREDLOG: po glosarju (B14) je »Odmesti« za aplikacije Android; za vtičnik raje »odstraniti«
plugins_general,pluginUninstallNameDetail,Odstrani vtičnik {name},PREDLOG: po glosarju (B14) je »Odmesti« za aplikacije Android; za vtičnik raje »Odstrani«
settings_camera_streaming,cameraRejectedCount,"Izključene velikosti kamere: {count} (kodirnik jih pri teh nastavitvah ne more uporabiti).",PREDLOG: preglednejši vrstni red (dvopičje ni ločeno od števila)
settings_device_updates,updateUploadSpace,"Premalo prostora: datoteka APK je velika {size} MB, namestitev potrebuje približno {required} MB, prostega prostora v napravi pa je {free} MB.",PREDLOG: naravnejše od »ima {size} MB«
settings_device_updates,updateDownloadStalled,Prenos se je ustavil: že {seconds} s ni prispelo nobenih podatkov.,PREDLOG: naravnejše (pravilno za vsa števila)
intercom_calls,intercomRangFor,Zvonilo je {seconds} s.,PREDLOG: ohrani preteklik izvirnika (»Rang«) in deluje za vsa števila
voice_match_enrollment,voiceMatchEnrollDoneDetail,Dodano: {seconds} s govora.,PREDLOG: naravnejše in slovnično brezhibno za vsa števila
settings_home_assistant_optimizations,haFiltered,"V zadnji minuti filtrirano: {percent} % posodobitev ({dropped} od {total}).",PREDLOG: naravnejši besedni red
remote_connection,remoteUpdatedHelp,"Na napravi zdaj deluje različica {version}{build}. Ta stran pripada prejšnji različici in se bo znova naložila čez {seconds} s.",PREDLOG: »na napravi« in glosarski izraz »Deluje« namesto »V napravi teče«
fleet_status,fleetNameStopsPushingSettingsHereEverythingStaysAsIt,"Kiosk {name} preneha pošiljati nastavitve na to napravo. Vse ostane, kot je zdaj.",PREDLOG: naravnejše od »sem«
fleet_status,fleetNameLeadsTheseSettingsAChangeHereIsReplaced,"Kiosk {name} vodi te nastavitve. Sprememba na tej napravi bo ob naslednji sinhronizaciji nadomeščena.",PREDLOG: naravnejše od »tukaj«
plugins_actions,pluginAddsAButtonToTheKioskEsphomeDeviceRequires,Doda gumb napravi ESPHome tega kioska. Zahteva ESPHome in izvorne entitete.,PREDLOG: jasnejši besedni red
settings_voice_satellite_voice_match,settingVoiceMatchIsolationDescription,"Odstranjeni so tudi drugi glasovi, ki govorijo čez besede osebe, ki je izgovorila aktivacijsko besedo. Ko ta oseba preneha govoriti, ukaz počaka, da se odstranjevanje konča. Zahteva vklopljeno funkcijo Isolation v strežniku Ground Control.",PREDLOG: »Zahteva« namesto »Potrebuje«
settings_search_extras,searchHaProxy,Do sistema Home Assistant s povezavo HTTP dostopajte prek varnega posrednika v aplikaciji.,PREDLOG: naravnejše od »na navadnem HTTP«
voice_results,voiceFinancialOpen,Odprtje: {value},PREDLOG: v standardni slovenščini je »Odprtje« ustreznejše od »Otvoritev«
settings_screensaver_widget_editor,screensaverOverlayClockNote,Skrito v načinih ohranjevalnika zaslona »Digitalna ura« in »Pretoki kamer«.,PREDLOG: natančneje ustreza izvirniku »screensaver modes«
settings_voice_satellite_general,voiceHaSelectsReloadHint,"Home Assistant ni naložil izbir za pomočnika in aktivacijsko besedo. Pod Nastavitve → Naprave in storitve znova naložite vnos ESPHome tega kioska. Pomaga tudi vnovični zagon sistema Home Assistant.",PREDLOG: po D13 in razdelku 17 puščica → v potih HA (izvirnik ima vejico)
gesture_hand_tester,gestureHandsCount,"Rok v kadru: {count}; upošteva se večja.",PREDLOG: podpičje namesto vejice loči dve neodvisni povedi (preveriti za count = 1)
```

---

## 6. Globalna opažanja za poenotenje
- **GLOBALNO:** `odmesti / Odmesti` (pri vtičnikih, ne aplikacijah Android) → `odstrani / Odstrani`, skladno z opombo B14.
- **GLOBALNO:** `zaslonska osvetlitev` vs. `zaslonska luč` (oboje za *screen light*) → poenotiti na en izraz.
- **GLOBALNO:** `>` vs. `→` v potih menijev (`screensaverWeatherMoodSelectEntity`, `groundControlTagVision` imata `>`, razdelek 17 in `settingHaTokenDescription` pa `→`) → poenotiti na `→`.
- **GLOBALNO:** `vnovični zagon` vs. `ponovni zagon` / `Znova zaženi` → poenotiti rabo.
- **GLOBALNO (preveriti):** `Hitri kontrolniki` — po C09 z veliko začetnico tudi v sklonih (*v Hitrih kontrolnikih*).

---

## 7. Odprta vprašanja in negotovosti
1. **Možna pomenska napaka (`remote_overview_controls` / `overviewBatterySaverWarnBoth`):** opomba prevajalca pravi, da pri `Wi-Fi lock and CPU wake lock are enabled in Battery Saver Mode` dejansko gre za *sprostitev* zaklepov, ne za držanje. Nujno preveriti obnašanje stikal v kodi.
2. **Nasprotje med virom in glosarjem (`settings_ground_control` / `groundControlTagVision`):** opis naj bi zahteval angleški `Face Recognition`, glosar pa uporablja *prepoznavanje obraza*.
3. **Notranja neskladja v `glosar.md`:**
   - `Switch profiles`: *preklopi profil* (razdelek 19) vs. *Preklop profilov* (C08).
   - `recognition card`: *kartica prepoznavanja* (C03) vs. *kartica prepoznave* (C08).
   - `pill`: *značka* (D16) vs. *Kapsula* za kartico *Pill* (C04).
   - `D1` in `Ground Control`: razdelek 19 brez občnega imena (*povezava z Ground Control*) vs. C07 z občnim imenom (*v strežniku Ground Control*).
   - `focused`: *Calendar focused* → *Koledar v ospredju* vs. *To-do focused* → *Osebna opravila*.
4. **Neznan kontekst / vrednosti placeholderjev:**
   - `fleet_profiles` / `fleetBlackScreens` (*Črni zasloni*)
   - `fleet_profiles` / `fleetSyncToName` (*s kioskom {name}* — je `{name}` vedno kiosk?)
   - `fleet_status` / `fleetWithTheNames`, `fleetCouldNotInstallNameReason`, `fleetReinstallNameOnThisKioskToSyncIt` (je `{name}` vtičnik?)
   - `fleet_status` / `fleetSyncedTime` in `remote_overview_screen` / `overviewTaken` (sta `{time}`/`{age}` relativna časa?)
   - `settings_device_shizuku` / `deviceShizukuTestOk` (je `{access}` angleški izraz `root`/`shell`?)
   - `gesture_descriptions` / `gestureGoTo` (je `{value}` vedno pogled?)
   - `settings_calendar` / `settingCalendarFaceFocusDescription` (*stolpec* za *lane*)
5. **Oblika zapisa v aplikaciji:** `0,05` v `settingMicGainDbDescription` in `LLLL-MM-DD` v `screensaverMediaDateFormat`.
6. **Uradni izrazi zunanjih aplikacij (D13):** preveriti dejanske slovenske menije v Home Assistantu (`Cover`, `Tile`, `Glance`, *Nastavitve energije*, `Suspend background connections`), Androidu (`Always show time and info`), Music Assistantu (`Reconfigure Player`) in Ground Control (*Kiosks*).
7. **Slogovne presoje brez enoznačnega odgovora:** `FOV` → `VP`, `ed`/`conf` → `razd.`/`zaup.`, `Household` kot vloga → *Gospodinjstvo* (alt. *Član gospodinjstva*), `asset` → *sredstvo*, `follow-up` → *nadaljevanje pogovora*, `ingress` (nepreveden), `Cyan` → *Cian*, astronomska imena (*meglica Gredelj*, *Jasli*, *47 Tukana*).