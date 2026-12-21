# Kiosk Satellite | Predaja slovenskih prevodov

**629 popravkov** je v razdelku A. **73 dodatnih predlogov** je v razdelku B skupaj z angleškimi izvirniki in dosedanjimi slovenskimi prevodi. Pri preostalih 5.520 sporočilih iz pregledanega kataloga ni sprememb.

## Navodilo za nadaljevanje v drugem klepetu

Nadaljuj pregled slovenskega vmesnika Kiosk Satellite za Android in Home Assistant. Posebej preveri ednino, dvojino, množino in sklon. Če imaš dostop do projekta ali izvornega kataloga in je naloga vnos sprememb, uporabi popravke iz razdelka A pri ustreznih ključih. Kjer se je pomen izvirnika medtem spremenil, spremembo izpostavi za pregled. Predloge iz razdelka B obravnavaj ločeno in navedi, katere podpira dejanski kontekst.

Če imaš samo ta dokument, lahko iz razdelka A pripraviš CSV s stolpci `datoteka,kljuc,popravek,razlog` in presodiš predloge iz razdelka B. Za preverjanje prikaza ali popravke v sami aplikaciji so potrebne ustrezne datoteke projekta. Na koncu navedi opravljene spremembe, odprta vprašanja in rezultate preverjanja.

### Kako brati zapise

- Sporočilo poišči po paru `datoteka` in `kljuc`. Imeni sta enaki kot v pregledanem katalogu.
- Stolpec `popravek` vsebuje celotno novo besedilo. Stolpec `razlog` je namenjen le pregledu.
- Oznaka `PREDLOG:` pomeni, da je sprememba odvisna od prikaza, konteksta ali terminološke odločitve.
- Zaporedje `\n` v celici predstavlja en prelom vrstice. Pri pripravi CSV ga pretvori v dejanski prelom znotraj polja. Pri zapisu v JSON uporabi običajno ubežno zaporedje za prelom vrstice.
- Ohrani vse spremenljivke, tudi ponovitve, imena ključev, tehnične ukaze, URL-je in število prelomov vrstic. Ne dodajaj oblik ICU za množino.

### Jezikovna pravila

- Za gumbe uporabi velelnik ednine ali samostalnik. Uporabnika v navodilih vikaj. Delovanje nastavitev opiši v tretji osebi.
- Pri znanem številu uporabi ustrezen sklon in število, na primer »1 pogled«, »2 pogleda«, »3 pogledi«, »5 pogledov« in »z dvema pogledoma«. Pri spremenljivem številu so varne oblike »Pogledi: {count}«, »Izbrano: {count}« in »pred {count} min«.
- Imen izdelkov in spremenljivk ne sklanjaj. Sklon naj nosi občno ime, na primer »v sistemu Home Assistant«, »z integracijo Voice Satellite« in »na kiosku {name}«. Ime Android se sklanja.
- Uporabi narekovaje »…«, en znak za tri pike in navaden presledek pred enotami ter odstotki, na primer »Nalaganje …«, »5 s« in »10 %«. Razpone zapiši z besedo »do«.
- Upoštevaj razliko med oddaljenim skrbništvom in oddaljenim upravljanjem, med načinom zadržanja in načinom zaklepa ter med zaznavanjem in prepoznavanjem obraza. Ustaljeni izrazi so »nadzorna plošča«, »ohranjevalnik zaslona«, »aktivacijska beseda«, »meni kioska«, »Hitri kontrolniki«, »kretnja« in »vtičnik«.

## Kaj je še treba preveriti

Pregled je zajel 6.222 sporočil, od tega 327 prvotno označenih. Preizkušena so bila besedila s številskimi vrednostmi. Izbira ključev v aplikaciji in videz elementov na zaslonu ostajata nepreverjena.

### Pet parov ključev za preverjanje v aplikaciji

Vsak par ima v angleškem katalogu ločeno obliko za eno enoto. Ednina je v prevodu ohranjena. Pri preizkusu besedil je bila uporabljena predpostavka, da aplikacija za vrednost 1 izbere levi ključ, za druge vrednosti pa desnega. Iz priloženih datotek ni mogoče preveriti dejanskega preklopa.

| Del | Ključ za 1 | Ključ z nevtralnim štetjem | Primer pri 2 |
|---|---|---|---|
| 02 | `gestureDescribeOneFinger` | `gestureDescribeFingers` | Pokaži prste (število: 2) |
| 04 | `cameraViewer` | `cameraViewers` | Povezani gledalci: 2. Dejanska ločljivost videa: 1920 × 1080. |
| 04 | `cameraStreamsOneUnusedCamera` | `cameraStreamsManyUnusedCameras` | Kamere, ki niso v nobenem pogledu: 2. |
| 04 | `cameraStreamsOneCamera` | `cameraStreamsManyCameras` | Kamere: 2 |
| 10 | `screensaverMediaOneCamera` | `screensaverMediaCameras` | Kamere: 2 |

Prvi primer prikazuje predlog z izrecno oznako števila prstov. Na ozkem zaslonu je uporabna tudi obstoječa oblika »Pokaži prste: 2«.

### Posebnost na kartici opravil

Pri ključu `todoOpenLabel` je število ločen element. Če stoji napis neposredno za njim, se lahko izpiše »2 neopravljeno«. Če je napis že grafično ločen, lahko ostane »neopravljeno«. Za eno vrstico brez ločila je v predlogih različica »2 · neopravljeno«. V prevodu je le napis z ločilom, brez nove spremenljivke.

Če postavitev dopušča oznako pred vrednostjo, je najjasnejši vzorec obstoječega ključa `todoOpenCount`, na primer **Neopravljeno: 2**. Za izpis v eni slovnični zvezi bi moral vmesnik izbrati ustrezno obliko, denimo »1 neopravljeno opravilo«, »2 neopravljeni opravili«, »3 neopravljena opravila« ali »5 neopravljenih opravil«.

### Druga odprta vprašanja

| Del in ključ | Kaj je ostalo odprto |
|---|---|
| 01 · `fleetBlackScreens`, `fleetSyncToName`, `fleetWithTheNames` | Pri »Črni zasloni« manjka podatek, ali gre za kategorijo ali dejanje. Pri sinhronizaciji ni razvidno, ali je cilj kiosk ali profil in kaj vsebuje seznam imen. |
| 01 · `fleetCouldNotInstallNameReason`, `fleetReinstallNameOnThisKioskToSyncIt` | Ohranjen je izraz »vtičnik« glede na sosednji ključ. Če se ista niza uporabljata tudi za druge vrste namestitev, bo potreben splošnejši izraz. |
| 02 · `gestureRun`, `gestureTriggerAction` | Razširjeni oznaki sta primerni le, če je vrednost ime skripte oziroma avtomatizacije. |
| 03 · `pluginErrorAsset…` | »Datoteka paketa« je jasnejša od »sredstva«, če so vsi obravnavani elementi res datoteke. Zato je šest sprememb med predlogi. |
| 03 · `overviewBatterySaverWarnBoth`, `overviewBatterySaverWarnWifi`, `overviewBatterySaverWarnCpu` | Izvirnik govori o vklopljenih možnostih zaklepa, podrobni opisi pa o sprostitvi zaklepov. Opozorila so ohranila imeni možnosti in posledice iz izvirnika. Pri preverjanju na napravi je pomembno, kaj pomeni vklop posameznega stikala. |
| 06 · `groundControlTagVision` | Kontekst zahteva angleški zapis »Face Recognition«, glosar in naslov `groundControlFaceRecognition` pa uporabljata »Prepoznavanje obraza«. Priporočam slovenski naslov, če gre za isto funkcijo. Angleška različica je samo med predlogi. |
| 06 in 13 · `groundControlRecognitionCards`, `usersVisionSwitchAsk` | Glosar navaja tako »kartica prepoznavanja« kot »kartica prepoznave«. Priporočam prvo, ker se ujema z naslovom razdelka. |
| 07 · `settingLedVoiceLightColorDescription` | Iz povedi ni jasno, ali se med razmišljanjem izmenjujeta barvi ali se spreminja učinek svetlobnega loka. Predlog predvideva menjavanje barv. |
| 07 · `settingSendspinSpeakerPillTitle` | Če element le prikazuje izbrane zvočnike, je »značka« ustrezna. Če neposredno odpira izbirnik, glosar predvideva »gumb za izbiro zvočnika«. |
| 08 · `nativeDashboardsCoverOpenClose` | Ohranjen je glosarski izraz »senčilo«. Če se isti gumb prikazuje tudi za garažna vrata, je vredno preveriti splošnejšo oznako »Odpiranje in zapiranje«. |
| 09 · `settingMicGainDbDescription` | Slovenski zapis je »0,05«. Preveriti je treba le, ali tudi merilnik na zaslonu uporablja decimalno vejico. |
| 12 · `settingVoiceMatchIsolationDescription`, `voiceModelOwwWindow` | Potrditev potrebujeta trenutek nadaljevanja obdelave ukaza in strokovni izraz za vhodno okno modela velikosti 16 x 96. |
| 13 · `todoUpcoming` | Ob besedi »opravila« se pridevnik glasi »prihajajoča«. Predlagam »Prihajajoča opravila«. Če je zavihek preozek, vsebini ustreza tudi »Naslednjih 7 dni«. |
| 13 · `voiceFinancial…` | Daljše oznake, denimo »Najvišja cena« in »Tržna kapitalizacija«, so jasnejše. Pred zamenjavo je treba preveriti širino kartice. |

**Oznake v drugih aplikacijah.** Dejanski napisi se lahko razlikujejo po različici ali jeziku. Preveriti velja predvsem stran »Kioski« v aplikaciji Ground Control, nastavitev za začasno ustavitev povezav v ozadju in ime entitete »Screen« v sistemu Home Assistant, ukaz za ponovno konfiguracijo predvajalnika v vmesniku Music Assistant ter pot do ključev API v aplikaciji Immich. Oznake v samem katalogu, kot so »Brskanje«, »Preklop profilov« in »Počisti dokončana«, so bile primerjane z ustreznimi ključi.

**Drugi izrazi iz glosarja.** Za vlogi `usersRoleHousehold` in `usersRoleRestricted` sta ohranjeni imeni »Gospodinjstvo« in »Omejen dostop«. Za `follow-up` je v kontekstu glasovnega pomočnika ustrezno »nadaljevanje pogovora«. Pri nadzornih ploščah »zasidrana vrstica« opisuje pas kartic ob robu zaslona.

### Poenotenje izrazov

- GLOBALNO: hitri kontrolniki → Hitri kontrolniki, ime funkcije po C09 tudi sredi povedi in v sklonih, na primer »v Hitrih kontrolnikih«.
- GLOBALNO: med izklopljenim zaslonom → ko je zaslon izklopljen, naravnejši opis časa delovanja.
- GLOBALNO: v strežniku → na strežniku, kadar besedilo govori o storitvi ali podatkih na strežniku. Za izvor podatkov uporabite »s strežnika«.
- GLOBALNO: vidljivost → vidnost, samo pri pogojih za prikaz elementa vmesnika. Pri vremenskih podatkih ostane »vidljivost«.

### Obseg pregleda po delih

| Del | Pregledano | Od tega z zastavico | Popravki | Predlogi | Ponavljajoče se težave |
|---|---:|---:|---:|---:|---|
| 01 | 583 | 54 | 23 | 9 | Koledar in flota, vezava imen, dvojina in navodila za dotik. |
| 02 | 598 | 43 | 35 | 9 | Kretnje z več prsti, Hitri kontrolniki in glagoli za predvajanje. |
| 03 | 423 | 23 | 39 | 10 | Datoteke vtičnikov, dovoljenja, oba zaklepa in delovanje alarmov. |
| 04 | 496 | 20 | 68 | 1 | Ločljivosti kamer, število sličic, zajemanje in izklop zaslona. |
| 05 | 464 | 13 | 59 | 2 | Dovoljenja v Androidu, dve sestavini vmesnika, posodobitve in štetje naprav. |
| 06 | 410 | 23 | 48 | 5 | Imena funkcij in strežnikov, zaznavanje obrazov, dvojina pri možnostih. |
| 07 | 615 | 21 | 53 | 7 | Kretnje za izhod, Hitri kontrolniki, predvajalniki in skupine zvočnikov. |
| 08 | 475 | 20 | 33 | 3 | Vidnost kartic, smer pretoka energije, ključi in domene entitet. |
| 09 | 497 | 28 | 47 | 6 | Svetlost in glasnost, Lunine mene, pogoji za izklop zaslona. |
| 10 | 459 | 21 | 43 | 4 | Prikaz dveh fotografij, obrezovanje, dotiki in berljivost podatkov. |
| 11 | 396 | 21 | 51 | 3 | Pripomočki, dvojina gumbov in izbir, glasovne seje in časovniki. |
| 12 | 378 | 15 | 47 | 3 | Aktivacijske besede, prepoznavanje govora, žetoni in poti v nastavitvah. |
| 13 | 428 | 25 | 83 | 11 | Opravila, opisi dovoljenj, Hitri kontrolniki in kretnje za časovnike. |
| **Skupaj** | **6.222** | **327** | **629** | **73** | **Skupaj 702 zapisa** |

## A. Popravki za prenos

V 13 tabelah je skupaj 629 popravkov. Pri vsakem ključu je navedeno celotno nadomestno besedilo.

### A01 · Koledar, alarmi, meni in upravljanje flote

| datoteka | kljuc | popravek | razlog |
|---|---|---|---|
| about_identity | aboutLicenseSummary | Aplikacija Kiosk Satellite je brezplačna za osebno, nekomercialno uporabo. Izdana je pod licenco CC BY-NC-ND 4.0. Aplikacijo lahko uporabljate in delite. Komercialna uporaba aplikacije in razširjanje njenih spremenjenih različic nista dovoljena. Za neodvisne vtičnike velja dodatno dovoljenje iz datoteke PLUGIN-EXCEPTION.md. | dvojina in jasnejša prepoved |
| about_updates | aboutCheckFailed | Preverjanje posodobitev ni uspelo. Ali se lahko naprava poveže s storitvijo GitHub? | glosar D1 in naravnejše vprašanje |
| android_accessibility | androidAccessibilityHelp | Ko kioskni način ali način zaklepa ščiti zaslon, se podokno z obvestili ali zaslon nedavnih aplikacij zapre takoj po odprtju. Aplikacija Kiosk Satellite ne bere vsebine zaslona. | pomen, ukrep velja za vsakega od obeh elementov posebej |
| android_service | androidServiceChannelHelp | Prikazano, ko storitev Kiosk Satellite skrbi, da aplikacija deluje tudi ob izklopljenem zaslonu ali kadar je v ospredju druga aplikacija. | nenaravno, delovanje v ozadju |
| android_service | androidServiceBluetooth | posreduje podatke naprav Bluetooth | pomen, posreduje se promet naprav |
| calendar | calendarWidgetShowTodosHint | V dodatni vrstici prikaže število opravil z današnjim rokom in število zapadlih opravil. | glosar, zapadla opravila in rok |
| calendar | calendarFieldSharedHint | Dogodek se prikaže le enkrat. Ozadje je razdeljeno na polja v barvah izbranih koledarjev. | pomen, razdeljeno je ozadje dogodka |
| calendar | calendarRepeatNever | Ne ponavlja se | besedni red |
| calendar | calendarEditNotAllowed | Uporabniški račun sistema Home Assistant, s katerim se prijavlja kiosk, nima dovoljenja za spreminjanje koledarja {calendar}. | glosar D1 in jasna povezava z računom |
| calendar | calendarDeleteShared | Dogodek bo odstranjen iz vseh koledarjev, v katere je vpisan: {names}. | jasnejše opozorilo pred brisanjem dogodka |
| camera_view_status | cameraViewerDoubleTapHint | Za zapiranje se dvakrat dotaknite zaslona | manjka predmet ob glagolu dotakniti se |
| common | dlnaPortInvalid | Vnesite številko vrat od 1024 do 65535 ali pustite polje prazno | vnaša se številka vrat |
| drawer_menu | drawerHoldHelp | Ohranjevalnik zaslona in časovniki so začasno ustavljeni · za izklop se dotaknite tega obvestila | manjka predmet ob glagolu dotakniti se |
| entity_picker | entityPickerFull | Če želite dodati novo entiteto, odstranite eno od izbranih. | nejasen zaimek |
| fleet_general | fleetFleetManagementNeedsTheRemoteAdmin | Za upravljanje flote je potrebno oddaljeno skrbništvo | nenaravno |
| fleet_invitations | fleetKiosksOnThisNetworkThatDoNotFollowThis | Kioski v tem omrežju, ki ne sledijo temu kiosku. Izberite kiosk in določite, kaj bo prejel. Nato se pošlje povabilo. Če različica na kiosku ne podpira upravljanja flote, se bo kiosk pridružil, ko bo uporabljal različico s to funkcijo. | nejasen zaimek in časovno ujemanje |
| fleet_invitations | fleetAddressHelp | Vnesite naslov IP kioska in številko vrat za oddaljeno skrbništvo. | vnaša se številka vrat |
| fleet_status | fleetSyncedFromTheLeader | Nastavitve vodje so sinhronizirane | nenaravno izražen vir nastavitev |
| fleet_status | fleetNameLeadsTheseSettingsAChangeHereIsReplaced | Te nastavitve upravlja kiosk {name}. Ob naslednji sinhronizaciji se bodo lokalne spremembe prepisale. | pomen, upravljanje nastavitev in prepis sprememb |
| fleet_status | fleetErrorTheRemoteAdminAndFindOtherKiosksMustBeOn | Vklopljeni morata biti možnosti »Oddaljeno skrbništvo« in »Najdi druge kioske« | dvojina, poimenovanje obeh nastavitev |
| fleet_status | fleetErrorNoInvitationIsWaiting | Ni čakajočih povabil | nenaravno |
| fleet_status | fleetUnsupportedBuild | Različica na tem kiosku ne podpira upravljanja flote. Kiosk se bo pridružil, ko bo uporabljal različico s to funkcijo. | nejasen zaimek in časovno ujemanje |
| fleet_status | fleetErrorInvalidPort | Vnesite številko vrat od 1 do 65535. | vnaša se številka vrat |

### A02 · Kretnje, interkom in glasbena knjižnica

| datoteka | kljuc | popravek | razlog |
|---|---|---|---|
| fleet_sync_selection | fleetNodeNameMacEncryptionKey | ime vozlišča, naslov MAC, šifrirni ključ | glosar, naslov MAC |
| fleet_sync_selection | fleetThePinIsAlsoSynced | sinhronizira se tudi koda PIN | glosar, koda PIN v stavku |
| fleet_sync_selection | fleetHomeAssistantToken | Žeton sistema Home Assistant | uskladitev poimenovanja žetonov |
| fleet_sync_selection | fleetMusicAssistantToken | Žeton strežnika Music Assistant | uskladitev poimenovanja žetonov |
| fleet_updates | fleetUpdateTheWholeFleetToTheKioskSatelliteVersion | Celotno floto posodobi na različico aplikacije Kiosk Satellite, ki jo uporablja vodja. | glosar D1 in nenaravna zveza »teče na vodji« |
| fleet_updates | fleetAutomaticallyUpdateAllFollowersToTheKioskSatelliteVersion | Vse sledilce samodejno posodobi na različico aplikacije Kiosk Satellite, ki jo uporablja vodja. | glosar D1 in nenaravna zveza »teče na vodji« |
| fleet_updates | fleetSearchUpdates | Na vsakega sledilca namesti izdajo, ki mu je na voljo, nato izvede namestitev še na tem kiosku. | pomen, vsak sledilec prejme njemu ponujeno izdajo |
| gesture_actions | gestureMediaPlayPause | Predvajaj medije ali začasno ustavi predvajanje | manjka predmet dejanja |
| gesture_actions | gestureOpenMusicLibrary | Odpri Glasbeno knjižnico | glosar, ime funkcije |
| gesture_actions | gestureIntercomEmpty | V omrežju še ni bilo mogoče najti nobenega kioska. | nenaravno |
| gesture_hand_tester | gestureHandHelp | Dvignite roko do višine ramen, obrnite dlan proti kameri in razprite prste. Če prst povsem upognete, se ne šteje. Če želite pokazati štiri prste, palec upognite čez dlan. Palec se šteje samo pri odprti dlani. | odvečna vejica in jasnejše navodilo |
| gesture_hand_tester | gestureTesterPaused | Ko je preizkus odprt, kretnje ne sprožijo dejanj. | pomen, kretnje sprožijo dejanja |
| gesture_hand_tester | gestureNoHand | V kadru ni roke | besedni red |
| gesture_hand_tester | gestureHandsCount | Število rok v kadru: {count}. Upošteva se večja roka. | število rok in ločitev povedi |
| gesture_trigger_editor | gestureClapHelp | Mikrofon zazna ploske ne glede na to, ali je zaznavanje aktivacijske besede vklopljeno. | nejasno, ali mora biti zaznavanje vklopljeno |
| gesture_trigger_editor | gestureButtonDefaults | Če pritisku na gumb ni dodeljena nobena kretnja, gumb deluje kot običajno. Ko kaj zvoni, z gumbom za dejanje sprejmete klic, ustavite zvonjenje ali opustite opozorilo. Sicer s tem gumbom začnete glasovni ukaz. Gumb za mikrofon utiša integracijo Voice Satellite, gumba za glasnost pa spreminjata glasnost. | nepregleden stavek in manjkajoči predmet |
| intercom_calls | intercomAnnounceHelp | Vaš glas se predvaja na vseh kioskih. Govorite lahko samo vi. | nenaravno, enosmerni prenos |
| intercom_calls | intercomNobody | Nihče ni mogel sprejeti klica | nejasen zaimek |
| intercom_calls | intercomVideoReconnecting | Vnovično vzpostavljanje videopovezave … | nenaravno |
| kiosk_notices | kioskHoldNotice | Trenutni pogled ostane prikazan, dokler ne izklopite načina zadržanja. | nejasen zaimek |
| kiosk_notices | kioskMenuHint | Za odpiranje Hitrih kontrolnikov povlecite v desno. | glosar C09, ime funkcije |
| kiosk_notices | kioskTutorialTitle | Povlecite v desno, da odprete Hitre kontrolnike | glosar C09, ime funkcije |
| kiosk_notices | kioskTutorialSides | V razdelku Nastavitve > Navigacija lahko na katero koli stran dodate poglede »Koledar«, »Opravila«, »Glasbena knjižnica«, »Kamere« ali »Izvorne nadzorne plošče«. | glosar C09, imena pogledov |
| kiosk_notices | kioskTutorialOpenQuickControls | Odpri Hitre kontrolnike | glosar C09, ime funkcije |
| music_library | settingLibrarySquareArtworkDescription | Izvajalce prikaže v kvadratnih ploščicah tako kot albume in sezname predvajanja. | odvečna vejica pred primerjalnim kot |
| music_library | settingLibraryProviderIconsDescription | Za vsak album, vsakega izvajalca, vsako skladbo in vsak seznam predvajanja s strežnika Music Assistant prikaže ponudnika. | raba predloga ob strežniku in neroden besedni red |
| music_library | settingLibraryPlaylistOrderDescription | Vrstni red skladb s seznamov predvajanja na strežniku Music Assistant pri prikazu in predvajanju. | nerodna ponovitev besede seznam |
| music_library | settingLibrarySourcePickerDescription | V knjižnici prikaže izbirnik vira. Če to možnost izklopite, knjižnica uporablja zgoraj izbrani vir. | nenaravno |
| music_library | libraryTopTracks | Najpogosteje predvajane skladbe | besedna zveza za pogostost |
| music_library | libraryPlayingOn | Zvočnik za predvajanje | naslov se konča s predlogom |
| music_library | libraryMoveHint | Predvajanje skladb iz čakalne vrste se nadaljuje na izbranem zvočniku. | pomen, nadaljuje se predvajanje |
| music_library | settingLibrarySourceDescription | Vir glasbe v knjižnici. Pri možnosti »Samodejno« knjižnica najprej uporabi vir zvočnika, ki ga spremlja pogled »Zdaj se predvaja«. | jasnejši opis samodejne izbire vira |
| music_library | libraryVoiceHint | Potrebna sta načrt za glasbo Kiosk Satellite in pogovorni agent LLM v sistemu Home Assistant. | dvojina, uskladitev s koledarjem in alarmi |
| offline_notice | offlineNetworkHelp | Ko bo omrežje spet na voljo, se bo nadzorna plošča znova prikazala. | časovno ujemanje |
| plugins_actions | pluginDashboardLinkHint | Gumb na nadzorni plošči nastavite tako, da se ob dotiku odpre ta povezava. | nenaraven dobesedni prevod |

### A03 · Vtičniki, oddaljeno skrbništvo in alarmi

| datoteka | kljuc | popravek | razlog |
|---|---|---|---|
| plugins_install | pluginPluginsRunCodeInsideKioskSatelliteAndCanAccess | Vtičniki izvajajo kodo v aplikaciji Kiosk Satellite. Dostopajo lahko do podatkov aplikacije in uporabljajo dovoljenja, ki so ji bila odobrena v Androidu. Če vtičnik deluje nepravilno ali je zlonameren, lahko razkrije zasebne podatke ali onemogoči delovanje aplikacije. Nameščajte samo vtičnike avtorjev, ki jim zaupate. | pomen, vtičnik lahko uporablja dovoljenja aplikacije |
| plugins_output | pluginTapOrDragToInspectSamplesDoubleTapTo | Za ogled vzorcev se dotaknite grafa ali povlecite po njem. Z dvojnim dotikom sledite najnovejšim vzorcem. | manjka predmet obeh glagolov |
| plugins_repository_errors | pluginErrorDownloadOutsideGithub | Prenos vtičnika je bil preusmerjen na naslov zunaj storitve GitHub | razlika med ciljem in krajem preusmeritve |
| plugins_repository_errors | pluginErrorReviewedChecksum | Zgoščena vrednost SHA-256 paketa se ne ujema z vrednostjo pregledane izdaje | pomen, primerjava zgoščenih vrednosti |
| plugins_repository_errors | pluginErrorGithubRequest | Zahteva za storitev GitHub ni uspela ({status}) | smer zahteve in glosar D1 |
| plugins_repository_errors | pluginErrorAssetUrl | URL datoteke izdaje {name} ni veljaven | ključ se nanaša na datoteko izdaje |
| plugins_runtime_errors | pluginErrorCallbackTimeout | Čas za povratni klic vtičnika se je iztekel. Če se opravila vtičnika še izvajajo, znova zaženite kiosk. | pomen časovne omejitve in nenaravna zveza |
| plugins_runtime_errors | pluginErrorChecksum | Zgoščena vrednost SHA-256 paketa se ne ujema | manjka poimenovanje vrednosti |
| plugins_runtime_errors | pluginErrorDifferentRepository | Ta ID vtičnika pripada drugemu repozitoriju. Pred zamenjavo vira odmestite vtičnik. | nejasno, da je treba odmestiti vtičnik |
| plugins_shizuku | pluginShizuku13OrLaterIsRequiredTapForSetup | Potrebujete aplikacijo Shizuku (različico 13 ali novejšo). Za navodila za nastavitev se dotaknite tega sporočila. | predmet dotika in različica |
| plugins_shizuku | pluginStartShizukuOnThisDeviceTapForSetupInstructions | V tej napravi zaženite aplikacijo Shizuku. Za navodila za nastavitev se dotaknite tega sporočila. | glosar D1 in predmet dotika |
| plugins_shizuku | pluginShizukuGrantsKioskSatelliteShellOrRootAccessInstalled | Shizuku aplikaciji Kiosk Satellite omogoči dostop do lupine ali korenski dostop. Nameščeni vtičniki se izvajajo v aplikaciji Kiosk Satellite, zato dostop odobrite, samo če jim zaupate. | vejica pred samo če in jasnejša navedba aplikacije |
| plugins_validation_errors | pluginErrorGroupsArray | Skupine prikaza morajo biti podane v obliki polja | nejasna podatkovna struktura |
| plugins_validation_errors | pluginErrorEntityId | Pričakovan je ID entitete sistema Home Assistant | uskladitev poimenovanja entitet |
| plugins_validation_errors | pluginErrorColor | Pričakovana je barva RGB v šestnajstiškem zapisu | šestnajstiški je zapis barve |
| remote_connection | remoteConnectionLost | Povezava z napravo {name} je bila prekinjena. Ko bo povezava znova vzpostavljena, bo stran samodejno spet delovala. | nenaravno, nadaljuje se delovanje strani |
| remote_connection | remoteConnectionLostUnnamed | Povezava s kioskom je bila prekinjena. Ko bo povezava znova vzpostavljena, bo stran samodejno spet delovala. | nenaravno, nadaljuje se delovanje strani |
| remote_overview_action_errors | deviceScreenOffPermission | Za izklop zaslona je potrebna enkratna odobritev dovoljenja »Skrbnik naprave«. Na tablici je zdaj odprt zaslon za odobritev. Tam odobrite dovoljenje in poskusite znova. | nejasen zaimek za dovoljenje |
| remote_overview_action_errors | deviceRestartOverlay | Za vnovični zagon je potrebno dovoljenje »Prikaz čez druge aplikacije«, sicer se aplikacija ne more znova odpreti. V napravi se odpira zaslon za odobritev. Tam odobrite dovoljenje in poskusite znova. | odobri se dovoljenje |
| remote_overview_action_errors | deviceRebootPermission | Za vnovični zagon naprave mora biti aplikacija Kiosk Satellite nastavljena kot lastnik naprave ali pa mora imeti odobreno povezavo z aplikacijo Shizuku. | glosar D1, povezava z aplikacijo |
| remote_overview_attention | overviewInstallHeadlessHelp | Različica {version} aplikacije Kiosk Satellite je pripravljena za namestitev. Naprava nima zaslona, na katerem bi lahko potrdili namestitev. Aplikacijo Kiosk Satellite nastavite kot lastnika naprave, uporabite aplikacijo Shizuku ali pa različico namestite prek adb. | nejasen zaimek pri ročni namestitvi |
| remote_overview_attention | overviewHaNotValidatedHelp | Od zadnjega zagona URL in žeton še nista prestala preverjanja povezave. Kiosk poskusi znova vsakih 30 sekund. | nenaravna časovna zveza, ohranjena dvojina |
| remote_overview_attention | overviewOpenVoice | Odpri integracijo Voice Satellite | glosar D1, ime integracije v tožilniku |
| remote_overview_controls | overviewBatterySaverWarnBoth | V načinu varčevanja z baterijo sta omogočeni možnosti »Zaklep Wi-Fi« in »Zaklep bujenja procesorja«. Ko je zaslon izklopljen, oddaljeno skrbništvo morda ne bo na voljo, saj se lahko povezava Wi-Fi prekine ali pa procesor preide v globoko spanje. | časovni pogoj in poimenovanje povezave Wi-Fi |
| remote_overview_controls | overviewBatterySaverWarnWifi | V načinu varčevanja z baterijo je omogočena možnost »Zaklep Wi-Fi«. Ko je zaslon izklopljen, oddaljeno skrbništvo morda ne bo na voljo, saj lahko Wi-Fi preide v varčni način ali pa se povezava prekine. | časovni pogoj ob izklopu zaslona |
| remote_overview_controls | overviewBatterySaverWarnCpu | V načinu varčevanja z baterijo je omogočena možnost »Zaklep bujenja procesorja«. Ko je zaslon izklopljen, oddaljeno skrbništvo morda ne bo na voljo, saj lahko procesor preide v globoko spanje. | časovni pogoj ob izklopu zaslona |
| remote_overview_controls | overviewBrightnessGrant | Svetlost se trenutno prilagaja le v aplikaciji. Če želite z drsnikom uravnavati dejansko svetlost zaslona, odobrite dovoljenje »Spreminjanje sistemskih nastavitev«. | nenaravno, svetlost se prilagaja v aplikaciji |
| remote_overview_controls | overviewUpdateCheckFailed | Preverjanje posodobitev ni uspelo. Ali se lahko naprava poveže s storitvijo GitHub? | glosar D1 in naravnejše vprašanje |
| remote_overview_controls | overviewNoViewsWithCameras | V noben pogled še ni dodana kamera. V razdelku »Kamere« najprej dodajte kamere v izbrani pogled. | nerodna ponovitev besede kamera |
| remote_overview_health | overviewWaitingHA | Čakanje na sistem Home Assistant | glosar D1 |
| remote_overview_health | overviewMicBlocked | Dostop do mikrofona je blokiran. Android ne bo več zahteval dovoljenja. Dostop omogočite v nastavitvah aplikacije in poskusite znova. | nenaravno, dovoli se dostop |
| remote_overview_health | overviewMicDeclined | Dostop do mikrofona je bil zavrnjen. Za zaznavanje aktivacijske besede je ta dostop potreben. Če poskusite znova, se bo zahteva za dostop spet prikazala. | nenaravna vezava |
| settings_alarms | settingScreensaverClockAlarmTakeoverDescription | Ko alarm zvoni, se namesto na ločenem zaslonu prikaže na tem ohranjevalniku zaslona v njegovem slogu. | odvečna vejica in nejasen zaimek |
| settings_alarms | settingScreensaverWeatherAlarmTakeoverDescription | Ko alarm zvoni, se namesto na ločenem zaslonu prikaže na tem ohranjevalniku zaslona v njegovem slogu. | odvečna vejica in nejasen zaimek |
| settings_alarms | settingAlarmsKeepMusicTitle | Nadaljuj predvajanje glasbe po ustavitvi alarma | uskladitev z enako možnostjo v alarmih |
| settings_alarms | settingAlarmsEaseInDescription | Alarm začne zvoniti tiho, nato se glasnost postopoma poveča do nastavljene ravni. | nejasen osebek |
| settings_alarms | settingAlarmsTtsEngineDescription | Entiteta sistema Home Assistant za pretvorbo besedila v govor, ki prebere besedilo alarma. | izgovarja se besedilo alarma |
| settings_alarms | settingAlarmsTtsLanguageDescription | Jezik, v katerem se prebere besedilo alarma. | izgovarja se besedilo alarma |
| settings_alarms | settingAlarmsTtsVoiceDescription | Glas za branje besedila alarma. | izgovarja se besedilo alarma |

### A04 · Kamere, ločljivosti in nastavitve naprave

| datoteka | kljuc | popravek | razlog |
|---|---|---|---|
| settings_app_launcher | launcherDisplayPerAppHint | Pri možnosti »Privzeto« se uporabi zgoraj izbrani zaslon. | nenaravno |
| settings_app_launcher | settingLauncherAutoReturnDescription | Kiosk se znova prikaže, ko v drugi aplikaciji nekaj časa ni dotikov. | pomen, štejejo dotiki v aplikaciji |
| settings_app_launcher | settingLauncherAutoReturnHoldTitle | Počakaj med predvajanjem medijev in klici | manjka predvajanje |
| settings_app_launcher_permissions | launcherBatteryMissing | Android lahko začasno ustavi aplikacijo v ozadju. Dokler je njen časovnik ustavljen, se kiosk ne more samodejno vrniti. | nerodna poosebitev časovnika |
| settings_app_launcher_permissions | launcherBatteryRemote | Android lahko začasno ustavi aplikacijo v ozadju. Dokler je njen časovnik ustavljen, se kiosk ne more samodejno vrniti. Pogovorno okno za odobritev se prikaže na tablici. | nerodna poosebitev časovnika |
| settings_app_launcher_permissions | launcherPermissionsSearch | Dovoljenja, potrebna za samodejno vrnitev. | nenaravno |
| settings_camera_general | settingCameraSnapshotResolutionDescription | Pri višji ločljivosti je slika ostrejša, vendar je obremenitev procesorja večja in prenos zahteva več pasovne širine. | nenaravno, obremenitev procesorja |
| settings_camera_general | settingCameraDisableDetectionSnapshotsDescription | Prepreči samodejno zajemanje posnetkov ob zaznavanju. Zaznavanje gibanja, obraza, prisotnosti in kretenj še naprej deluje. Posnetke lahko še vedno zajamete ročno ali z možnostjo »Neprekinjeni posnetki«. | pomen, načina zajemanja |
| settings_camera_motion | settingMotionFpsTitle | Hitrost sličic za zaznavanje gibanja | namen analize sličic |
| settings_camera_motion | settingMotionFpsDescription | Število sličic na sekundo, ki jih kamera analizira za zaznavanje gibanja. Nižja vrednost manj obremeni procesor. Za zaznavanje osebe, ki se približuje, zadostujeta 2 sličici na sekundo. | izrecna dvojina in časovna enota |
| settings_camera_motion | settingMotionStartDelayDescription | Po zagonu kamere toliko časa ne upošteva gibanja. Nastavitev je namenjena napravam, pri katerih se kamera ob odpiranju fizično premakne. | nenaraven vrstni red |
| settings_camera_motion | settingMotionSensitivityDescription | Pri višji vrednosti senzor zazna manjše premike. Pri vrednosti 1 je potrebna velika sprememba v kadru, pri vrednosti 100 pa zadostuje že najmanjši premik. | na premike se odzove senzor |
| settings_camera_motion | cameraMotionHint | Senzor gibanja za sistem Home Assistant in skupne nastavitve zaznavanja | glosar D1, sklon nosi občno ime |
| settings_camera_permissions | cameraNoCameraHelp | Naprava ne poroča o nobeni kameri, ki bi jo bilo mogoče uporabiti. | nenaravno |
| settings_camera_permissions | cameraCameraBlocked | Dostop je blokiran. Android ne bo več zahteval dovoljenja, zato dostop omogočite v nastavitvah aplikacije. | nejasen zaimek za dovoljenje |
| settings_camera_permissions | cameraAnalysisPaused | Aplikacija ne prejema sličic iz izbrane kamere. Zaznavanje gibanja, obraza in rok je začasno ustavljeno. | zaznavanje rok in sprejem sličic |
| settings_camera_person | settingPersonSensorDescription | Senzor osebe v napravi izpostavi sistemu Home Assistant kot senzor zasedenosti. Zahteva spodaj navedeno dovoljenje »Dostop do dnevnikov«. | glosar B13, razred senzorja HA |
| settings_camera_person | cameraPersonHint | Senzor zasedenosti v sistemu Home Assistant na podlagi senzorja osebe v napravi | glosar B13, razred senzorja HA |
| settings_camera_snapshot | cameraSnapshotBusy | Zajemanje posnetka že poteka. | dejanje je zajemanje |
| settings_camera_status | cameraViewer | {count} povezan gledalec. Dejanska ločljivost videa: {resolution}. | vrednost je ločljivost videa |
| settings_camera_status | cameraViewers | Povezani gledalci: {count}. Dejanska ločljivost videa: {resolution}. | vrednost je ločljivost videa |
| settings_camera_status | cameraFallback | Zahtevana ločljivost: {requested}. Ločljivost kamere: {actual}. | ujemanje z ločljivostjo |
| settings_camera_streaming | settingCameraRtspResolutionDescription | Ločljivosti pretoka, ki jih podpirata izbrana kamera in kodirnik. Usmerjenost videa se prilagaja usmerjenosti naprave. | pomen, ločljivosti pretoka |
| settings_camera_streaming | settingCameraRtspAnalysisDescription | Ohrani zaznavanje gibanja, zaznavanje obraza in kretnje z roko, ko so povezani gledalci. Izklop lahko omogoči višje ločljivosti. Posnetki se takrat zajamejo iz sličic videa v ločljivosti pretoka. | nenaravno, sličice so vir posnetkov |
| settings_camera_streaming | settingCameraRtspFpsDescription | Ciljno število sličic videa na sekundo. Hitrost analize gibanja se nastavlja ločeno. Dejanska hitrost prenosa sličic je odvisna od kamere. | pomen, ločena hitrost analize gibanja |
| settings_camera_streaming | cameraPortError | Za številko vrat vnesite celo število od 1024 do 65535. | jasen razpon in celoštevilska vrednost |
| settings_camera_streaming | cameraUsernameError | Uporabite od 1 do 64 znakov brez presledkov, narekovajev, dvopičij ali obratnih poševnic. | izraz za znak backslash |
| settings_camera_streaming | cameraNoSizes | Ni podprtih ločljivosti | pomen, ločljivost slike |
| settings_camera_streaming | cameraNoSizesHelp | Ni podprtih ločljivosti. Preverite povezavo s kamero. | pomen, ločljivost slike |
| settings_camera_streaming | cameraResolutionSupport | Podprte ločljivosti | sklon in množina |
| settings_camera_streaming | cameraSupportedSizes | Navedene so samo ločljivosti, ki jih kamera in kodirnik H.264 podpirata pri trenutnih nastavitvah pretakanja. | pomen, ločljivost slike |
| settings_camera_streaming | cameraExtraSizes | Če želite uporabiti tudi ločljivosti {sizes}, izklopite možnost »Analiza gibanja med pretakanjem«. | poimenovanje možnosti in seznam ločljivosti |
| settings_camera_streaming | cameraAnalysisOff | Ko so gledalci povezani, se zaznavanje gibanja, obraza in kretenj z roko začasno ustavi. Posnetki se zajamejo iz sličic videa v ločljivosti pretoka. | napačno ujemanje in pomen zajemanja |
| settings_camera_streaming | cameraRejectedSizes | Kodirnik pri teh nastavitvah ne podpira naslednjih ločljivosti: {sizes}. | pomen, ločljivost slike |
| settings_camera_streaming | cameraRejectedCount | Število izključenih ločljivosti kamere, ki jih kodirnik pri teh nastavitvah ne podpira: {count}. | pomen in številsko nevtralna oznaka |
| settings_camera_streaming | cameraCaptureRejected | Pri trenutnih nastavitvah zajemanja druge ločljivosti kamere niso na voljo. | pomen, ločljivost slike |
| settings_camera_streaming | settingCameraRtspDateTimeFormatDescription | V zgornjem levem kotu videa prikaže datum in čas naprave. Za datum uporabi zapis, nastavljen v napravi. | nejasen zaimek |
| settings_camera_streams_errors | cameraStreamsGridRange | velikost mreže mora biti med 1 in 12 | vrednost nastavitve mreže |
| settings_camera_streams_errors | cameraStreamsGridTooSmall | v mreži je manj mest, kot je kamer | primerjava dveh količin |
| settings_camera_streams_imports | cameraStreamsImportHaHelp | Doda vse kamere iz povezanega sistema Home Assistant. Njihovi pretoki se predvajajo prek WebRTC, HLS ali MJPEG. Ob vnovičnem uvozu se dodajo nove kamere. | predvajajo se pretoki |
| settings_camera_streams_imports | cameraStreamsImportCounts | Dodane kamere: {added}. Manjkajoče kamere: {missing}. | številsko nevtralni oznaki za kamere |
| settings_camera_streams_playback | settingCameraPreferHlsGo2RtcDescription | Za pretoke kamer s strežnika Go2RTC in iz sistema Home Assistant najprej uporabi HLS. To je primerno za naprave, ki ne podpirajo predvajanja prek WebRTC. Zakasnitev se poveča za nekaj sekund. | pomen in odvečna vejica |
| settings_camera_streams_playback | settingCameraPinchZoomDescription | Ko je na zaslonu samo ena kamera, lahko sliko povečate z dvema prstoma. Za premikanje povlecite po sliki, za ponastavitev pa se je dvakrat dotaknite. | predmet ob glagolu dotakniti se |
| settings_camera_streams_playback | cameraStreamsGridHelp | V mrežah z več kamerami se prikazuje samo slika brez zvoka. Za manj zmogljive naprave v pogledih uporabite pretoke Go2RTC z nižjo ločljivostjo in po želji nastavite ločen celozaslonski pretok. | pomen, brez zvoka |
| settings_camera_streams_sources | cameraStreamsSnapshotGo2Rtc | S strežnika Go2RTC | raba predloga ob strežniku |
| settings_device_battery_saver | settingBatterySaverMulticastLockDescription | Ko je zaslon izklopljen, sprosti zaklepe multicast za Wi-Fi in začasno ustavi oddajanje mDNS. Na večini naprav z Androidom ustavi oglaševanje flote v omrežju, razreševanje naslovov .local in samodejno odkrivanje za ESPHome, AirPlay, Sendspin in ONVIF. | časovni odvisnik |
| settings_device_battery_saver | settingBatterySaverWifiLockDescription | Sprosti zaklep, ki ohranja visoko zmogljivost povezave Wi-Fi. Ko je zaslon izklopljen, lahko Wi-Fi glede na proizvajalca naprave preide v varčni način ali pa se povezava prekine. To lahko prekine delovanje sistema Home Assistant, strežnika ESPHome in oddaljenega skrbništva. | pomen zaklepa in časovni pogoj |
| settings_device_battery_saver | settingBatterySaverCpuLockDescription | Ko je zaslon izklopljen, sprosti delni zaklep bujenja procesorja, da lahko procesor preide v globoko spanje. Na številnih napravah se časovniki za ohranjanje povezave med spanjem ustavijo, zato se lahko povezava s strežnikom ESPHome ali sistemom Home Assistant prekine do bujenja. | časovni odvisnik |
| settings_device_battery_saver | settingBatterySaverBluetoothScanDescription | Ko je zaslon izklopljen, posrednik Bluetooth začasno preneha iskati naprave. Podatki o bližnjih napravah Bluetooth se prek tega kioska ne posodabljajo, dokler se zaslon ne vklopi. | posrednik išče naprave |
| settings_device_battery_saver | settingBatterySaverLocationDescription | Ko je zaslon izklopljen, začasno ustavi posodobitve lokacije GPS. Home Assistant obdrži zadnje sporočene koordinate, dokler se zaslon ne zbudi. | časovni odvisnik |
| settings_device_battery_saver | settingBatterySaverWebviewDescription | Ko je zaslon izklopljen, začasno ustavi upodabljanje nadzorne plošče in časovnike JavaScript. Spletne nadzorne plošče in integracija Voice Satellite so začasno ustavljene, dokler se zaslon ne zbudi. | časovni odvisnik |
| settings_device_battery_saver | settingBatterySaverCameraDescription | Ko je zaslon izklopljen, začasno ustavi zajemanje slike s kamero. Takrat zaznavanje gibanja, obraza in kretenj z roko ne deluje in ne more zbuditi zaslona. | pomen, zajemanje slike ob izklopljenem zaslonu |
| settings_device_battery_saver | settingBatterySaverEsphomeDescription | Ko je zaslon izklopljen, ustavi strežnik ESPHome, da poizvedbe ping iz sistema Home Assistant ne morejo zbuditi radijskega vmesnika. Dokler se zaslon ne zbudi, ni povezave ESPHome s sistemom Home Assistant. | nenaravno, omrežni radijski vmesnik |
| settings_device_battery_saver | deviceBatterySaverGuideHelp | Preberite, kako zaklepi in možnosti delovanja v ozadju delujejo v napravah z Androidom različnih proizvajalcev. | naravnejši opis delovanja |
| settings_device_configuration | deviceRestoreStorageHelp | Vključuje prijavno sejo v sistemu Home Assistant in izbiro entitete assist_satellite v integraciji Voice Satellite. Dve napravi ne smeta uporabljati istega satelita. | jasnejša navedba seje in opozorilo v dvojini |
| settings_device_configuration | deviceImportDashboardsWarning | Uvožene nadzorne plošče na tem kiosku zamenjajo obstoječe plošče z enakimi ID-ji. Če je kiosk v floti, ki si deli izvorne nadzorne plošče, se uvožene plošče shranijo pri vodji flote in nadomestijo njegove plošče na vseh kioskih v floti. | nejasen osebek, obseg zamenjave |
| settings_device | settingDisableImpellerDescription | Uporabi starejši upodabljalnik Skia za starejše grafične procesorje, pri katerih se aplikacija ob zagonu zruši. Po dveh takih zrušitvah se možnost samodejno vklopi in začne učinkovati ob naslednjem zagonu aplikacije. | jasnejši osebek in čas vklopa po dveh zrušitvah |
| settings_device | settingLegacyWebViewDescription | Nadzorno ploščo izriše v teksturo. To je namenjeno starejšim grafičnim procesorjem, ki se ob prikazu nadzorne plošče zrušijo. Možnost se samodejno vklopi, če jo naprava potrebuje, in začne učinkovati ob naslednjem zagonu aplikacije. | odvečna vejica in jasnejši pogoj |
| settings_device | deviceServiceHint | Stanje storitve, pogoji za njeno delovanje in zahtevana dovoljenja | vzporedna zgradba seznama |
| settings_device | deviceAnalyticsHint | Delite anonimizirane podatke in pomagajte izboljšati aplikacijo Kiosk Satellite | glosar D1 |
| settings_device | deviceHaHint | Povezava, različica in vsebina zaslona kioska | vzporedna zgradba seznama |
| settings_device | deviceHardwareButtonsHeld | Pritiski na gumbe naprave se posredujejo funkciji kretenj in integraciji Voice Satellite. | nenaravno |
| settings_device | deviceHeadlessAdbMicrophone | Ta naprava nima zaslona. Dovoljenje odobrite prek adb: adb shell pm grant me.jxl.kiosk_satellite android.permission.RECORD_AUDIO | nejasen zaimek za dovoljenje |
| settings_device | deviceHeadlessAdbNotifications | Ta naprava nima zaslona. Dovoljenje odobrite prek adb: adb shell pm grant me.jxl.kiosk_satellite android.permission.POST_NOTIFICATIONS | nejasen zaimek za dovoljenje |
| settings_device | deviceHeadlessAdbLocation | Ta naprava nima zaslona. Dovoljenje odobrite prek adb: adb shell pm grant me.jxl.kiosk_satellite android.permission.ACCESS_FINE_LOCATION | nejasen zaimek za dovoljenje |
| settings_device | deviceHeadlessAdbBluetooth | Ta naprava nima zaslona. Dovoljenje odobrite prek adb: adb shell pm grant me.jxl.kiosk_satellite android.permission.BLUETOOTH_SCAN, nato enako za BLUETOOTH_CONNECT | nejasen zaimek za dovoljenje |
| settings_device | deviceHeadlessAdbBattery | Ta naprava nima zaslona. Dovoljenje odobrite prek adb: adb shell dumpsys deviceidle whitelist +me.jxl.kiosk_satellite | nejasen zaimek za dovoljenje |
| settings_device | deviceHeadlessAdbStorage | Ta naprava nima zaslona. Dovoljenje odobrite prek adb: adb shell pm grant me.jxl.kiosk_satellite android.permission.READ_EXTERNAL_STORAGE, nato enako za WRITE_EXTERNAL_STORAGE | nejasen zaimek za dovoljenje |

### A05 · Dovoljenja, posodobitve in Bluetooth

| datoteka | kljuc | popravek | razlog |
|---|---|---|---|
| settings_device_permissions | devicePermissionIntro | Dovoljenja se odobrijo v tej napravi, zato vsak gumb tukaj odpre pogovorno okno ali zaslon z nastavitvami Androida. Nekateri proizvajalci dodajo svoj program za upravljanje baterije ali samodejnega zagona, o katerem Android ne more poročati. | naravnejše poimenovanje proizvajalca |
| settings_device_permissions | devicePermissionIntroRemote | Dovoljenja se odobrijo v napravi, zato vsak gumb tam odpre pogovorno okno ali zaslon z nastavitvami Androida. Nekateri proizvajalci dodajo svoj program za upravljanje baterije ali samodejnega zagona, o katerem Android ne more poročati. | naravnejše poimenovanje proizvajalca |
| settings_device_permissions | deviceCameraHeld | Kamero je mogoče uporabljati za zaznavanje gibanja in zajemanje posnetkov. | ujemanje in jasnejša vloga kamere |
| settings_device_permissions | deviceUiGuardHeld | Ko je zaslon zaščiten, se podokno z obvestili in zaslon nedavnih aplikacij samodejno zapreta. | pomen in dvojina, zapreta se dva elementa vmesnika |
| settings_device_permissions | deviceUsageAccessHeld | Senzor aplikacije v ospredju lahko sporoči ime aplikacije, ki je trenutno na zaslonu. | pomen, zaznavanje imena aplikacije |
| settings_device_permissions | deviceMicBlocked | Dostop je blokiran. Android ne bo več zahteval dovoljenja, zato dostop omogočite v nastavitvah aplikacije. | nejasen zaimek za dovoljenje |
| settings_device_permissions | deviceMicMissing | Zaznavanje aktivacijske besede je vklopljeno, vendar poslušanje ne deluje. | nenaravno |
| settings_device_permissions | deviceBatteryMissing | Ko je zaslon izklopljen, lahko Android začasno ustavi aplikacijo. S tem se prekine povezava s sistemom Home Assistant, entitete ESPHome pa postanejo nedosegljive. | pomen nedosegljivosti entitet |
| settings_device_permissions | deviceBrightnessMissing | Zatemni se le okno aplikacije. Dejanska svetlost zaslona se ne spremeni, zato Home Assistant spremembe ne zazna. | pomen, fizična svetlost zaslona ostane enaka |
| settings_device_permissions | deviceGuardMissing | Podokno z obvestili in zaslon nedavnih aplikacij ostaneta dostopna. V razdelku »Dostopnost« omogočite aplikacijo Kiosk Satellite. | pomen in dvojina, dva elementa vmesnika |
| settings_device_permissions | deviceGuardIdle | Ko kioskni način ščiti zaslon, zapre podokno z obvestili in zaslon nedavnih aplikacij. | zapre se zaslon nedavnih aplikacij |
| settings_device_permissions | deviceUsageIdle | Senzorju aplikacije v ospredju omogoča, da poleg imena Kiosk Satellite sporoča tudi imena drugih aplikacij. | pomen, sporočanje imen |
| settings_device_permissions | deviceLocationMissing | Brez dovoljenja za lokacijo Android ne posreduje rezultatov iskanja naprav Bluetooth, senzorji lokacije pa ne morejo prebrati podatkov iz sprejemnika GPS. | pomen dovoljenja in branja podatkov |
| settings_device_permissions | deviceListeningMissing | Poslušanje v ozadju je vklopljeno, vendar ne deluje. | nenaravno |
| settings_device_permissions | deviceBatteryAdb | Ta naprava nima zaslona z nastavitvami za to dovoljenje. Dovoljenje odobrite prek adb: adb shell dumpsys deviceidle whitelist +me.jxl.kiosk_satellite | nejasna zaimka |
| settings_device_permissions | deviceOverlayAdb | Ta naprava nima zaslona z nastavitvami za to dovoljenje. Dovoljenje odobrite prek adb: adb shell appops set me.jxl.kiosk_satellite SYSTEM_ALERT_WINDOW allow | nejasna zaimka |
| settings_device_permissions | deviceNotificationAccessHeld | »Zdaj se predvaja« lahko spremlja aplikacije, ki v tej napravi predvajajo medije. | manjka predmet predvajanja |
| settings_device_permissions | deviceNotificationAccessMissing | Brez tega Android ne navede nobene seje medijev, zato »Zdaj se predvaja« ne more spremljati aplikacij, ki v tej napravi predvajajo medije. | manjka predmet predvajanja |
| settings_device_permissions | deviceNotificationAccessIdle | Funkciji »Zdaj se predvaja« omogoča spremljanje aplikacij, ki v tej napravi predvajajo medije. | manjka predmet predvajanja |
| settings_device_remote_administration | settingRemoteTlsDescription | Šifrira povezave za oddaljeno skrbništvo, API in WebSocket. Brskalnik vas bo morda prosil, da sprejmete potrdilo naprave. | šifrirajo se povezave |
| settings_device_service | settingServiceCpuAwakeDescription | Ko je zaslon izklopljen, ohranja zaklep bujenja, da povezave ostanejo aktivne in časovniki delujejo pravočasno. Če tablica ni priključena na napajanje, se baterija hitreje prazni. | napačen pomen, izklopljen zaslon |
| settings_device_service | deviceWifiHeld | Aktiven: radijski vmesnik Wi-Fi ne preide v varčevanje z energijo. | pomen, radijski vmesnik Wi-Fi |
| settings_device_service | deviceWifiHelp | Ko je zaslon izklopljen, prepreči, da bi radijski vmesnik Wi-Fi prešel v varčni način. | časovni pogoj in pomen vmesnika |
| settings_device_service | deviceReasonHaHelp | Ko je zaslon izklopljen, ostaneta seja nadzorne plošče in povezava WebSocket odprti. | naravnejša dvojina |
| settings_device_service | deviceReasonRtspHelp | Povezanim gledalcem RTSP še naprej omogoča pretakanje zvoka mikrofona. | pretaka se zvok mikrofona |
| settings_device_service | deviceReasonEspHomeHelp | Skrbi, da se strežnik API ESPHome še naprej odziva na zahteve sistema Home Assistant. | pomen in glosar D1 |
| settings_device_service | deviceReasonProtectionsHelp | Znova zažene kiosk, če ga zaprete na zaslonu nedavnih aplikacij ali če se zruši. | sklon in jasnejši pogoj |
| settings_device_service | deviceReasonCameraHelp | Omogoča uporabo kamere za zaznavanje gibanja in obraza tudi po izklopu zaslona. | odvečna vejica in nenaravna zveza |
| settings_device_shizuku | deviceShizukuDenied | V aplikaciji Shizuku odobrite dostop aplikaciji Kiosk Satellite. | glosar D1 in dovoljenje |
| settings_device_shizuku | deviceShizukuUnsupported | Potrebujete aplikacijo Shizuku (različico 13 ali novejšo). | uskladitev zahteve za različico aplikacije |
| settings_device_shizuku | deviceShizukuStart | V tej napravi zaženite aplikacijo Shizuku. | glosar D1 |
| settings_device_shizuku | deviceShizukuLifetime | Če ste aplikacijo Shizuku zagnali prek ADB, jo morate po vnovičnem zagonu naprave znova zagnati. Dostop do lupine ne zagotavlja korenskih dovoljenj. | glosar D1 in ujemanje z aplikacijo |
| settings_device_shizuku | shizukuRestartTimedOut | Čas za izvedbo ukaza za vnovični zagon se je iztekel | časovna omejitev |
| settings_device_shizuku | shizukuCommandTimedOut | Čas za izvedbo ukaza se je iztekel | časovna omejitev |
| settings_device_shizuku | shizukuStartRequired | Zaženite aplikacijo Shizuku (različico 13 ali novejšo) in v njej dovolite dostop aplikaciji Kiosk Satellite | glosar D1 in ujemanje z različico |
| settings_device_tls | tlsServerAuthenticationRequired | Potrdilo ne dovoljuje preverjanja pristnosti strežnika. | glosar, preverjanje pristnosti |
| settings_device_tls | tlsMaterialTooLarge | Velikost potrdila ali ključa presega omejitev. | različen spol samostalnikov |
| settings_device_update_helper | deviceHelperLifetime | Pomočnik ostane aktiven ob vnovičnih zagonih in posodobitvah aplikacije, ustavi pa se po vnovičnem zagonu naprave. Če ga želite znova zagnati, izvedite ukaz v računalniku z ADB. Računalnik lahko nato odklopite. | odvečna ponovitev |
| settings_device_updates | settingUpdateSourceUrlDescription | Mapa na spletnem strežniku, do katere ima kiosk dostop. Vsebuje datoteko releases.json in datoteke APK posameznih izdaj. | nejasno, kaj vsebuje datoteke |
| settings_device_updates | deviceInstallFileHelp | Datoteko APK aplikacije Kiosk Satellite naložite iz računalnika prek oddaljenega skrbništva, na tej isti strani. To možnost uporabite, če kiosk nima dostopa do storitve GitHub ali repozitorija po meri. | nenaravno izražen pogoj |
| settings_device_updates | deviceInstallFileRemoteHelp | Datoteko APK aplikacije Kiosk Satellite naložite iz tega računalnika in jo namestite. To možnost uporabite, če kiosk nima dostopa do storitve GitHub ali repozitorija po meri. | nenaravno izražen pogoj |
| settings_device_updates | deviceHttpError | Naprava je vrnila kodo HTTP {code}. | pomen kode HTTP |
| settings_device_updates | deviceInstallFleet | Namesti v celotni floti | sklon |
| settings_device_updates | deviceInstallConfirmation | Namestitev morate potrditi na zaslonu tablice, razen če kiosk uporablja tiho namestitev. | nejasen pogoj za potrditev |
| settings_device_updates | updateUploadEarly | Nalaganje se je predčasno končalo. Prejeto: {received} od {expected} MB. | številsko nevtralen prikaz prejetih podatkov |
| settings_device_updates | updateDownloadStalled | Prenos se je ustavil. Čas brez prejetih podatkov: {seconds} s. | ujemanje ob zanikanju in časovni enoti |
| settings_device_updates | settingAndroidUpdatePolicyDescription | Posodobitve Androida, ki jih izdajajo proizvajalci naprav, kot sta Google in Samsung. Kioskni način skrije poziv za vnovični zagon in namestitev posodobitev. | dvojina ob dveh primerih proizvajalcev |
| settings_dlna | settingDlnaPortDescription | Številka vrat, ki jih uporablja sprejemnik, se vpiše ob zagonu. Če želite uporabiti druga vrata, spremenite številko. Če polje izpraznite, sprejemnik znova sam izbere vrata. | vnaša se številka vrat |
| settings_esphome_advanced | esphomeMacManual | Sporoča se spodaj vneseni naslov MAC: {mac}. | ujemanje z naslovom pred spremenljivko |
| settings_esphome_announcements | settingAnnouncementsTtsEngineDescription | Entiteta sistema Home Assistant za pretvorbo besedila v govor, ki prebere razglase. | uskladitev izraza z alarmi in časovniki |
| settings_esphome_bluetooth | settingBtproxyEnabledDescription | Sistemu Home Assistant posreduje podatke o bližnjih napravah Bluetooth. | posredujejo se podatki o napravah |
| settings_esphome_bluetooth | settingBtproxyScanDutyDescription | Kolikšen del časa radijski vmesnik Bluetooth posluša. Nižja vrednost manj obremeni procesor, vendar se naprave, ki se redko oglašajo, prikažejo pozneje. | pomen radijskega vmesnika |
| settings_esphome_bluetooth | settingBtproxyMinConnectRssiDescription | Zavrne povezave z napravami, katerih signal je šibkejši od nastavljene vrednosti, da jih lahko prevzame bližji posrednik. | pomen praga moči signala |
| settings_esphome_bluetooth | esphomeBluetoothHelp | Sistemu Home Assistant posreduje podatke o bližnjih napravah Bluetooth | posredujejo se podatki o napravah |
| settings_esphome_bluetooth_status | esphomeNearbySearch | Naprave Bluetooth, ki jih zazna ta kiosk, in njihova imena, če so znana. | besedni red |
| settings_esphome_bluetooth_status | esphomeNearbyCount | Prikazano od začetka seznama: {count} od {total}. | »prvih« ne ustreza številom 1, 2, 3 in 4 |
| settings_esphome_notifications | settingNotificationsChimeFileDescription | Aplikacija bere zvočne datoteke iz mape Android/data/me.jxl.kiosk_satellite/files/sounds v napravi. Do te mape lahko dostopate tudi v upravitelju datotek. | nejasen odnos med mapo in napravo |
| settings_esphome_notifications | esphomeNotificationHelp | Home Assistant pošilja obvestila z dejanjem {action}. Z gumbom »Preizkusi« prikažete preizkusno obvestilo nad nadzorno ploščo. | nejasen zaimek |
| settings_esphome_notifications | esphomeNotificationSearch | Dejanje sistema Home Assistant za pošiljanje obvestil in gumb za prikaz obvestila. | nejasen zaimek |

### A06 · Ground Control, Home Assistant in interkom

| datoteka | kljuc | popravek | razlog |
|---|---|---|---|
| settings_esphome_permissions | esphomeLocationMissing | Brez tega dovoljenja ni mogoče prebrati podatkov iz sprejemnika GPS, zato stanje senzorjev lokacije ostane neznano. | nejasen zaimek in pomen neznanega stanja |
| settings_esphome_permissions | esphomeLocationGranted | Senzorji lokacije lahko berejo podatke iz sprejemnika GPS. | berejo se podatki |
| settings_esphome_permissions | esphomeBluetoothLocationMissing | Android posreduje rezultate iskanja naprav Bluetooth, vključno s podatki o oddajnikih, samo če je odobreno dovoljenje za lokacijo. Posrednik nikoli ne bere položaja naprave. | pomen dovoljenja in vejica |
| settings_esphome_setup | settingEsphomeEnabledDescription | Ta kiosk sistemu Home Assistant predstavi kot napravo ESPHome, njegove senzorje in kontrolnike pa kot izvorne entitete. Home Assistant napravo samodejno odkrije. | nejasno ujemanje in okrnjen stavek |
| settings_esphome_setup | settingEsphomeExcludedEntitiesDescription | Izberite entitete, ki jih želite izključiti iz sistema Home Assistant. Vse druge razpoložljive entitete so izpostavljene. Ob shranjevanju se povezava s strežnikom ESPHome znova vzpostavi. | nenaravno |
| settings_esphome_setup | settingEsphomeNodeNameDescription | Ime tega kioska v omrežju. Home Assistant iz njega sestavi imena dejanj. Če spremenite ime kioska, se spremenijo tudi imena teh dejanj. | nejasen zaimek in ponavljanje |
| settings_esphome_setup | settingBtproxyKeyDescription | Ko vas sistem Home Assistant pozove k vnosu šifrirnega ključa, prilepite ta ključ. Ustvari se samodejno ob prvem zagonu. | glosar D1 |
| settings_esphome_setup | settingBtproxyPortDescription | Vrata, na katera se poveže Home Assistant. Če polje pustite prazno, se uporabijo standardna vrata ESPHome (6053). | jasnejše navodilo za privzeta vrata |
| settings_gestures | gestureTouchHelp | Aplikacija kretnje zazna, vendar jih ne prestreže. Dotiki dosežejo tudi nadzorno ploščo. Z dotiki v kotih in kretnjami z več prsti preprečite, da bi na njej nehote sprožili dejanja. | pomen dotikov na nadzorni plošči |
| settings_ground_control | settingVisionMatchFaceDetectionDescriptionGroundControl | Zaznavanje obraza izvaja na strežniku Ground Control. Če možnost izklopite, zaznavanje poteka v napravi. | pomen, izklop spremeni mesto izvajanja |
| settings_ground_control | settingVisionMatchHandGesturesDescriptionGroundControl | Zaznavanje kretenj z dlanjo in prsti izvaja na strežniku Ground Control. Če možnost izklopite, zaznavanje poteka v napravi. | pomen, izklop spremeni mesto izvajanja |
| settings_ground_control | settingVisionMatchFaceRecognitionDescriptionGroundControl | Prepozna, kdo gleda proti kiosku, in ta podatek prikaže v senzorju »Face«. Zahteva zaznavanje obraza na strežniku Ground Control. | glosar, ime senzorja in naravnejši izraz |
| settings_ground_control | settingVisionMatchFaceConfirmsVoiceDescription | Če kiosk prepozna obraz iste osebe, sprejme tudi približno ujemanje glasu. Tako lahko prepozna le osebo, katere glasovni odtis se najbolj ujema z zaznanim glasom. | nenaravna opisna zveza |
| settings_ground_control | groundControlTagHint | Nastavitev, ki zahteva strežnik Ground Control. Več o tem | glosar C07, pojasnilo oznake |
| settings_ground_control | groundControlTagTitle | Nastavitev, ki zahteva strežnik Ground Control | glosar C07, pojasnilo oznake |
| settings_ground_control | settingVisionMatchShowActionsTitle | Pokaži dejanja ob prepoznavi obraza | pomen, dejanje sledi prepoznavi obraza |
| settings_ground_control | recognitionCardGlanceActionAllowed | Dovoljen dotik entitete | naravnejša oznaka v treh besedah |
| settings_home_assistant_custom_pages | haCustomPageStatus | Home Assistant je vrnil kodo HTTP {code}. | naravnejši zapis kode HTTP |
| settings_home_assistant_custom_pages | haCustomPageUrlStatus | Strežnik je vrnil kodo HTTP {code}. | naravnejši zapis kode HTTP |
| settings_home_assistant_hold | settingHaHoldModeDescription | Ohrani trenutni pogled na zaslonu. Dokler ne izklopite načina zadržanja, so ohranjevalnik zaslona, menjavanje pogledov nadzorne plošče in časovnik za vrnitev na domači pogled začasno ustavljeni. | nejasen zaimek in cilj vrnitve |
| settings_home_assistant_optimizations | settingFreezeOnScreensaverTitle | Med delovanjem ohranjevalnika zaslona začasno ustavi nadzorno ploščo | nenaravna časovna zveza |
| settings_home_assistant_optimizations | settingPauseDashboardCamerasTitle | Med delovanjem ohranjevalnika zaslona začasno ustavi pretoke kamer na nadzorni plošči HA | nenaravna časovna zveza |
| settings_home_assistant_optimizations | settingPauseDashboardCamerasDescription | Ko ohranjevalnik zaslona prekriva nadzorno ploščo Home Assistant, začasno ustavi podprte utišane pretoke kamer na njej. Ko se ohranjevalnik zapre, se povezave s pretoki znova vzpostavijo. To ne vpliva na kamero naprave ali funkcijo »Pretoki kamer«. | nejasen osebek in ime funkcije |
| settings_home_assistant_optimizations | haOptimizationsHint | Povezava v ozadju, začasna ustavitev nadzorne plošče in pretokov kamer, filter posodobitev | začasno se ustavijo pretoki kamer |
| settings_home_assistant_optimizations | haFiltered | Delež filtriranih posodobitev v zadnji minuti: {percent} % ({dropped} od {total}). | odstotek brez odvisnega samostalnika |
| settings_home_assistant_rotation | settingHaRotationPauseSecondsDescription | Ob dotiku se menjavanje za toliko časa ustavi. Vsak nov dotik znova sproži odštevanje. Med glasovno interakcijo je menjavanje vedno ustavljeno do njenega konca. Pri vrednosti 0 dotiki ne ustavijo menjavanja. | pomen, ob dotiku se znova začne odštevanje |
| settings_home_assistant_rotation | settingHaRotationFadeSecondsDescription | Skupno trajanje izginjanja trenutnega in prikazovanja naslednjega pogleda. Nalaganje naslednjega pogleda lahko prehod podaljša, zlasti ob prvem prikazu. | nenaravno |
| settings_home_assistant_rotation | haPauseRemoteHelp | Ob dotiku se menjavanje za toliko časa ustavi. Vsak nov dotik znova sproži odštevanje. Med glasovno interakcijo je menjavanje vedno ustavljeno do njenega konca. Pri vrednosti 0 dotiki ne ustavijo menjavanja. | pomen, ob dotiku se znova začne odštevanje |
| settings_home_assistant_setup | settingHaTokenDescription | Žeton ustvarite v sistemu HA v razdelku Profil → Varnost. | glosar D13, pot v meniju |
| settings_home_assistant_setup | haNotConfigured | URL in žeton sistema Home Assistant nista nastavljena | uskladitev poimenovanja žetonov, ohranjena dvojina |
| settings_home_assistant_setup | haProxyHelp | Povezavo HTTP s sistemom Home Assistant usmeri prek posrednika v aplikaciji, da brskalnik omogoči dostop do mikrofona in drugih funkcij, ki zahtevajo HTTPS. Na voljo samo za naslove HTTP. | glosar D1, usmerja se povezava |
| settings_home_assistant_setup | haProxyRemoteHelp | Povezavo HTTP s sistemom Home Assistant usmeri prek posrednika v aplikaciji, da brskalnik omogoči dostop do mikrofona in drugih funkcij, ki zahtevajo HTTPS. Na voljo samo za naslove HTTP. | glosar D1, usmerja se povezava |
| settings_home_assistant_theme | settingHaThemeDescription | Svetla ali temna tema nadzorne plošče Home Assistant. Nastavite jo lahko tudi z entiteto teme v sistemu Home Assistant. Možnost »Samodejno« upošteva spodnje nastavitve. | jasnejša navedba treh možnosti |
| settings_home_assistant_theme | settingThemeAutoTitle | Prilagodi temo delu dneva | glosar B13, del dneva |
| settings_home_assistant_theme | haThemeHint | Uskladi temo z aplikacijo ali po urniku preklapljaj med svetlo in temno temo | manjka predmet in predlog med |
| settings_home_assistant_user_interface | settingHaDashboardCarouselDescription | Za preklop med pogledi povlecite po nadzorni plošči v levo ali desno. Vlečenje po drsnikih, zemljevidih in karticah z drsenjem ne preklopi pogleda. | pomen, kontrolniki še vedno sprejemajo kretnje |
| settings_home_launcher | settingHomeLauncherEnabledDescription | Aplikacijo Kiosk Satellite nastavi kot začetni zaslon naprave: kiosk se zažene ob vklopu, ob vsakem pritisku na gumb za začetni zaslon pa se vrnete v kiosk. Če se aplikacija večkrat zapored ne zažene, se nastavitev sama izklopi in obnovi prejšnji zaganjalnik. | vrne se uporabnik, ne pritisk gumba |
| settings_home_launcher | settingHomeKeepPinningDescription | Zaslon pripne tudi takrat, ko je aplikacija Kiosk Satellite nastavljena kot začetni zaslon. Na sistemski ravni blokira dostop do nedavnih aplikacij in gumb »Nazaj«. Če aplikacija ni lastnik naprave, se znova prikaže pogovorno okno za potrditev pripenjanja. | pomen, blokiran je dostop do nedavnih aplikacij |
| settings_home_launcher_status | kioskHeld | Kiosk Satellite je začetni zaslon. Kiosk se zažene ob vklopu, ob vsakem pritisku na gumb za začetni zaslon pa se vrnete v kiosk. | vrne se uporabnik, ne pritisk gumba |
| settings_intercom_answer | settingIntercomAnswerModeDescription | Pri možnosti »Zvonjenje« klic sprejmete na zaslonu. Pri možnosti »Samodejno sprejmi« se klic samodejno vzpostavi po zvočnem signalu. | uskladitev imen možnosti in sprejema klica |
| settings_intercom_kiosks | intercomRosterDeviceHelp | Tukaj se prikažejo kioski z vklopljenima možnostma »Oddaljeno upravljanje« in »Najdi druge kioske«. | manjka samostalnik v dvojini |
| settings_intercom_kiosks | intercomRosterRemoteHelp | Kioski se prikažejo na podlagi odkrivanja v omrežju ali shranjenega članstva v floti. Omogočeni morata biti možnosti »Oddaljeno upravljanje« in »Najdi druge kioske«. | ženska dvojina za dve možnosti |
| settings_intercom_talk | settingIntercomHangupKeyDescription | Med klicem s pritiskom na gumb namesto običajnega dejanja končate klic. | nenaravna vezava |
| settings_intercom_talk | settingIntercomHangupVoiceDescription | Med običajnim pogovorom bo kiosk zelo verjetno pomotoma zaznal besedo za ustavitev ali aktivacijsko besedo in končal klic. To možnost omogočite, samo če jo res potrebujete. | pomen, že ena od besed lahko konča klic |
| settings_intercom_talk | settingIntercomAutoAnswerCameraDescription | Ob samodejnem sprejemu videoklica se kamera vklopi. | prevod glagola ob sprejemu klica |
| settings_kiosk_allowed_actions | settingKioskAllowIntercomDescription | Omogoča klicanje drugih kioskov iz menija kioska. | slog, opis dejanja v tretji osebi |
| settings_kiosk_allowed_actions | settingKioskAllowMusicDescription | Odpre spletni vmesnik strežnika Music Assistant. | glosar D1, sklon nosi občno ime |
| settings_kiosk_allowed_actions | settingKioskAllowedAppsDescription | Aplikacije, ki jih zaganjalnik ponuja, ko je vklopljen kioskni način. | pomen, aplikacije v zaganjalniku |

### A07 · Kioskni način, predvajalniki in navigacija

| datoteka | kljuc | popravek | razlog |
|---|---|---|---|
| settings_kiosk_general | settingKioskEnabledDescription | Tablico zaklene v aplikacijo Kiosk Satellite. Namesto s potegom meni odprete s kretnjo za izhod. Z gumbom »Nazaj« ne morete zapustiti kioska. Aktivirajo se spodaj navedene zaščite. | pomen gumba Nazaj |
| settings_kiosk_general | settingKioskStartOnBootDescription | Ob vklopu naprave zažene aplikacijo Kiosk Satellite. V Androidu 10 ali novejšem je za to potrebno dovoljenje »Prikaz čez druge aplikacije«. Android ga zahteva ob prvem vklopu te možnosti. | glosar D1 in ime dovoljenja |
| settings_kiosk_general | settingKioskExitGestureDescription | Meni odprete s hitrimi dotiki kjer koli na zaslonu. Če je nastavljena koda PIN, jo morate pred odprtjem menija vnesti. Pri kretnjah s pridržanjem zadnji dotik pridržite. Če kretnjo za izhod onemogočite, so nastavitve dostopne le prek oddaljenega skrbništva. | jasnejša pogoja za PIN in dostop |
| settings_kiosk_general | settingKioskDisableStatusBarDescription | Z zaščito na zgornjem robu prepreči poteg vrstice stanja navzdol. Potrebno je dovoljenje »Prikaz čez druge aplikacije«. Android ga zahteva ob prvem vklopu te možnosti. | glosar in manjkajoči predmet |
| settings_kiosk_general | settingKioskDisableGlanceActionsTitle | Onemogoči dejanja ob dotiku za »Na prvi pogled« | glosar C07, dejanje ob dotiku |
| settings_kiosk_general | settingKioskDisableGlanceActionsDescription | Ko je vklopljen kioskni način, prezre dejanja ob dotiku entitet v pripomočku »Na prvi pogled«. | glosar C07, dejanje ob dotiku |
| settings_kiosk_permissions | kioskGuardHeld | Ko je zaslon zaščiten, se podokno z obvestili in zaslon nedavnih aplikacij samodejno zapreta. | pomen in dvojina, dva elementa vmesnika |
| settings_kiosk_permissions | kioskGuardMissing | Brez tega dovoljenja podokno z obvestili in zaslon nedavnih aplikacij ostaneta dostopna. V razdelku »Dostopnost« omogočite aplikacijo Kiosk Satellite. | pomen in dvojina, dva elementa vmesnika |
| settings_kiosk_permissions | kioskGuardRemote | Brez tega dovoljenja podokno z obvestili in zaslon nedavnih aplikacij ostaneta dostopna. Na tablici v razdelku »Dostopnost« omogočite aplikacijo Kiosk Satellite. | pomen in dvojina, dva elementa vmesnika |
| settings_lockdown_general | settingLockdownEnabledDescription | Onemogoči uporabo zaslona na dotik, dokler načina zaklepa ne izklopite v sistemu Home Assistant ali s kretnjo za izhod. | nejasen zaimek za način zaklepa |
| settings_lockdown_general | settingLockdownBlackoutDescription | Ko je zaslon zaklenjen, je povsem črn. | nenaravno |
| settings_lockdown_general | settingLockdownAllowVoiceTitle | Dovoli uporabo integracije Voice Satellite | glosar D1, ime integracije v stavku |
| settings_lockdown_general | settingLockdownExitGestureDescription | Način zaklepa izklopite s hitrimi dotiki kjer koli na zaslonu. Če je nastavljena koda PIN kioska, jo morate za odklep vnesti. Pri kretnjah s pridržanjem zadnji dotik pridržite. Če kretnjo za izhod onemogočite, lahko način zaklepa izklopite le prek oddaljenega skrbništva ali sistema Home Assistant. | nejasen pogoj za izklop |
| settings_lockdown_general | lockdownExplanation | Način zaklepa prepreči upravljanje nadzorne plošče in vklopi vse zaščite kiosknega načina, ne da bi spremenil njegove nastavitve. Med zaklepom je zaznavanje aktivacijske besede utišano. Če je zgoraj omogočena zaščita sistemskega vmesnika, sta blokirana tudi podokno z obvestili in zaslon nedavnih aplikacij. Home Assistant prek ESPHome dobi stikalo za način zaklepa. | pomen in dvojina, blokirana sta dva elementa vmesnika |
| settings_lockdown_general | settingLockdownFaceDisableTitle | Za koga se način zaklepa izklopi | sklon možnosti »Nihče« in »Izbrane osebe« |
| settings_lockdown_permissions | lockdownPermissionsSearch | Dovoljenja, potrebna za delovanje zaščit v načinu zaklepa. | nenaravno |
| settings_media_player_airplay | settingAirplaySenderVolumeDescription | S kontrolnikom glasnosti v napravi iPhone, iPad ali Mac uravnavate glasnost predvajanja v tej napravi. Če možnost izklopite, lahko glasnost uravnavate le v tej napravi. | nejasen pogoj za glasnost |
| settings_media_player_airplay | settingAirplaySyncOffsetDescription | Pri negativni vrednosti začne ta naprava zvok predvajati prej, da se uskladi z videom v napravi pošiljatelja. Sprememba učinkuje takoj. | napačen predmet predvajanja |
| settings_media_player_airplay | settingAirplayTakeoverTitle | Dovoli drugemu pošiljatelju, da prevzame predvajanje | manjka predmet |
| settings_media_player_floating | settingSendspinPlayerSizeDescription | Možnost »Kompaktno« prikaže majhno, nevsiljivo okno s trenutno skladbo. Možnost »Veliko s kontrolniki« doda gumbe za prejšnjo in naslednjo skladbo ter za predvajanje in premor. Gumbi so prilagojeni dotiku in upravljajo celotno skupino predvajalnikov. | sklon in naštevanje funkcij gumbov |
| settings_media_player_general | settingSendspinPlayerSourceDescription | Vir, ki ga prikazujeta in upravljata plavajoči predvajalnik in pogled »Zdaj se predvaja«. Izberete lahko to napravo ali drug predvajalnik. | ujemanje in sklon možnosti |
| settings_media_player_general | settingSendspinMaGroupVolumeDescription | Ko spremljani predvajalnik predvaja v skupini, drsnik za glasnost nastavi glasnost celotne skupine. Če je možnost izklopljena, drsnik uravnava samo glasnost tega predvajalnika. | okrnjen pogoj |
| settings_media_player_general | settingSendspinDuckPercentDescription | Med glasovnimi interakcijami in klici interkoma se glasnost glasbe zmanjša na izbrani delež prvotne glasnosti. Nato se povrne na prvotno raven. | pomen, povrne se glasnost |
| settings_media_player_general | settingSendspinEsphomeEntitiesDescription | V sistemu Home Assistant so za spremljani predvajalnik na voljo gumbi za predvajanje, premor ter prejšnjo in naslednjo skladbo. Stanje, naslov, izvajalec in vir so na voljo kot senzorji. | nejasna vezava |
| settings_media_player_general | settingSendspinVolumeKeysGroupDescription | Gumba za glasnost te naprave uravnavata glasnost spremljanega predvajalnika namesto glasnosti naprave. Ko naprava predvaja v skupini, uravnavata glasnost skupine. Izberete lahko, ali to velja le med prikazom pogleda »Zdaj se predvaja« ali ob vsakem predvajanju. | pomen, pogoja sta ločeni možnosti |
| settings_media_player_general | mediaIntro | Plavajoči predvajalnik in pogled »Zdaj se predvaja« se prikažeta le, če izbrani predvajalnik predvaja skladbo ali ima naloženo čakalno vrsto. Če se nič ne predvaja in je čakalna vrsta prazna, se ne prikaže nobeden od njiju. | dvojina, poimenovanje pogleda in jasnejša navezava |
| settings_media_player_lyrics | settingSendspinLyricsFallbackDescription | Če storitev LRCLIB ni dosegljiva, aplikacija poišče besedilo na strežniku Music Assistant. Za to potrebuje povezavo s tem strežnikom. | nenaraven prevod poizvedbe |
| settings_media_player_music_assistant | settingSendspinMaTokenDescription | Dolgotrajni žeton s strežnika Music Assistant (Nastavitve → Uporabniki). Za besedila pesmi zadostuje dostop za branje. Bližnjica v meniju kioska odpre spletni vmesnik s prijavo v račun uporabnika, ki mu pripada žeton. | raba predloga in pomen uporabniške seje |
| settings_media_player_music_assistant | settingSendspinMaHideCloseDescription | Plavajoči gumb za zapiranje lahko prekrije kontrolnike predvajalnika Music Assistant, na primer meni »Zdaj se predvaja«. Brez tega gumba lahko predvajalnik zaprete z gumbom »Nazaj« ali prek menija kioska. | glosar, ime funkcije |
| settings_media_player_now_playing_interface | settingSendspinFullscreenControlsDescription | V pogledu »Zdaj se predvaja« prikaže gumbe za prejšnjo in naslednjo skladbo ter za predvajanje in premor, pa tudi vrstico napredka. Ko so kontrolniki vklopljeni, pogled zaprete z gumbom za zapiranje namesto z dotikom kjer koli na zaslonu. | manjkajoči samostalnik in vezava |
| settings_media_player_now_playing_interface | settingSendspinFullscreenTextScaleDescription | Velikost besedila za naslov skladbe, ime izvajalca, naslov albuma, besedilo pesmi in čakalno vrsto. Velja v obeh postavitvah in ob ohranjevalniku zaslona. Naslovnica se prilagodi, da pusti prostor za besedilo. | velikost besedila imena izvajalca |
| settings_media_player_now_playing_interface | settingSendspinFullscreenLayoutDescription | Pogled »Zdaj se predvaja« razporedi naslovnico, podatke o skladbi in kontrolnike glede na izbrano postavitev. Pri možnosti »Vodoravno« jih razdeli na levo in desno polovico. Pri možnosti »Samo naslovnica« naslovnica zapolni zaslon, podatki in kontrolniki pa se prikažejo za nekaj sekund po dotiku. Če odprete besedilo pesmi ali čakalno vrsto, pogled preklopi na »Navpično«. Ko je prikazan ob ohranjevalniku zaslona, ta nastavitev nima učinka. | napačna dvojina pri alternativah z ali |
| settings_media_player_now_playing_interface | settingSendspinFullscreenDoubleTapDescription | Pogled »Zdaj se predvaja« zaprete z dvojnim dotikom kjer koli v njem. Gumb za zapiranje se ne prikaže. Kadar je pogled prikazan ob ohranjevalniku zaslona, ta nastavitev nima učinka. | nejasno, katera nastavitev se ne upošteva |
| settings_media_player_now_playing_interface | settingSendspinSpeakerPillDescription | Po dotiku zaslona za 5 sekund prikaže izbiro zvočnikov. V trenutno skupino lahko dodate zvočnike ali jih iz nje odstranite. | različna vezava dodajanja in odstranjevanja |
| settings_media_player_now_playing_screensaver | settingSendspinFullscreenPhotoFillDescription | Ko je pogled »Zdaj se predvaja« prikazan ob ohranjevalniku zaslona, ta možnost preglasi nastavitev zapolnitve zaslona s fotografijami. »Privzeto« uporabi nastavitev posameznega ohranjevalnika. »Izklopljeno« prikaže celotno fotografijo med črnima pasovoma. »Pametno« poveča fotografije s podobnim razmerjem stranic, kot ga ima zaslon, preostale pa prikaže na zamegljenem ozadju. »Vedno« poveča vse fotografije in obreže dele, ki segajo čez rob zaslona. | pomen zapolnitve zaslona in primerjava razmerij |
| settings_media_player_picker | mediaSetUpMa | Nastavite strežnik Music Assistant, da se prikažejo njegovi predvajalniki. | glosar D1 |
| settings_media_player_picker | mediaSetUpHa | Povežite se s sistemom Home Assistant, da se prikažejo njegovi predvajalniki medijev. | glosar D1 in vezava |
| settings_media_player_picker | mediaNotificationAccessRemote | Brez tega Android ne navede nobene seje medijev, zato »Zdaj se predvaja« ne more spremljati aplikacij, ki v tej napravi predvajajo medije. Zaslon za odobritev se prikaže na tablici. | manjka predmet predvajanja |
| settings_media_player_sendspin | settingSendspinEnabledDescription | To napravo spremeni v sinhroniziran predvajalnik Sendspin. Na strežniku Music Assistant se prikaže pod imenom naprave in predvaja glasbo usklajeno z vsemi drugimi zvočniki Sendspin. | pomen, sinhronizirano je predvajanje |
| settings_media_player_sendspin | settingSendspinSyncOffsetDescription | Pri negativni vrednosti začne ta naprava zvok predvajati prej. To pomaga pri zvočnikih, ki zaostajajo za skupino (Bluetooth). Zamik nastavite po posluhu. Sprememba učinkuje takoj. | napačen predmet predvajanja |
| settings_media_player_sendspin | settingSendspinGroupVolumeDescription | Ko ta naprava predvaja v skupini, drsnik za glasnost nastavi glasnost celotne skupine. Če je možnost izklopljena, drsnik uravnava samo glasnost te naprave. Potrebuje povezavo s strežnikom Music Assistant. | okrnjen pogoj |
| settings_media_player_sendspin | settingSendspinRequirePairingDescription | Na tej napravi lahko predvajajo samo seznanjeni strežniki Sendspin. Preden to vklopite, predvajalnik seznanite na strežniku Music Assistant. | raba predloga ob strežniku |
| settings_media_player_sonos | settingSendspinSonosGroupVolumeDescription | Ko spremljani prostor predvaja v skupini, drsnik za glasnost nastavi glasnost celotne skupine. Če je možnost izklopljena, drsnik uravnava samo glasnost tega prostora. | okrnjen pogoj |
| settings_media_player_sonos | mediaSonosDiscoveryEmpty | V tem omrežju se ni odzval noben zvočnik. Dodajte zvočnik po naslovu. | nejasen osebek |
| settings_media_player_sonos | mediaSonosAddressHelp | Omrežni naslov zvočnika. Na podlagi tega naslova se doda celotno gospodinjstvo. | nejasen zaimek |
| settings_menu | settingsMenuFleetSummary | Vodenje drugih kioskov ali sledenje drugim kioskom | manjka predmet sledenja |
| settings_menu | settingsMenuOverviewSummary | Zaslon in Hitri kontrolniki | glosar C09, ime funkcije |
| settings_menu | settingsMenuOverviewHeadlessSummary | Stanje in Hitri kontrolniki | glosar C09, ime funkcije |
| settings_navigation | settingNavStyleDescription | »Klasično« ohrani meni kioska, osvežitev s potegom navzdol in vrtiljak nadzorne plošče. Pri navigaciji Compass z vlečenjem preklapljate med pogledi, razporejenimi v križ. | glosar D1 |
| settings_navigation | compassLayoutViewsHint | Na vsaki strani največ dva pogleda. Dodate lahko več pogledov nadzorne plošče Home Assistant in po enega od vsake druge vrste. Pogled zamenjate tako, da se ga dotaknete. To velja tudi za osrednji pogled. | besedni red |
| settings_navigation | nativeDashboardsReplaceText | Pogledi, kartice in zasidrane vrstice iz datoteke nadomestijo obstoječe na tej nadzorni plošči. Ime in povezava ostaneta nespremenjena, zato nadzorna plošča ohrani svoje mesto ob zagonu, pri menjavanju pogledov in v navigaciji Compass. | raba predloga ob nadzorni plošči in dvojina |
| settings_navigation | nativeDashboardsVacuumHint | Sesalnik z gumbi ter prikazom stanja baterije in hitrosti ventilatorja | prikaže se stanje baterije |
| settings_navigation | nativeDashboardsPillHint | Zaobljen gumb s podgumbi za vklop in izklop ali za nastavitev ravni z vlečenjem. | naravnejši opis kontrolnika |

### A08 · Kartice in izvorne nadzorne plošče

| datoteka | kljuc | popravek | razlog |
|---|---|---|---|
| settings_navigation | nativeDashboardsSwipeHint | Več kartic na istem mestu. Z vlečenjem se pomikate od ene do druge. | nejasna navezava |
| settings_navigation | nativeDashboardsTabsHint | Kartice pod vrstico zavihkov. Naenkrat je prikazana vsebina enega zavihka. | pomen, vsebina enega zavihka |
| settings_navigation | nativeDashboardsMiniGraphHint | Črtni prikaz odčitkov senzorjev skozi čas | graf prikazuje odčitke |
| settings_navigation | nativeDashboardsClockWeatherHint | Ura, trenutno vreme in napoved za prihodnje dni | manjka pomen napovedi |
| settings_navigation | nativeDashboardsTileHint | Katera koli entiteta s funkcijami, kot sta nastavitev svetlosti in upravljanje senčila z gumbi. | napačna dvojina pri različnih zgledih |
| settings_navigation | nativeDashboardsThermostatHint | Vrtljivi gumb za upravljanje entitete klimatske naprave. | izpuščena entiteta |
| settings_navigation | nativeDashboardsGlanceHint | Entitete so prikazane druga ob drugi, vsaka s svojo ikono in stanjem. | jasno ujemanje in besedni red |
| settings_navigation | nativeDashboardsDigitalClockHint | Čas z velikimi števkami | števke na digitalni uri |
| settings_navigation | nativeDashboardsEnergyFlowHint | Trenutna moč prenosa med omrežjem, sončno elektrarno, baterijo in domom | nenaravna tehnična zveza |
| settings_navigation | nativeDashboardsEnergyGridNote | Pri odjemu iz omrežja je moč pozitivna, pri oddaji v omrežje pa negativna. Če senzor prikazuje obrnjena predznaka, vklopite »Obrni smer«. Če ima števec za vsako smer svoj senzor, drugega izberite pri možnosti »Moč v omrežje«. | jasnejša razlaga predznaka in dveh senzorjev |
| settings_navigation | nativeDashboardsEnergyColorFromGrid | Barva za odjem iz omrežja | nejasna smer prenosa |
| settings_navigation | nativeDashboardsEnergyColorToGrid | Barva za oddajo v omrežje | nejasna smer prenosa |
| settings_navigation | nativeDashboardsEnergyBatteryNote | Med praznjenjem baterije je moč pozitivna, med polnjenjem pa negativna. Če senzor prikazuje obrnjena predznaka, vklopite »Obrni smer«. Če ima baterija za vsako smer svoj senzor, drugega izberite pri možnosti »Moč med polnjenjem«. | jasnejša razlaga predznaka in dveh senzorjev |
| settings_navigation | nativeDashboardsEnergyIdleLines | Črte pri ničelni moči | pomen, črte v diagramu |
| settings_navigation | nativeDashboardsEnergyKiloFrom | Prag za prikaz v kW | jasnejša oznaka praga |
| settings_navigation | nativeDashboardsEnergyMaxPower | Moč pri največji hitrosti pik | pomen, nastavlja se moč |
| settings_navigation | nativeDashboardsEnergyPeriodNote | Možnost »Zdaj« prikaže trenutne odčitke posameznih senzorjev. Za druga obdobja se prikaže količina energije, ki so jo senzorji v izbranem obdobju izmerili v Wh ali kWh. | razlika med trenutnim odčitkom in energijo v obdobju |
| settings_navigation | settingNativeDashboardsCarouselDescription | Za preklop med pogledi povlecite po izvorni nadzorni plošči. Vlečenje po drsnikih, vrtljivih gumbih, zemljevidih in karticah z drsenjem ne preklopi pogleda. | pomen, običajne kretnje ostanejo na voljo |
| settings_navigation | nativeDashboardsCreatedOn | Velikost zaslona ob ustvarjanju | prikazana je velikost zaslona |
| settings_navigation | nativeDashboardsSizeHint | Velikosti so podane v logičnih slikovnih pikah. Izračunate jih tako, da število slikovnih pik zaslona delite z merilom prikaza. | pomen, deli se število slikovnih pik |
| settings_navigation | nativeDashboardsSizeThisKiosk | Velikost zaslona tega kioska: {size} ({pixels}). | gre za zaslon, ne mere kioska |
| settings_navigation | nativeDashboardsDiscardChangedElsewhere | Sprememb ni mogoče zavreči, ker je bila nadzorna plošča med to sejo urejanja spremenjena tudi drugje. | nenaravno |
| settings_navigation | nativeDashboardMoreInfoFailed | Tega ni bilo mogoče prikazati. Za zapiranje se dotaknite zaslona. | predmet dotika |
| settings_navigation | nativeDashboardsTemplateSmallHint | Manj kartic v večjem formatu za 8-palčni zaslon. | pomen, manj kartic večje velikosti |
| settings_navigation | nativeDashboardsExportText | ID-je vključite, če želite nadzorno ploščo na svojih kioskih ali iz varnostne kopije obnoviti v sedanji obliki. Če jo želite deliti, jih izpustite. V tem primeru je na vsaki kartici navedena le potrebna vrsta entitete. Kdor nadzorno ploščo uvozi, nato izbere entitete iz svojega doma. Vnesena imena in naslovi v obeh primerih ostanejo v datoteki. | nejasni zaimki pri uvozu |
| settings_navigation | nativeDashboardsFromTemplateEntitiesHint | Uporablja vaše entitete iz sistema Home Assistant in se prilagodi zaslonu. | uskladitev poimenovanja entitet |
| settings_navigation | nativeDashboardsReturnWhenIdle | Vrni se ob nedejavnosti | povratni glagol |
| settings_navigation | nativeDashboardsVisibility | Vidnost | glosar C04, vidnost elementov vmesnika |
| settings_navigation | nativeDashboardsCodeMissingKey | Manjka obvezni ključ. Vnesite enega: {keys}. | pomen, pri več ključih zadostuje eden |
| settings_navigation | nativeDashboardsCodeWrongDomain | Za kartico vrste {type} izberite entiteto ustrezne domene. Dovoljene domene: {domains}. | pomen, ena entiteta in seznam dovoljenih domen |
| settings_navigation | nativeDashboardsCodeStillUsed | S to spremembo boste odstranili cilj »{target}«, na katerega vodijo povezave z drugih delov nadzorne plošče. Najprej popravite te povezave v kodi nadzorne plošče. | nejasen zaimek za cilj povezave |
| settings_navigation | nativeDashboardsCodeEarlier | Že obstoječe težave na tej nadzorni plošči: {count} | raba predloga ob nadzorni plošči |
| settings_navigation | nativeDashboardsGridHint | Kartice v vrsticah z enako širokimi stolpci, združene v eno kartico. | pomen, enako široki stolpci |

### A09 · Zaslon, zvok in ohranjevalnik zaslona

| datoteka | kljuc | popravek | razlog |
|---|---|---|---|
| settings_screen_audio_adaptive_brightness | settingAdaptiveUseEntityDescription | Raven svetlobe v prostoru odčita s senzorja v sistemu Home Assistant. | naravnejši opis odčitavanja |
| settings_screen_audio_adaptive_brightness | settingAdaptiveDarkLuxDescription | Če je raven svetlobe enaka tej vrednosti ali nižja, je svetlost zaslona najmanjša. | nenaravna mejna vrednost |
| settings_screen_audio_adaptive_brightness | settingAdaptiveBrightLuxDescription | Če je raven svetlobe enaka tej vrednosti ali višja, je svetlost zaslona največja. | nenaravna mejna vrednost |
| settings_screen_audio_adaptive_brightness | screenAudioLuxLast | {lux} lx (zadnji znani odčitek) | manjka samostalnik |
| settings_screen_audio_adaptive_volume | settingAdaptiveVolumeDescription | Z mikrofonom spremlja hrup v prostoru in znižuje glasnost, ko postaja tišje. | pomen, mikrofon zaznava hrup |
| settings_screen_audio_adaptive_volume | settingAdaptiveVolumeCurveSliderDescription | Glasnost pri posamezni ravni hrupa v prostoru, izražena v odstotkih vrednosti ustreznega drsnika v razdelku »Zaslon in zvok«. | odstotek se nanaša na nastavljeno vrednost |
| settings_screen_audio_adaptive_volume | screenAudioVolumeCurveSliderHint | Točko povlecite ali se je dotaknite za vnos natančnih vrednosti. Odstotki se nanašajo na drsnike glasnosti pomočnika, medijev in interkoma v razdelku »Zaslon in zvok«. Pri 100 % glasnost ustreza nastavitvi drsnika, pri 50 % pa polovici nastavljene vrednosti. | jasnejša razlaga deležev |
| settings_screen_audio_devices | settingAudioMicDeviceDescription | Mikrofon za zajem zvoka pri zaznavanju aktivacijske besede in glasovnih izmenjavah. | napačna dvojina in glosar B15 |
| settings_screen_audio_devices | settingAudioSpeakerDeviceDescription | Izhod za zvoke integracije Voice Satellite. Za predvajanje medijev se uporablja sistemski zvočni izhod. | pomen zvočnega izhoda |
| settings_screen_audio_equalizer | settingEqualizerBand3Description | Srednji toni. V tem območju je večina frekvenc človeškega glasu. | nenaravna zveza |
| settings_screen_audio_microphone | settingMicSoftwareEchoCancellationDescription | Iz zvoka mikrofona odstrani zvoke kioska, da jih mehanizem za zaznavanje aktivacijske besede in pomočnik ne zaznata. Možnost pustite vklopljeno, razen če zaradi nje mikrofon z lastnim odpravljanjem odmeva zveni slabše. | pomen, zvok obdelujeta mehanizem in pomočnik |
| settings_screen_audio_microphone | settingMicNoiseSuppressionDescription | Odstrani šum iz zvoka mikrofona. Ker dušenje spremeni vhodni zvok za zaznavanje aktivacijske besede, ga vklopite, če mikrofon šumi. | zaznavanje ne sliši |
| settings_screen_audio_microphone | settingMicGainDbDescription | Pred obdelavo ojača ali oslabi signal mikrofona. V preizkusu aktivacijske besede naj bo raven približno 0,05. Preveliko ojačanje popači govor in poslabša zaznavanje. | ojača se signal in ohrani decimalna vejica |
| settings_screen_audio_microphone | screenAudioMicrophoneLevelHelp | Govorite z mesta, kjer uporabljate napravo. Ojačanje nastavite tako, da raven pri običajnem govoru doseže vrh približno na koncu zelenega območja. | pomen vrha in približne ravni |
| settings_screen_audio_screen | settingScreenOrientationDescription | Nastavi stalno usmerjenost zaslona. To možnost uporabite, če naprava nima senzorja vrtenja ali če je nameščena tako, da senzor napačno zazna njeno usmerjenost. | nenaravna zveza in nejasen zaimek |
| settings_screen_audio_screen | settingScreenHideStatusBarDescription | Če želite na vrhu zaslona ohraniti uro in ikone obvestil, to možnost izklopite. Kioskni način vedno skrije vrstico stanja. | nejasen zaimek za vrstico |
| settings_screen_audio_screen | settingScreenHideNavigationBarDescription | Če želite na zaslonu ohraniti gumbe za krmarjenje in na tablicah tudi opravilno vrstico, to možnost izklopite. Kioskni način vedno skrije vrstico za krmarjenje. | nejasen zaimek za vrstico |
| settings_screen_audio_screen | screenAudioBrightnessFallback | Svetlost se prilagaja le v aplikaciji | pomen nadomestne nastavitve |
| settings_screen_audio_screen | screenAudioAlwaysOnClock | Na tej napravi ostane vidna zatemnjena ura | nenaravno |
| settings_screen_audio_volume | settingMediaVolumeDescription | Glasnost glasbe in videa je določena kot delež glavne glasnosti. Ko v vmesniku strežnika Music Assistant spremenite glasnost predvajalnika Sendspin, se ta drsnik premakne. | pomen premika drsnika |
| settings_screen_audio_volume | screenAudioMasterHelp | Glasnost naprave. Glasnosti medijev, interkoma in pomočnika se spreminjajo sorazmerno z njo. | razmerje do glavne glasnosti |
| settings_screensaver_celestial | settingScreensaverCelestialLocationDescription | Kraj opazovanja neba. | nenaraven trpnik |
| settings_screensaver_celestial | settingScreensaverCelestialLargeMoonDescription | Luno nariše v trikratni velikosti, Sonce pa v dvakratni, da je Lunina mena jasneje vidna. | različen spol in faktor povečave |
| settings_screensaver_celestial | settingScreensaverCelestialControlCoordinatesDescription | Prikaže zemljepisno širino in dolžino kraja opazovanja neba. | napačna ednina ob dveh koordinatah |
| settings_screensaver_celestial | settingScreensaverCelestialControlFovDescription | V stopinjah prikaže, kolikšen del neba zajema zaslon. | besedni red |
| settings_screensaver_celestial | settingScreensaverCelestialControlTimeDescription | Prikaže čas, ki mu ustreza prikaz neba, po pospešenem predvajanju pa tudi gumb »Zdaj«. | pomen prikazanega časa |
| settings_screensaver_celestial | settingScreensaverCelestialControlTimelapseDescription | Pospeši čas, da lahko opazujete vrtenje neba. Hitrost spremenite z dotikom. | predmet dotika |
| settings_screensaver_celestial | settingScreensaverCelestialControlMoonPhaseDescription | Prikaže Lunino meno in delež osvetljene površine Lune. | vzporedna zgradba |
| settings_screensaver_celestial | screensaverCelestialLocationHaEntity | Entiteta sistema Home Assistant | uskladitev poimenovanja entitet |
| settings_screensaver_celestial | screensaverCelestialLocationGrantMissing | Brez tega dovoljenja ni mogoče prebrati podatkov iz sprejemnika GPS in določiti lokacije za prikaz neba. | pomen manjkajočega dovoljenja |
| settings_screensaver_celestial | screensaverCelestialLocationGrantReady | Prikaz neba se lahko prilagaja položaju, ki ga določi sprejemnik GPS. | pomen, položaj določa prikaz neba |
| settings_screensaver_celestial | screensaverCelestialDoubleTapHint | Za zapiranje se dvakrat dotaknite zaslona | manjka predmet ob glagolu dotakniti se |
| settings_screensaver_celestial | celestialMoonWaxingGibbous | Naraščajoča izbočena luna | pomen, izbočena faza med prvim krajcem in ščipom |
| settings_screensaver_celestial | celestialMoonWaningGibbous | Upadajoča izbočena luna | pomen, izbočena faza med ščipom in zadnjim krajcem |
| settings_screensaver_celestial | celestialMoonWaningCrescent | Upadajoči srp | uskladitev z upadanjem lune |
| settings_screensaver_clock | settingScreensaverClockVerticalDescription | Na pokončnih zaslonih prikaže ure nad minutami. | odvečna vejica in besedni red |
| settings_screensaver_clock | screensaverRefreshError | Vnesite celo število minut od 0 do 1440 | jasnejša omejitev na celo število |
| settings_screensaver_clock | screensaverNightTurnOffWarning | Ko se zaslon povsem izklopi, tablica sama prevzame nadzor nad porabo energije. Pri številnih modelih z Androidom se takrat pojavijo težave. Wi-Fi lahko preide v stanje spanja ali pa se povezava prekine. Entitete v sistemu Home Assistant lahko postanejo nedosegljive, aplikacija lahko izgubi dostop do kamere, nekateri modeli pa povsem ustavijo aplikacije v ozadju. Ko je zaslon izklopljen, nekateri senzorji svetlobe prenehajo sporočati izmerjene vrednosti. Zato se zaslon morda ne bo samodejno vklopil, ko bo v prostoru svetleje. Delovanje je odvisno od proizvajalca.\n\nZanesljiveje je izbrati možnost »Namesto tega uporabi črn zaslon«. Zaslon je videti enako temen, aplikacija pa ohrani popoln nadzor. | naravnejše opozorilo, uskladitev z opisom izklopa zaslona |
| settings_screensaver_face_detection | settingScreensaverDismissOnFaceDescription | Zaslon se zbudi, ko nekdo pogleda proti kiosku. Samo gibanje ne zadostuje. Kamera deluje le med prikazom ohranjevalnika zaslona. OPOZORILO: Obraz mora biti osvetljen. Za čas, ko je temno, namesto tega načrtujte zaznavanje gibanja. | pomen, samo gibanje ni dovolj |
| settings_screensaver_face_detection | screensaverDetectionMotionPrecedence | Možnost »Zapri ob gibanju« je vklopljena in ima prednost. Zaznavanje obraza miruje, dokler te možnosti ne izklopite. | nejasno, katero možnost je treba izklopiti |
| settings_screensaver_face_detection | settingScreensaverFaceLightDescription | Vklopi luč, če je obraz osebe, ki gleda proti kiosku, preslabo osvetljen za prepoznavanje. | proti kiosku gleda oseba |
| settings_screensaver_general | settingScreensaverEnabledDescription | Po obdobju nedejavnosti zatemni zaslon ali skrije vso vsebino. | pomen praznega zaslona |
| settings_screensaver_general | settingScreensaverDimLevelDescription | Svetlost zaslona med zatemnitvijo. | nedokončana vezava glagola |
| settings_screensaver_general | screensaverDimWarning | OPOZORILO: Pri zatemnitvi ostane nadzorna plošča vidna. Optimizacija »Med delovanjem ohranjevalnika zaslona začasno ustavi nadzorno ploščo« se zato ne uporabi. Nadzorna plošča še naprej obremenjuje procesor in grafični procesor ter porablja energijo baterije. | uskladitev imena nastavitve in obremenitve procesorjev |
| settings_screensaver_general | screensaverScreenOffWarning | Ko se zaslon povsem izklopi, tablica sama prevzame nadzor nad porabo energije. Pri številnih modelih z Androidom se takrat pojavijo težave. Wi-Fi lahko preide v stanje spanja ali pa se povezava prekine. Entitete v sistemu Home Assistant lahko postanejo nedosegljive, aplikacija lahko izgubi dostop do kamere, nekateri modeli pa povsem ustavijo aplikacije v ozadju. Delovanje je odvisno od proizvajalca.\n\nZanesljiva možnost je, da izberete ohranjevalnik zaslona »Črn zaslon« in pustite to nastavitev na 0. Zaslon je videti enako temen, aplikacija pa ohrani popoln nadzor. | nenaravni izrazi in jasnejše opozorilo |
| settings_screensaver_general | settingScreensaverNativeDashboardDoubleTapDescription | Z enojnim dotikom upravljate nadzorno ploščo. Ohranjevalnik zaslona ostane odprt. | jasnejše razlikovanje med dotikom in zapiranjem |
| settings_screensaver_general | settingScreensaverDashboardDoubleTapDescription | Z enojnim dotikom upravljate nadzorno ploščo. Ohranjevalnik zaslona ostane odprt. | jasnejše razlikovanje med dotikom in zapiranjem |

### A10 · Fotografije, albumi in pogledi kamer

| datoteka | kljuc | popravek | razlog |
|---|---|---|---|
| settings_screensaver_glance_appearance | settingScreensaverGlanceFontWeightDescription | Debelina pisave v vrstici. Pri možnosti »Privzeto« so imena izpisana navadno, vrednosti pa polkrepko. | debelina pisave in besedni red |
| settings_screensaver_glance_appearance | settingScreensaverGlanceHideNamesDescription | Prikaže le ikono in povečano vrednost. | ponavljanje |
| settings_screensaver_glance | settingScreensaverGlanceTapSoundVolumeDescription | Glasnost zvoka ob dotiku kot delež glasnosti medijev. | delež glasnosti |
| settings_screensaver_glance | settingScreensaverGlanceFacePeopleDescription | Izberite, kdo lahko izvaja dejanja ob dotiku. Če ni izbran nihče, jih lahko izvaja vsaka prepoznana oseba. | okrnjen drugi stavek |
| settings_screensaver_immich_connection | screensaverMediaServerError | Odgovor strežnika ({status}): {error} | vezava odgovora in kode |
| settings_screensaver_immich_filters | settingScreensaverImmichTakenToDescription | Preskoči medije, posnete po tem datumu. Izbrani datum je še vključen. | jasnejša vključitev mejnega datuma |
| settings_screensaver_immich_metadata | settingScreensaverImmichMetadataDescription | Prikaz albuma, datuma, podatkov o fotoaparatu in lokacije na posnetku. | nenaravna raba predloga |
| settings_screensaver_immich_metadata | settingScreensaverImmichMetadataScaleDescription | Velikost besedila s podatki o fotografiji prilagodi velikosti zaslona. | spreminja se velikost besedila |
| settings_screensaver_immich_metadata | settingScreensaverImmichVignetteStrengthDescription | Stopnja zatemnitve ozadja za podatki, da so ti berljivi tudi na svetlih fotografijah. Vrednost 0 izklopi zatemnitev. | nenaravno in nejasen zaimek |
| settings_screensaver_immich_slideshow | settingScreensaverImmichFillDescription | »Izklopljeno« prikaže celotno fotografijo med črnima pasovoma. »Pametno« poveča fotografije s podobnim razmerjem stranic, kot ga ima zaslon, preostale pa prikaže na zamegljenem ozadju. »Vedno« poveča vse fotografije in obreže dele, ki segajo čez rob zaslona. | primerjava razmerij stranic in jasnejši opis obrezovanja |
| settings_screensaver_immich_slideshow | settingScreensaverImmichCropFacesDescription | Pri obrezovanju fotografij za zapolnitev zaslona ostanejo vidni obrazi, ki jih je zaznal strežnik Immich. Za to je potrebno dovoljenje face.read. | nenaravno, pogoj za zaznavanje obrazov |
| settings_screensaver_immich_slideshow | settingScreensaverImmichPairLandscapeDescription | Dve ležeči fotografiji prikaže eno nad drugo, da zapolnita pokončni zaslon. | usmerjenost zaslona in dvojina |
| settings_screensaver_immich_slideshow | settingScreensaverImmichEdgeTapsDescription | Z dotikom leve petine zaslona prikažete prejšnji diapozitiv, z dotikom desne pa naslednjega. Ohranjevalnik zaslona ostane odprt. | jasna povezava med robom in smerjo |
| settings_screensaver_immich_source | screensaverMediaNoAlbums | Še ni albumov. Najprej ustvarite album v aplikaciji Immich. | napačno število zaimka |
| settings_screensaver_media_camera | settingScreensaverCameraViewsDescription | Pogledi kamer v vrstnem redu, v katerem jih prikazuje ohranjevalnik zaslona. | nenaraven vrstni red |
| settings_screensaver_media_camera | settingScreensaverCameraMuteDescription | Vsi pogledi ostanejo brez zvoka, tudi če je v pogledu samo ena kamera. | uskladitev osebka |
| settings_screensaver_media_camera | screensaverMediaNoCameras | V noben pogled še ni dodana kamera. Kamero dodajte v razdelku »Pretoki kamer«. | ponavljanje |
| settings_screensaver_media_camera | screensaverMediaNoCamerasRemote | V noben pogled še ni dodana kamera | ponavljanje |
| settings_screensaver_media_gallery | settingScreensaverGalleryFillDescription | »Izklopljeno« prikaže celotno fotografijo med črnima pasovoma. »Pametno« poveča fotografije s podobnim razmerjem stranic, kot ga ima zaslon, preostale pa prikaže na zamegljenem ozadju. »Vedno« poveča vse fotografije in obreže dele, ki segajo čez rob zaslona. | primerjava razmerij stranic in jasnejši opis obrezovanja |
| settings_screensaver_media_gallery | settingScreensaverGalleryEdgeTapsDescription | Z dotikom leve petine zaslona prikažete prejšnji diapozitiv, z dotikom desne pa naslednjega. Ohranjevalnik zaslona ostane odprt. | jasna povezava med robom in smerjo |
| settings_screensaver_media_gallery | screensaverMediaPickOnDevice | Nič še ni izbrano. Izbiro opravite v napravi. | manjka predmet |
| settings_screensaver_media_home_assistant | settingScreensaverMediaShuffleDescription | Vsebino mape predvaja v naključnem vrstnem redu. | predvaja se vsebina mape |
| settings_screensaver_media_home_assistant | settingScreensaverMediaFillDescription | »Izklopljeno« prikaže celotno fotografijo med črnima pasovoma. »Pametno« poveča fotografije s podobnim razmerjem stranic, kot ga ima zaslon, preostale pa prikaže na zamegljenem ozadju. »Vedno« poveča vse fotografije in obreže dele, ki segajo čez rob zaslona. | primerjava razmerij stranic in jasnejši opis obrezovanja |
| settings_screensaver_media_home_assistant | settingScreensaverMediaEdgeTapsDescription | Z dotikom leve petine zaslona prikažete prejšnji diapozitiv, z dotikom desne pa naslednjega. Ohranjevalnik zaslona ostane odprt. | jasna povezava med robom in smerjo |
| settings_screensaver_media_home_assistant | settingScreensaverMediaMetadataDescription | Datum in podatki o fotoaparatu na fotografiji. | raba predloga ob fotografiji |
| settings_screensaver_media_home_assistant | settingScreensaverMediaMetadataScaleDescription | Velikost besedila s podatki o fotografiji prilagodi velikosti zaslona. | spreminja se velikost besedila |
| settings_screensaver_media_home_assistant | settingScreensaverMediaVignetteStrengthDescription | Stopnja zatemnitve ozadja za podatki, da so ti berljivi tudi na svetlih fotografijah. Vrednost 0 izklopi zatemnitev. | nenaravno in nejasen zaimek |
| settings_screensaver_media_local | settingScreensaverLocalShuffleDescription | Vsebino mape prikazuje v naključnem vrstnem redu namesto po imenu. | prikazuje se vsebina mape |
| settings_screensaver_media_local | settingScreensaverLocalFillDescription | »Izklopljeno« prikaže celotno fotografijo med črnima pasovoma. »Pametno« poveča fotografije s podobnim razmerjem stranic, kot ga ima zaslon, preostale pa prikaže na zamegljenem ozadju. »Vedno« poveča vse fotografije in obreže dele, ki segajo čez rob zaslona. | primerjava razmerij stranic in jasnejši opis obrezovanja |
| settings_screensaver_media_local | settingScreensaverLocalEdgeTapsDescription | Z dotikom leve petine zaslona prikažete prejšnji diapozitiv, z dotikom desne pa naslednjega. Ohranjevalnik zaslona ostane odprt. | jasna povezava med robom in smerjo |
| settings_screensaver_media_local | settingScreensaverLocalMetadataDescription | Datum in podatki o fotoaparatu na fotografiji. | raba predloga ob fotografiji |
| settings_screensaver_media_local | settingScreensaverLocalMetadataScaleDescription | Velikost besedila s podatki o fotografiji prilagodi velikosti zaslona. | spreminja se velikost besedila |
| settings_screensaver_media_local | settingScreensaverLocalVignetteStrengthDescription | Stopnja zatemnitve ozadja za podatki, da so ti berljivi tudi na svetlih fotografijah. Vrednost 0 izklopi zatemnitev. | nenaravno in nejasen zaimek |
| settings_screensaver_media_url | settingScreensaverUrlIntervalDescription | Kako dolgo je prikazana fotografija pred naslednjim prenosom slike. | nenaravno |
| settings_screensaver_motion_detection | settingScreensaverDismissOnMotionDescription | Spremlja sliko kamere in zbudi zaslon, ko se kdo približa. Kamera deluje le med prikazom ohranjevalnika zaslona. | naravnejši časovni pogoj |
| settings_screensaver_person_detection | settingScreensaverDismissOnPersonDescription | Med prikazom ohranjevalnika zaslona spremlja podatke senzorja osebe v napravi in zbudi zaslon, ko je pred napravo oseba. Zahteva spodaj navedeno dovoljenje »Dostop do dnevnikov«. | naravnejši časovni pogoj in odčitavanje senzorja |
| settings_screensaver_person_detection | screensaverDetectionAiLoggingOn | Vklopljeno. Podatki o prisotnosti se posodobijo v nekaj sekundah in vključujejo število oseb. | pomen posodobitve podatkov |
| settings_screensaver_person_detection | screensaverDetectionAiLoggingOff | V storitvi UI podjetja Meta vklopite možnost »Enable AI logging«, da se bodo podatki o prisotnosti posodobili v nekaj sekundah in vključevali število oseb. Nastavitev ostane vklopljena tudi po vnovičnem zagonu. | pomen posodobitve podatkov in zunanje ime |
| settings_screensaver_person_permissions | screensaverDetectionReadable | Podatke senzorja osebe v napravi je mogoče prebrati. | berejo se podatki |
| settings_screensaver_proximity_detection | settingScreensaverDismissOnProximityDescription | Med prikazom ohranjevalnika zaslona spremlja senzor bližine in zbudi zaslon, ko se napravi kaj približa. Ta funkcija ne deluje v napravah, ki imajo samo senzorje za klice (»palm«, »touch«). | omejitev velja za funkcijo, ne za napravo |
| settings_screensaver_schedule | settingScreensaverScheduleDescription | Ob vsaki nastavljeni uri se vklopi ohranjevalnik zaslona, izbran za čas od te ure naprej. | pomen urnika |
| settings_screensaver_weather_mood | settingScreensaverWeatherEntityDescription | Vremenska entiteta v sistemu Home Assistant določa animirani prizor. Za prikaz dneva, zore, mraka in noči se uporabljajo podatki entitete sun.sun. Če niso na voljo, se uporabi lokalni čas. | jasnejši opis nadomestnega vira časa |
| settings_screensaver_weather_mood | settingScreensaverWeatherBarTitlesDescription | Nad vsako vrednostjo prikaže naziv odčitka. Če je možnost izklopljena, so vrednosti izpisane z enako veliko pisavo kot temperatura. | pomen, velikost pisave |

### A11 · Pripomočki, opravila in glasovne seje

| datoteka | kljuc | popravek | razlog |
|---|---|---|---|
| settings_screensaver_website | settingScreensaverWebsiteDoubleTapDescription | Z enojnim dotikom upravljate spletno stran. Ohranjevalnik zaslona ostane odprt. | pomen enojnega dotika |
| settings_screensaver_widget_editor | screensaverOverlayClockNote | Skrito pri slogu »Digitalna ura« in načinu »Pretoki kamer«. | razlika med slogom ure in načinom ohranjevalnika zaslona |
| settings_screensaver_widget_editor | screensaverOverlayVisibleStatesHelp | Vrednosti, pri katerih naj se pripomoček prikaže, ločite z vejicami. Če želite pripomoček pri določeni vrednosti skriti, pred vrednost vnesite klicaj (!). Če polje pustite prazno, bo pripomoček vedno prikazan. | ponavljanje in jasnejša navodila za vnos |
| settings_screensaver_widgets | settingScreensaverWidgetFontDescription | Pisava za vse pripomočke. Za posamezen pripomoček lahko izberete drugo pisavo. | nenaraven osebek |
| settings_screensaver_widgets | settingScreensaverWidgetFontWeightDescription | Debelina pisave za vse pripomočke. Pri možnosti »Privzeto« vsaka vrstica ohrani svojo debelino pisave. Za posamezen pripomoček lahko izberete drugo debelino. | nenaraven osebek |
| settings_screensaver_widgets | settingScreensaverVignetteStrengthDescription | Stopnja zatemnitve ozadja za pripomočki, da so ti berljivi tudi na svetlih fotografijah. Vrednost 0 izklopi zatemnitev. | nenaravna zveza |
| settings_search | settingsSearchEmpty | Za iskalni niz »{query}« ni ujemajočih se nastavitev. | izgovor predloga je odvisen od iskalnega niza |
| settings_search_extras | searchIntercomKiosks | Znani kioski in podatek o tem, kateri lahko sprejmejo klic. | nevzporedno naštevanje |
| settings_search_extras | searchHaValidate | Preverite veljavnost naslova URL in žetona v svojem sistemu Home Assistant. | pomen preverjanja |
| settings_search_extras | searchHaProxy | Če sistem Home Assistant uporablja navaden HTTP, do njega dostopajte prek varnega posrednika v aplikaciji. | glosar D1 in naravnejša zveza |
| settings_search_extras | searchKioskPermissions | Dovoljenja, potrebna za delovanje zaščit kiosknega načina in načina zaklepa. | nenaraven opis dovoljenj |
| settings_search_extras | searchMasterVolume | Glasnost naprave, glede na katero drsnika določata glasnost medijev in pomočnika. | pomen razmerja med glasnostmi |
| settings_todo | settingTodoAllowDeleteDescription | Doda gumba »Izbriši« in »Počisti dokončana«. | poimenovanje dveh gumbov v dvojini |
| settings_voice_satellite_appearance | voiceBackgroundHelp | Kolikšen del nadzorne plošče je viden skozi prekrivni sloj. | manjka dopolnilo za predlogom |
| settings_voice_satellite_appearance | settingVoiceBackgroundDescription | Kolikšen del nadzorne plošče je viden skozi prekrivni sloj. Pri -1 velja privzeta vrednost preobleke. | manjka dopolnilo za predlogom |
| settings_voice_satellite_assistant | settingVoiceTtsOutputTitle | Zvočnik za predvajanje zvokov | nedokončana vezava predloga |
| settings_voice_satellite_assistant | settingVoiceTtsOutputModeDescription | Pri možnosti »Razglas« lahko zvočnik začasno ustavi predvajanje glasbe in ga nato nadaljuje. Možnost »Običajno predvajanje« je namenjena zvočnikom, ki prezrejo razglase. Po koncu se glasba znova predvaja. | pomen nadaljevanja predvajanja |
| settings_voice_satellite_assistant | settingVoiceTtsOutputVolumeDescription | Zvočniki Sonos in Music Assistant zvoke predvajajo z nastavljeno glasnostjo, nato pa se glasnost povrne na prejšnjo raven. Če želite ohraniti glasnost zvočnika, nastavite vrednost 0. | nejasen zaimek za prejšnjo glasnost |
| settings_voice_satellite_chimes | voiceChimesPreview | Preizkusi zvok na kiosku | gre za zvok |
| settings_voice_satellite_chimes | voiceChimeAnnounceDescription | Predvaja se pred razglasom integracije Voice Satellite, razen če ima razglas svoj zvok. | glosar D1, sklon nosi občno ime |
| settings_voice_satellite_companion | voiceCompanionShowsHere | Na tem zaslonu so prikazane seje integracije Voice Satellite s tega kioska. | glosar D1 in jasna navedba izvora sej |
| settings_voice_satellite_companion | voiceCompanionWaiting | Čakanje na povabilo. Na kiosku, katerega glasovne seje želite prikazati na tem zaslonu, odprite Voice Satellite → Spremljevalni zasloni in dodajte ta zaslon. | pot po meniju in jasnejši cilj |
| settings_voice_satellite_companion | voiceCompanionStopTitle | Ali želite prenehati prikazovati glasovne seje tega kioska? | prikazujejo se seje |
| settings_voice_satellite_companion | voiceCompanionAddHelp | Spremljevalni zaslon prikazuje seje integracije Voice Satellite s tega kioska. Na kiosku, ki bo služil kot spremljevalni zaslon, najprej vklopite način spremljevalnega zaslona. | glosar D1, razlikovanje med kioskoma |
| settings_voice_satellite_companion | voiceCompanionLeft | Ne prikazuje več glasovnih sej tega kioska | prikazujejo se seje |
| settings_voice_satellite_companion | voiceCompanionShowsThis | Prikazuje seje integracije Voice Satellite iz te naprave. | glosar D1 in jasna navedba izvora sej |
| settings_voice_satellite_companion | voiceCompanionShowsAnother | Prikazuje glasovne seje drugega kioska | prikazujejo se seje |
| settings_voice_satellite_companion | voiceCompanionInviteMessage | Glasovne seje tega kioska bodo odslej prikazane na tem zaslonu. Prikaz lahko kadar koli ustavite v razdelku Nastavitve → Voice Satellite → Spremljevalni zasloni. | pot po meniju |
| settings_voice_satellite_companion | voiceCompanionErrorVoiceOff | Integracija Voice Satellite je na tem kiosku izklopljena | glosar D1 in ujemanje z integracijo |
| settings_voice_satellite_companion | voiceCompanionErrorNoInvite | Ni čakajočih povabil | nenaravno |
| settings_voice_satellite_companion | settingVoiceCompanionModeDescription | Na tem zaslonu prikazuje seje integracije Voice Satellite z drugega kioska. Integracija se ne izvaja na tem kiosku. | glosar D1 in ujemanje |
| settings_voice_satellite_general | settingWakeWordReturnToBackgroundDescription | Če glasovna interakcija prikliče aplikacijo Kiosk Satellite v ospredje, se po koncu interakcije znova prikaže prejšnja aplikacija ali začetni zaslon. | glosar D1 in jasna časovna zveza |
| settings_voice_satellite_general | voiceHaAddAgainHint | V sistemu Home Assistant odprite Nastavitve → Naprave in storitve ter dodajte ta kiosk s seznama odkritih naprav. Če je bil kiosk že dodan, bo Home Assistant tam zahteval nov šifrirni ključ s strani ESPHome. | pot v sistemu Home Assistant in jasnejši pogoj |
| settings_voice_satellite_general | voiceHaSelectsReloadHint | V sistemu Home Assistant se nista naložili entiteti za izbiro pomočnika in aktivacijske besede. V razdelku Nastavitve → Naprave in storitve znova naložite vnos ESPHome za ta kiosk. Lahko tudi znova zaženete sistem Home Assistant. | dvojina in pot v sistemu Home Assistant |
| settings_voice_satellite_general | settingVoiceEnabledTitle | Omogoči integracijo Voice Satellite | glosar D1, ime integracije v tožilniku |
| settings_voice_satellite_permissions | voiceMicHeld | Mehanizem za zaznavanje aktivacijske besede lahko zazna vaš glas. | nenaraven osebek |
| settings_voice_satellite_permissions | voiceMicBlocked | Dostop je blokiran. Android ne bo več zahteval dovoljenja, zato dostop omogočite v nastavitvah aplikacije. | nejasen zaimek za dovoljenje |
| settings_voice_satellite_permissions | voiceMicMissing | Brez tega dovoljenja aplikacija ne posluša aktivacijske besede. | nenaravno |
| settings_voice_satellite_permissions | voiceForegroundMissing | Brez tega dovoljenja aplikacija zazna aktivacijsko besedo, vendar se nanjo ne odzove. | nenaraven trpnik |
| settings_voice_satellite_permissions | voicePermissionsSearch | Dovoljenje za uporabo mikrofona in druga dovoljenja za zaznavanje aktivacijske besede. | mikrofon je naprava, navedeno je dovoljenje |
| settings_voice_satellite_realtime | settingVoiceRealtimeReasoningDescription | Pri višji stopnji razmišljanja model bolje odgovarja na zahtevnejša vprašanja. Potreben je model gpt-realtime-2. | odgovarja model |
| settings_voice_satellite_realtime | settingVoiceRealtimeGeminiReasoningDescription | Pri višji stopnji razmišljanja model bolje odgovarja na zahtevnejša vprašanja. Potreben je model, ki razmišlja, npr. gemini-3.8-live-extended-thinking. | odgovarja model |
| settings_voice_satellite_realtime | settingVoiceRealtimeVercelReasoningDescription | Pri višji stopnji razmišljanja model bolje odgovarja na zahtevnejša vprašanja. Samo za modele openai/gpt-realtime-2. | odgovarja model |
| settings_voice_satellite_realtime | settingVoiceRealtimeXaiXSearchTitle | Iskanje v omrežju X | glosar D1 |
| settings_voice_satellite_realtime | settingVoiceRealtimeXaiXSearchDescription | Modelu omogoča iskanje objav v omrežju X. | raba predloga ob omrežju |
| settings_voice_satellite_realtime | settingVoiceRealtimeModelDescription | Model, ki sprejema govor in nanj odgovarja z govorom. | nenaravno |
| settings_voice_satellite_tester | voiceTesterHelp | V realnem času spremljajte, kaj mehanizem zazna in kako to oceni. Tako lahko ugotovite, zakaj se ob aktivacijski besedi odzove ali zakaj se ne. | manjka predmet ocenjevanja |
| settings_voice_satellite_tester | voiceTesterSearch | Sprotni prikaz tega, kaj mehanizem zazna in kako to oceni. | manjka predmet ocenjevanja |
| settings_voice_satellite_tester | voiceTesterWaiting | Čakanje na integracijo Voice Satellite | glosar D1 |
| settings_voice_satellite_tester | voiceChunkProcessing | Čas obdelave zvočnega odseka (min. / povpr. / maks.) | pomen, meri se čas obdelave zvoka |
| settings_voice_satellite_tester | voiceLogEmpty | Tukaj se bodo prikazali podatki o zaznavah in skoraj zadetkih. | uskladitev spola pri naštevanju |

### A12 · Aktivacijske besede, brskalnik in začetna nastavitev

| datoteka | kljuc | popravek | razlog |
|---|---|---|---|
| settings_voice_satellite_timers | timersPageFullScreenHint | Samodejno odpiranje pogleda časovnikov in odlog ohranjevalnika zaslona | namen obeh nastavitev |
| settings_voice_satellite_timers | settingVoiceTimerSpeakTitle | Izgovori besedilo ob izteku časovnika | manjka predmet |
| settings_voice_satellite_timers | settingTimersTtsEngineDescription | Entiteta sistema Home Assistant za pretvorbo besedila v govor, ki prebere besedilo ob izteku časovnika. | izgovarja se besedilo |
| settings_voice_satellite_timers | settingTimersTtsLanguageDescription | Jezik, v katerem se prebere besedilo ob izteku časovnika. | izgovarja se besedilo |
| settings_voice_satellite_timers | settingTimersTtsVoiceDescription | Glas za branje besedila ob izteku časovnika. | izgovarja se besedilo |
| settings_voice_satellite_voice_match | settingVoiceMatchPolicyDescriptionChosen | Pri možnosti »Izbrane osebe« kiosk prezre govor s televizorja ter glasove gostov in vseh drugih neizbranih oseb. | pomen, prezre se govor |
| settings_voice_satellite_voice_match | voiceMatchPeopleEmpty | Na strežniku Ground Control ni vpisan še nihče. | raba predloga ob strežniku |
| settings_voice_satellite_voice_match | voiceMatchPeopleGone | Ni več na strežniku Ground Control | raba predloga ob strežniku |
| settings_voice_satellite_voice_match | voiceMatchPeopleMissing | Manjkajoči vpisi na tem strežniku Ground Control: {names}. Izberite znova. | raba predloga ob strežniku in poljubno število imen |
| settings_voice_satellite_voice_match | settingVoiceMatchEnabledDescriptionCommand | Prepozna govorca in v ukazu ohrani samo njegov glas. Zahteva strežnik Ground Control. | nepopoln stavek |
| settings_voice_satellite_voice_match | settingVoiceMatchTrimmingDescription | Med besedami osebe, ki je izgovorila aktivacijsko besedo, odstrani druge glasove, na primer govor s televizorja ali govor drugih oseb. Ko ta oseba neha govoriti, se ukaz konča. | pomen, odstranjevanje zvokov med besedami |
| settings_voice_satellite_voice_match | settingVoiceMatchWakeWordAlignerDescription | Iz ukaza izpusti konec aktivacijske besede, na primer »xa« v besedi »Alexa«. Na strežniku Ground Control mora biti vklopljena funkcija Wake Word Aligner. | raba predloga ob strežniku in poimenovanje funkcije |
| settings_voice_satellite_wake_word | voiceSensitivityHelp | Kako zlahka kiosk zazna aktivacijsko besedo. | pomen, občutljivost zaznavanja |
| settings_voice_satellite_wake_word | voiceDiagnosticsDescription | Zabeleži zadnjih 10 aktivacij in skoraj zadetkov pri zaznavanju aktivacijske besede. Za vsak dogodek shrani oceno in 3-sekundni zvočni posnetek. Ko možnost izklopite, se ti podatki izbrišejo. | ujemanje pri aktivacijah in skoraj zadetkih |
| settings_voice_satellite_wake_word | voiceCustomAddHelp | Izberite datoteke za enega ali več modelov. Modele boste lahko izbrali pri zgornjih možnostih »Aktivacijska beseda 1« in »Aktivacijska beseda 2«. | en ali več modelov in dve možnosti |
| settings_voice_satellite_wake_word | voiceCustomDocsHelp | Zahtevane datoteke za posamezen mehanizem in viri modelov. | nevzporedno naštevanje |
| settings_voice_satellite_wake_word | settingVoiceWakeWordSensitivityDescription | Kako zlahka kiosk zazna aktivacijsko besedo. | pomen, občutljivost zaznavanja |
| settings_voice_satellite_wake_word | settingVoiceWakeWordFineTuneDescription | Prilagodi občutljivost aktivacijske besede v manjših korakih. Povečajte jo, če morate aktivacijsko besedo pogosto ponavljati, in jo zmanjšajte, če se kiosk po pomoti aktivira. | manjka zaimek v drugem delu |
| settings_voice_satellite_wake_word | settingVoiceStopWordFineTuneDescription | Prilagodi občutljivost besede za ustavitev v manjših korakih. Povečajte jo, če morate »stop« pogosto ponavljati, in jo zmanjšajte, če se odgovori po pomoti ustavijo. | manjka zaimek v drugem delu |
| settings_voice_satellite_wake_word | settingVoiceWakeArbitrationWindowDescription | Čas čakanja na druge kioske. Podaljšajte ga, če počasnejši kiosk ni izbran, čeprav je bližje. | tekmovalen izraz zakrije merilo izbire |
| settings_voice_satellite_wake_word | settingVoiceWakeArbitrationOffsetDescription | Zamik se prišteje glasnosti aktivacijske besede, ki jo je zaznal ta kiosk. Povečajte ga, če kiosk ni izbran, čeprav je bližje, in ga zmanjšajte, če se odziva s prevelike razdalje. | pomen, izbor kioska po glasnosti |
| settings_voice_satellite_wake_word | voiceModelUnknownManifest | Datoteka {file} ni niti manifest microWakeWord niti manifest vsWakeWord. | dvojno zanikanje |
| settings_voice_satellite_wake_word | voiceModelNoModelFile | Manjka datoteka za model {name}. | ponovitev |
| settings_voice_satellite_wake_word | voiceModelBothFormats | Dodajte samo eno od obeh datotek: {onnx} ali {tflite}. | jasen pogoj za dve datoteki |
| settings_voice_satellite_wake_word | settingVoiceAmazonLocaleDescription | Jezik modelov aktivacijskih besed podjetja Amazon. V obeh izbirnikih so na voljo aktivacijske besede za ta jezik. | glosar D1 in dvojina izbirnikov |
| settings_web_browsing_cache_security | settingDisableCacheDescription | Podatke vedno pridobi iz omrežja in ob nalaganju zavrže predpomnjene podatke strani. Tako se po vnovični objavi nadzorne plošče vedno prikaže najnovejša različica. Ker je postopek počasen, ga uporabljajte kot pomoč pri razvoju. | manjka predmet prenosa |
| settings_web_browsing_cache_security | settingAllowMixedContentDescription | Stranem HTTPS dovoli nalaganje nezaščitenih virov HTTP. To pomaga, kadar Home Assistant vključi vsebino http:// v nadzorno ploščo https://. | naravnejši opis mešane vsebine |
| settings_web_browsing_cache_security | settingWebGeolocationDescription | Spletnim stranem, na primer stranem z vremenskim radarjem ali zemljevidom, omogoči dostop do lokacije naprave. Dostop lahko zahtevajo samo strani, naložene prek HTTPS. | primeri spletnih strani in dvojina |
| settings_web_browsing_navigation | settingBrowserZoomDescription | Prilagodi velikost celotne strani. Vrednosti nad 1x so primerne za stenske tablice, ki jih gledate od daleč. Pri vrednostih pod 1x je na majhnem zaslonu viden večji del nadzorne plošče. | nenaraven opis merila |
| settings_web_browsing_url_filter | urlFilterActionAllowHint | Kjer to pravilo velja, se naložijo samo strani, ki ustrezajo pravilu »Dovoli samo«. Prijavna stran sistema Home Assistant in začetna nadzorna plošča se vedno naložita. | glosar D1 in dvojina |
| setup_connect | setupConnectLead | Vnesite URL sistema Home Assistant in dolgotrajni dostopni žeton. | glosar D1 |
| setup_connect | setupTokenHelp | V sistemu Home Assistant v svojem profilu odprite zavihek »Varnost« in ustvarite žeton. Za uporabo vseh funkcij priporočamo skrbniški žeton. | poenotenje navodil za isti žeton |
| setup_connect | setupInvalidTokenHelp | Home Assistant je ta žeton zavrnil. V sistemu Home Assistant odprite Profil → Varnost → Dolgotrajni dostopni žetoni. Ustvarite nov žeton in kopirajte njegovo celotno vrednost. | glosar D13 in jasnejša pot |
| setup_connect | setupEnterTokenHelp | V sistemu Home Assistant v svojem profilu odprite zavihek »Varnost« in ustvarite žeton. Za uporabo vseh funkcij priporočamo skrbniški žeton. | poenotenje navodil za isti žeton |
| setup_connect | baseUrlQuery | Vnesite samo osnovni URL. Za številko vrat ne dodajajte ničesar. Primer: https://homeassistant.local:8123 | pomen, vnos se konča pri številki vrat |
| setup_dashboard | setupDashboardCompassHint | Hitri kontrolniki so levo od osrednje nadzorne plošče. V razdelku Nastavitve > Navigacija lahko kadar koli dodate poglede »Koledar«, »Opravila«, »Glasbena knjižnica« ali »Izvorne nadzorne plošče«. | glosar C09, imena pogledov |
| setup_navigation | setupConnectSummary | URL in žeton sistema Home Assistant | uskladitev poimenovanja žetonov |
| setup_navigation | setupPermissionsSummary | Kaj je potrebno za nastavitev | naravnejši naslov |
| setup_permissions | setupRemotePermissionLead | Android bo ta dovoljenja zahteval na tablici. Na njej potrdite zahteve, nato tukaj dokončajte nastavitev. | pomen in nejasen zaimek |
| setup_permissions | setupRequestingPermissions | Zahtevanje dovoljenj v napravi … | manjka predmet zahteve na gumbu |
| setup_restore | setupFinishOnDeviceHelp | Konfiguracija je uvožena. Na zaslonu tablice se odzovite na zahteve za dovoljenja. Ko se naloži nadzorna plošča, se bo postopek na tej strani samodejno nadaljeval. | nadaljuje se postopek |
| setup_service | setupServiceHelp | Aplikacija deluje tudi ob izklopljenem zaslonu ali kadar je v ospredju druga aplikacija. Povezava s sistemom Home Assistant ostane aktivna. Še naprej delujejo tudi druge funkcije, kot sta zaznavanje gibanja in posrednik Bluetooth. Spodnja dovoljenja so neobvezna, vendar priporočena. Vsako pomaga ohraniti delovanje aplikacije pri izklopljenem zaslonu. | jasnejši opis delovanja v ozadju |
| setup_voice_satellite | setupVoiceLead | Ta kiosk spremenite v glasovnega pomočnika za sistem Home Assistant. Vse lahko spremenite pozneje. | glosar D1 |
| setup_voice_satellite | setupVoiceAddAgainHint | Po nastavitvi v sistemu Home Assistant odprite Nastavitve → Naprave in storitve in dodajte ta kiosk s seznama odkritih naprav. Če je bil kiosk že dodan, bo Home Assistant tam zahteval nov šifrirni ključ s strani ESPHome. | glosar D13, pot in pogoj za nov ključ |
| setup_voice_satellite | setupRecommendedWall | Zagon ob vklopu naprave, ohranjanje vklopljenega zaslona ter optimizacija predvajanja v sistemu Home Assistant in porabe energije v ozadju. | vzporedna zgradba in pomen optimizacije |
| setup_welcome | setupWelcomeLead | To tablico spremenite v kiosk za sistem Home Assistant. Čarovnik vas bo vodil skozi nastavitev, ki traja nekaj minut. | glosar D1 in naravnejši zaimek |
| setup_welcome | setupDeviceNameHelp | Ime tega kioska v sistemu Home Assistant, v oddaljenem skrbništvu in v omrežju. Kadar koli ga lahko spremenite v razdelku Nastavitve → Naprava. | pot po meniju |

### A13 · Opravila, uporabniške vloge in časovniki

| datoteka | kljuc | popravek | razlog |
|---|---|---|---|
| todo | todoEmptyHint | Zgoraj dodajte opravilo ali pa za to prosite glasovnega pomočnika. | besedni red, jasno izražena prošnja |
| todo | todoOpenRow | Odpri pogled »Opravila« | glosar C09, ime pogleda |
| todo | recognitionCardTodoFocused | Opravila v ospredju | pomen, uskladitev s kratko oznako »Koledar v ospredju« |
| todo | todoVoiceHint | Potrebna sta načrt za opravila Kiosk Satellite in pogovorni agent LLM v sistemu Home Assistant. | dvojina, uskladitev z opisi za alarme in koledar |
| todo | nativeDashboardsTodoHint | Seznami opravil iz sistema Home Assistant s potrditvenim poljem ob vsakem opravilu | jasnejša povezava med poljem in opravilom |
| todo | todoCardConfirm | Zahtevaj potrditev pred dokončanjem opravila | krajši opis stikala z jasno navedbo opravila |
| users | usersGuestSubtitle | Privzeti profil za obiskovalce in za čas nedejavnosti kioska | vzporedna zgradba |
| users | usersFieldGroundControl | Oseba na strežniku Ground Control | raba predloga ob strežniku |
| users | usersFieldHaToken | Dostopni žeton sistema Home Assistant | glosar D1, sklon nosi občno ime |
| users | usersFieldMaToken | Dostopni žeton strežnika Music Assistant | glosar D1, sklon nosi občno ime |
| users | usersSecretSetHint | Shranjeno (če želite ohraniti trenutno vrednost, pustite polje prazno) | nenaravno navodilo |
| users | usersAdminRoleFixedNote | Vgrajena vloga »Skrbnik« ima vedno poln dostop. Tako si ne morete onemogočiti dostopa do nastavitev. | nenaravna zveza »zakleniti dostop« |
| users | usersPermAdminDesc | Dovoli odpiranje nastavitev, urejanje izvornih nadzornih plošč in odklepanje kiosknega načina. | glosar C09, opis dovoljenja v tretji osebi |
| users | usersPermDashboardsDesc | Dovoli ogled nadzornih plošč in vrnitev na domačo nadzorno ploščo. | glosar C09, opis dovoljenja v tretji osebi |
| users | usersPermMediaDesc | Dovoli odpiranje pogleda »Zdaj se predvaja« in upravljanje predvajanja medijev. | glosar C09, opis dovoljenja v tretji osebi |
| users | usersPermAlarmsTimersDesc | Dovoli odpreti pogleda »Alarmi« in »Časovniki«, zagnati časovnike ter ob zvonjenju ustaviti opozorilo ali vklopiti dremež. | dvojina, imeni pogledov in opis dovoljenja |
| users | usersPermCalendarTodoDesc | Odpre pogleda »Koledar« in »Opravila«. | dvojina in imeni pogledov po glosarju C09 |
| users | usersPermCamerasDesc | Odpre poglede s pretoki kamer. | glosar C09, opis dovoljenja v tretji osebi |
| users | usersPermIntercomDesc | Dovoli klice med prostori prek interkoma. | glosar C09, opis dovoljenja v tretji osebi |
| users | usersPermAppsDesc | Omogoča zagon dovoljenih aplikacij za Android. | glosar C09, opis dovoljenja v tretji osebi |
| users | usersPermControlsDesc | Dovoli zagon ohranjevalnika zaslona, preklop načina zadržanja ali varčevanja z baterijo, vklop načina zaklepa in menjavo teme. | glosar C09, opis dovoljenja v tretji osebi |
| users | usersPermGesturesDesc | Dovoli izvajanje kretenj z dotikom, s ploskanjem in s prsti pred kamero. | glosar C09, opis dovoljenja v tretji osebi |
| users | usersPermGlanceDesc | Dovoli izvajanje dejanj ob dotiku entitet v vrstici »Na prvi pogled« na ohranjevalniku zaslona. | glosar C09, opis dovoljenja v tretji osebi |
| users | settingScreensaverFaceWhoAllowedDescription | Izberite, ali za zapiranje ali odložitev ohranjevalnika zaslona zadošča zaznava katerega koli obraza ali pa mora kiosk prepoznati uporabnika, ki ima dovoljenje za uporabo tega kioska. | pomen, odloča zaznava obraza |
| users | settingVoiceMatchPolicyAllowedDescription | Izberite, kdo lahko na tem kiosku uporablja glasovne ukaze. Če jih omejite na dovoljene uporabnike, kiosk prezre zvok televizorja in glasove, ki jih ne prepozna. | nejasen osebek in pomen omejitve |
| users | settingUsersShowInDrawerDescription | V meniju kioska in v Hitrih kontrolnikih prikaže aktivnega uporabnika in izbirnik profilov. | glosar C09, ime funkcije in besedni red |
| users | settingUsersIdleRevertMinutesDescription | Če se v izbranem času nihče ne dotakne zaslona, kiosk preklopi nazaj na privzetega uporabnika. | besedni red pri trajanju nedejavnosti |
| users | fleetUserHaTokens | Uporabniški žetoni sistema Home Assistant | glosar D1, sklon nosi občno ime |
| users | fleetUserMaTokens | Uporabniški žetoni strežnika Music Assistant | glosar D1, sklon nosi občno ime |
| users | usersAddUserHint | Ustvarite lokalnega uporabnika in ga po želji povežite z računi v sistemu Home Assistant, na strežniku Music Assistant ali na strežniku Ground Control. | glosar D1, povezava z uporabnikom |
| users | usersImportHaHint | Za osebe iz sistema Home Assistant ustvarite uporabnike in jih povežite z ustreznimi računi na strežnikih Music Assistant in Ground Control. | naravnejši opis uvoza in povezovanja računov |
| users | usersDeleteRoleBody | Uporabnikom z vlogo {name} bo dodeljena vloga »Gost«. | ime vloge, naravnejša zveza |
| users | usersFieldMaUserHint | Uporablja knjižnico in zgodovino tega uporabnika na strežniku Music Assistant. Osebni žeton se ustvari samodejno, če ima glavni žeton skrbniški dostop. | raba predloga ob strežniku in odvečna svojina |
| users | usersFieldNameHint | Prikazano v izbirniku profilov, v menijih in na karticah nadzornih plošč. | vzporedna raba predlogov |
| users | usersFieldCalendarHint | Koledar lahko preverite in posodobite z glasovnimi ukazi, na primer »kaj imam na koledarju« in »dodaj na moj koledar«. | nenaraven osebek pri glasovnih ukazih |
| users | usersFieldTodoListHint | Seznam lahko preverite in posodobite z glasovnimi ukazi, na primer »dodaj na moj seznam« in »kaj je na mojem seznamu«. | nenaraven osebek pri glasovnih ukazih |
| users | usersFieldPlaylistHint | Strežnik Music Assistant predvaja ta seznam, ko izgovorite ukaz »predvajaj moj seznam predvajanja«. | nenaravna zveza »glasovno rečete« |
| users | usersFieldGroundControlHint | Vpisani profil, ki ga funkciji Voice Match in Vision Match uporabljata za prepoznavanje tega uporabnika. | glosar D1, poimenovanje obeh funkcij |
| users | usersRemoveUserRowHint | Izbriše tega uporabnika ter s kioska odstrani njegovo shranjeno kodo PIN in dostopne žetone. | nenaravna zveza »počisti kodo PIN« |
| users | usersPermSwitchProfilesDesc | Dovoli odpiranje izbirnika profilov in preklop na drugega dovoljenega uporabnika na tem kiosku. | glosar C09, opis dovoljenja v tretji osebi |
| users | settingUsersVisionSwitchPinDescription | Ob prepoznavi obraza dovoli aktiviranje profilov, za katere je pri preklopu z dotikom potrebna koda PIN. | nenaravna zveza in pojasnilo pogoja za PIN |
| users | usersRecognitionTapToSwitch | Za preklop profila se dotaknite kartice | navodilo, manjka predmet dotika |
| users | settingUsersVoiceSwitchPinDescription | Ob prepoznavi glasu dovoli aktiviranje profilov, za katere je pri preklopu z dotikom potrebna koda PIN. | nenaravna zveza in pojasnilo pogoja za PIN |
| users | usersPermHaKioskTitle | Kioskni način v sistemu Home Assistant | glosar D1, sklon nosi občno ime |
| users | usersPermHaKioskDesc | Za to vlogo skrije glavo in stransko vrstico v sistemu Home Assistant ali upošteva nastavitev kioska. | glosar D1, naravnejši opis nastavitve |
| users | usersPermOtherDashboardsDesc | Dovoli dostop do drugih nadzornih plošč poleg osebne nadzorne plošče tega uporabnika. | nenaravna ponovitev in pomen dovoljenja |
| users | usersPermMaWebDesc | Odpre spletni vmesnik strežnika Music Assistant. | glosar D1, sklon nosi občno ime |
| users | usersPermLibrarySpeakerDesc | Dovoli izbiro zvočnika za predvajanje glasbe v Glasbeni knjižnici. | nejasno, kaj se predvaja |
| users | usersPermLibraryHiddenDesc | Izberite, kateri seznami in katere mape iz razdelka »Brskanje« so v Glasbeni knjižnici vidni uporabnikom s to vlogo. | ujemanje po spolu in jasnejša zveza z mapami |
| users | usersPermNowPlayingSpeakerTitle | Menjava zvočnika in skupine v pogledu »Zdaj se predvaja« | ime pogleda v stavku |
| users | usersPermAlarmsManageDesc | Dovoli dodajanje, urejanje, vklop, izklop in brisanje alarmov. | glosar C09, opis dovoljenja v tretji osebi |
| users | usersRemoveRoleRowHint | Izbriše to vlogo. Vsem, ki so jo imeli, dodeli vlogo »Gost«. | naravnejši opis dodelitve vloge |
| users | usersUsePersonalHaTokenHint | Za dostop do nadzornih plošč in glasovnih ukazov v sistemu Home Assistant uporabi račun tega uporabnika namesto glavnega računa kioska. | pomen, prijava z uporabniškim računom |
| users | settingQuickControlsItemsTitle | Elementi Hitrih kontrolnikov | glosar C09, velika začetnica imena funkcije |
| users | settingQuickControlsItemsDesc | Izberite elemente, prikazane v Hitrih kontrolnikih, in njihov vrstni red. | glosar C09, velika začetnica imena funkcije |
| users | settingShowInQuickControlsTitle | Pokaži v Hitrih kontrolnikih | glosar C09, velika začetnica imena funkcije |
| users | settingKioskExitGestureDescQc | S hitrimi dotiki kjer koli na zaslonu odklenete Hitre kontrolnike. Če jih ni v postavitvi, se odprejo nastavitve. Če je nastavljena koda PIN, jo morate prej vnesti. Pri kretnjah s pridržanjem zadnji dotik pridržite. Če kretnjo za izhod onemogočite, so nastavitve dostopne le prek oddaljenega skrbništva. | glosar C09, pogoji za odklepanje in nadomestni dostop |
| users | settingKioskPinDescQc | Po kretnji za izhod morate pred odklepanjem Hitrih kontrolnikov ali nastavitev vnesti kodo PIN. Če je ne želite uporabljati, pustite polje prazno. | ujemanje s kodo PIN in ime funkcije |
| users | settingKioskAllowQuickControlsLockedTitle | Dovoli Hitre kontrolnike med zaklepom | glosar C09, velika začetnica imena funkcije |
| users | settingKioskAllowQuickControlsLockedDesc | Dovoli dostop do Hitrih kontrolnikov s potegom brez kretnje za izhod ali kode PIN. Na voljo so le dejanja, ki jih dovoljuje vloga aktivnega uporabnika. | ime funkcije in jasen obseg dovoljenj |
| users | settingLockdownAutoUnlockDescQc | Po tem času izklopi način zaklepa, če ste ga vklopili v Hitrih kontrolnikih. Če naj zaslon ostane zaklenjen, nastavite vrednost 0. | ime funkcije, vrednost 0 prepreči samodejni izklop |
| users | settingSendspinMaTokenDescQc | Dolgotrajni žeton s strežnika Music Assistant (Nastavitve → Uporabniki). Za besedila pesmi zadostuje dostop za branje. Bližnjica v Hitrih kontrolnikih odpre spletni vmesnik s prijavo v račun uporabnika, ki mu pripada žeton. | ime funkcije in pomen uporabniške seje |
| users | settingSendspinMaOpenFullscreenDescQc | Celozaslonski predvajalnik Music Assistant odpre iz Hitrih kontrolnikov ali s kretnjo »Odpri Music Assistant«. | ime funkcije in besedni red |
| users | settingSendspinMaHideCloseDescQc | Plavajoči gumb za zapiranje lahko prekrije kontrolnike predvajalnika Music Assistant, na primer meni »Zdaj se predvaja«. Brez tega gumba lahko predvajalnik zaprete z gumbom »Nazaj« ali s potegom. | glosar, ime funkcije in sklon |
| users | settingUsersAllowManualSwitchDesc | Če je za vlogo omogočeno dovoljenje »Preklop profilov«, se na tem kiosku v Hitrih kontrolnikih in glavah pogledov prikaže izbirnik profilov. | glosar C08 in C09, ime dovoljenja in funkcije |
| users | settingsMenuNavigationSummaryQc | Postavitev Compass in Hitri kontrolniki | glosar C09, velika začetnica imena funkcije |
| users | mediaMaHintQc | Strežnik, žeton, bližnjica v Hitrih kontrolnikih | glosar C09, velika začetnica imena funkcije |
| users | pluginShowInQuickControls | Pokaži v Hitrih kontrolnikih | glosar C09, velika začetnica imena funkcije |
| users | pluginAlsoAvailableWhileLockedQc | Na voljo tudi med zaklepom, če so Hitri kontrolniki dovoljeni. | glosar C09, velika začetnica imena funkcije |
| voice_match_enrollment | voiceMatchEnrollPassage6 | Jutro je bilo mrzlo, zato smo ostali notri in spekli palačinke. | pomen, »inside« ne pomeni nujno doma |
| voice_match_enrollment | voiceMatchEnrollPassage13 | Začasno ustavi glasbo. | pomen, premor pri predvajanju |
| voice_notices | voiceNoticeError | Napaka integracije Voice Satellite | glosar D1, sklon nosi občno ime |
| voice_notices | voiceNoticeWarning | Opozorilo integracije Voice Satellite | glosar D1, sklon nosi občno ime |
| voice_notices | voiceNoticeNotice | Obvestilo integracije Voice Satellite | glosar D1, sklon nosi občno ime |
| voice_notices | voiceNoticeConnectionLost | Povezava s sistemom Home Assistant je bila prekinjena. Aplikacija jo samodejno znova vzpostavlja. | nejasen osebek v drugem stavku |
| voice_notices | voiceNoticeMicDeclined | Dostop do mikrofona je bil zavrnjen, zato kiosk ne more zaznati aktivacijske besede. | pomen, zaznavanje aktivacijske besede |
| voice_timers | voiceTimerDrag | Časovnike premaknete tako, da povlečete ročico | pomen, ročica premakne vse časovnike |
| voice_timers | voiceTimerPauseHint | Z dotikom časovnik začasno ustavite, z dvojnim dotikom ga prekličete, z vlečenjem pa premaknete vse časovnike. | pomen treh kretenj, premik celotne skupine |
| voice_timers | voiceTimerResumeHint | Z dotikom nadaljujete odštevanje, z dvojnim dotikom časovnik prekličete, z vlečenjem pa premaknete vse časovnike. | pomen treh kretenj, premik celotne skupine |
| voice_timers | voiceTimerActionError | Časovnika ni bilo mogoče spremeniti. Preverite povezavo in po potrebi posodobite integracijo Voice Satellite. | glosar D1, sklon nosi občno ime |
| voice_timers | voiceTimerDismissHint | Opozorilo časovnika opustite z dotikom. | manjka predmet dotika |
| voice_timers | voiceTimersShareEmpty | Ni bilo mogoče najti drugih kioskov. Na vsakem kiosku vklopite oddaljeno skrbništvo in možnost »Najdi druge kioske«. | uskladitev poimenovanja obeh nastavitev |
| voice_timers | voiceTimerStartUnavailable | Če želite tukaj nastavljati časovnike, na tem kiosku vklopite integracijo Voice Satellite. | glosar D1, sklon nosi občno ime |

## B. Predlogi za ločeno presojo

Pri 73 zapisih je za odločitev koristna primerjava. Stolpec `slovensko` prikazuje dosedanji prevod, stolpec `popravek` pa možno zamenjavo.

### B01 · Koledar, alarmi, meni in upravljanje flote

| datoteka | kljuc | anglesko | slovensko | popravek | razlog |
|---|---|---|---|---|---|
| about_updates | aboutInstallHelp | The download runs on the tablet; the installation must be confirmed on the tablet screen. | Prenos poteka na tablici; namestitev morate potrditi na zaslonu tablice. | Prenos poteka na tablici. Namestitev morate potrditi na njenem zaslonu. | PREDLOG: lažje berljivo navodilo |
| calendar | calendarNothingThisWeek | Nothing planned this week | Ta teden ni nič načrtovano | Ta teden ni ničesar načrtovanega | PREDLOG: uskladitev s sosednjim sporočilom |
| calendar | calendarUpNextFor | Up next for {name} | Sledi za osebo {name} | Naslednji dogodek · {name} | PREDLOG: osebni naslov brez sklanjanja imena |
| drawer_updates | drawerUpdateInstall | Version {version} · tap to install | Različica {version} · dotaknite se za namestitev | Različica {version} · za namestitev se dotaknite tega obvestila | PREDLOG: jasno navodilo za dotik |
| fleet_profiles | fleetCloneThisProfileIntoANewOne | Clone this profile into a new one. | Ustvari nov profil kot kopijo tega. | Ustvari kopijo tega profila. | PREDLOG: naravnejši opis podvajanja |
| fleet_profiles | fleetSyncToName | Sync to {name} | Sinhroniziraj s kioskom {name} | Sinhroniziraj s ciljem {name} | PREDLOG: preveriti, ali je cilj kiosk, profil ali kaj drugega |
| fleet_status | fleetSyncedTime | Synced {time} | Sinhronizirano {time} | Zadnja sinhronizacija: {time} | PREDLOG: čas je lahko relativen ali absoluten |
| fleet_status | fleetWithTheNames | With the {names} | Vključno z: {names} | Vključeno: {names} | PREDLOG: samostojna oznaka za seznam, preveriti vsebino {names} |
| fleet_status | fleetNameStopsPushingSettingsHereEverythingStaysAsIt | {name} stops pushing settings here. Everything stays as it is now. | Kiosk {name} preneha pošiljati nastavitve sem. Vse ostane, kot je zdaj. | Kiosk {name} bo temu kiosku prenehal pošiljati nastavitve. Vse bo ostalo tako, kot je zdaj. | PREDLOG: naravnejši besedni red |

### B02 · Kretnje, interkom in glasbena knjižnica

| datoteka | kljuc | anglesko | slovensko | popravek | razlog |
|---|---|---|---|---|---|
| gesture_descriptions | gestureDescribeFingerDouble | {count}-finger double tap | Dvojni dotik s prsti: {count} | Dvojni dotik · število prstov: {count} | PREDLOG: jasneje loči število prstov od števila dotikov |
| gesture_descriptions | gestureDescribeFingerTap | {count}-finger tap | Dotik s prsti: {count} | Dotik · število prstov: {count} | PREDLOG: jasneje loči število prstov od števila dotikov |
| gesture_descriptions | gestureDescribeFingerHold | {count}-finger hold for {seconds}s | Pridržanje s prsti: {count}, {seconds} s | Pridržanje · število prstov: {count} · trajanje: {seconds} s | PREDLOG: jasno loči število prstov in trajanje |
| gesture_descriptions | gestureDescribeFingers | Show {count} fingers | Pokaži prste: {count} | Pokaži prste (število: {count}) | PREDLOG: število prstov brez ujemanja s spremenljivko |
| gesture_descriptions | gestureOpen | Open {value} | Odpri {value} | Odpri »{value}« | PREDLOG: ime ali povezava naj ostane nespremenjena |
| gesture_descriptions | gestureRun | Run {value} | Zaženi {value} | Zaženi skripto {value} | PREDLOG: če je vrednost ime skripte |
| gesture_descriptions | gestureTriggerAction | Trigger {value} | Sproži {value} | Sproži avtomatizacijo {value} | PREDLOG: če je vrednost ime avtomatizacije |
| gesture_trigger_editor | gestureChangeHelp | Tap to change. | Dotaknite se za spremembo. | Za spremembo se dotaknite izbrane možnosti. | PREDLOG: naravnejše navodilo |
| intercom_calls | intercomAnnouncingMany | Announcing to {count} kiosks | Razglas za kioske: {count} | Število kioskov, ki prejemajo razglas: {count} | PREDLOG: jasnejša oznaka števila prejemnikov razglasa |

### B03 · Vtičniki, oddaljeno skrbništvo in alarmi

| datoteka | kljuc | anglesko | slovensko | popravek | razlog |
|---|---|---|---|---|---|
| plugins_general | pluginStorageClearMessage | This deletes the plugin's files. A running plugin restarts without them. | S tem izbrišete datoteke vtičnika. Vtičnik, ki deluje, se znova zažene brez njih. | S tem izbrišete datoteke vtičnika. Če je vtičnik zagnan, se brez teh datotek znova zažene. | PREDLOG: jasnejši pogoj ob brisanju |
| plugins_package_errors | pluginErrorAssetPath | Invalid asset path | Neveljavna pot do sredstva | Neveljavna pot do datoteke v paketu | PREDLOG: asset je v tem paketu datoteka |
| plugins_package_errors | pluginErrorAssetMissing | Asset is missing or outside its package | Sredstvo manjka ali je zunaj svojega paketa | Datoteka manjka ali je zunaj svojega paketa | PREDLOG: uskladitev izraza asset |
| plugins_package_errors | pluginErrorAssetSymlink | Asset directory cannot be a symbolic link | Imenik sredstev ne sme biti simbolna povezava | Imenik datotek paketa ne sme biti simbolna povezava | PREDLOG: uskladitev izraza asset |
| plugins_package_errors | pluginErrorAssetSymlinks | Asset directories cannot be symbolic links | Imeniki sredstev ne smejo biti simbolne povezave | Imeniki datotek paketa ne smejo biti simbolne povezave | PREDLOG: uskladitev izraza asset |
| plugins_package_errors | pluginErrorAssetsIntegrity | Installed assets failed their integrity check | Nameščena sredstva niso prestala preverjanja celovitosti | Nameščene datoteke paketa niso prestale preverjanja celovitosti | PREDLOG: uskladitev izraza asset |
| plugins_package_errors | pluginErrorAssetIntegrity | Installed asset failed its integrity check | Nameščeno sredstvo ni prestalo preverjanja celovitosti | Nameščena datoteka paketa ni prestala preverjanja celovitosti | PREDLOG: uskladitev izraza asset |
| remote_overview_attention | overviewSyncWaiting | {names}. Sync waits for version {version}. | {names}. Sinhronizacija čaka na različico: {version}. | {names}. Sinhronizacija čaka. Zahtevana različica: {version}. | PREDLOG: nevtralna oblika za številko ali besedilo »ta izdaja« |
| remote_overview_controls | overviewNoSnapshot | No snapshot came back. | Posnetek ni bil vrnjen. | Kiosk ni poslal posnetka. | PREDLOG: naravnejše obvestilo |
| remote_overview_screen | overviewTaken | Taken {age} | Zajeto {age} | Čas zajema: {age} | PREDLOG: zapis, ki deluje tudi pri absolutnem času |

### B04 · Kamere, ločljivosti in nastavitve naprave

| datoteka | kljuc | anglesko | slovensko | popravek | razlog |
|---|---|---|---|---|---|
| settings_calendar | settingCalendarFaceFocusDescription | Rings the chip of the person at the kiosk, puts their lane first in Day and picks their calendar for new events. | Obkroži značko osebe pri kiosku, njen stolpec v pogledu »Dan« postavi na prvo mesto in za nove dogodke izbere njen koledar. | Obkroži značko osebe pri kiosku, v pogledu »Dan« najprej prikaže njen razpored in za nove dogodke izbere njen koledar. | PREDLOG: brez predpostavke o smeri razporeditve |

### B05 · Dovoljenja, posodobitve in Bluetooth

| datoteka | kljuc | anglesko | slovensko | popravek | razlog |
|---|---|---|---|---|---|
| settings_device_shizuku | deviceShizukuTestOk | Shizuku successfully ran a command with {access} access. | Aplikacija Shizuku je uspešno izvedla ukaz z dostopom: {access}. | Aplikacija Shizuku je uspešno izvedla ukaz. Vrsta dostopa: {access}. | PREDLOG: oznaka za poljubno vrsto dostopa |
| settings_esphome_bluetooth_status | esphomeSlots | Up to {count} devices can be connected at once through this proxy. Home Assistant routes further devices through other proxies. | Največje število hkrati povezanih naprav prek tega posrednika: {count}. Home Assistant nadaljnje naprave usmeri prek drugih posrednikov. | Največje število sočasno povezanih naprav prek tega posrednika: {count}. Home Assistant povezave z dodatnimi napravami usmeri prek drugih posrednikov. | PREDLOG: jasneje izražena omejitev in nadaljnje povezave |

### B06 · Ground Control, Home Assistant in interkom

| datoteka | kljuc | anglesko | slovensko | popravek | razlog |
|---|---|---|---|---|---|
| settings_ground_control | groundControlApproveHint | Approve this kiosk on the Kiosks page of the Ground Control app. | Odobrite ta kiosk na strani Kioski v aplikaciji Ground Control. | V aplikaciji Ground Control na strani »Kioski« odobrite ta kiosk. | PREDLOG: preveriti ime strani v aplikaciji Ground Control |
| settings_ground_control | groundControlDeclinedHint | This kiosk was declined in the Ground Control app. Approve it on the Kiosks page. | Ta kiosk je bil v aplikaciji Ground Control zavrnjen. Odobrite ga na strani Kioski. | Ta kiosk je bil v aplikaciji Ground Control zavrnjen. Odobrite ga na strani »Kioski«. | PREDLOG: preveriti ime strani v aplikaciji Ground Control |
| settings_ground_control | groundControlRunsOn | Runs on | Izvaja se na | Izvajalno okolje modelov | PREDLOG: kratka oznaka za CPU ali CUDA |
| settings_ground_control | groundControlTagVision | This setting needs Kiosk Satellite Ground Control. Ground Control is a separate app that runs on a computer in your home. The setting uses Face Recognition and only shows while Face Recognition is on in Settings > Ground Control > Vision Match. | Ta nastavitev zahteva aplikacijo Kiosk Satellite Ground Control. Ground Control je ločena aplikacija, ki deluje na računalniku v vašem domu. Nastavitev uporablja prepoznavanje obraza in je prikazana samo, ko je prepoznavanje obraza vklopljeno v razdelku Nastavitve > Ground Control > Vision Match. | Ta nastavitev zahteva aplikacijo Kiosk Satellite Ground Control. Ground Control je ločena aplikacija, ki deluje na računalniku v vašem domu. Nastavitev uporablja funkcijo Face Recognition in je prikazana le, ko je ta funkcija vklopljena v razdelku Nastavitve > Ground Control > Vision Match. | PREDLOG: opis ključa zahteva ime Face Recognition, glosar ga prevaja |
| settings_home_assistant_optimizations | settingDisableSuspendDescription | Turns off Home Assistant's "Suspend background connections" setting, which would otherwise drop the connection a few minutes after the screen goes off. | Izklopi nastavitev Home Assistant »Začasno ustavi povezave v ozadju«, ki bi sicer prekinila povezavo nekaj minut po izklopu zaslona. | V sistemu Home Assistant izklopi nastavitev »Začasno ustavi povezave v ozadju«, ki bi sicer nekaj minut po izklopu zaslona prekinila povezavo. | PREDLOG: preveriti dejansko oznako v slovenskem vmesniku HA |

### B07 · Kioskni način, predvajalniki in navigacija

| datoteka | kljuc | anglesko | slovensko | popravek | razlog |
|---|---|---|---|---|---|
| settings_leds | settingLedVoiceLightColorDescription | Under an arc that turns while listening, alternating while thinking and fading while answering. | Barva pod lokom, ki se med poslušanjem vrti, med razmišljanjem izmenjuje in med odgovarjanjem bledi. | Barva pod lokom, ki se med poslušanjem vrti. Med razmišljanjem se barve izmenjujejo, med odgovarjanjem pa bledijo. | PREDLOG: iz opisa ni razvidno, kaj se izmenjuje |
| settings_media_player_general | mediaOfflineSendspin | The Sendspin player stays offline while {player} is picked. | Dokler je izbran predvajalnik {player}, predvajalnik Sendspin ostane brez povezave. | Pri izbiri »{player}« predvajalnik Sendspin ostane brez povezave. | PREDLOG: prepreči podvojitev pri vrednosti »drug predvajalnik« |
| settings_media_player_general | mediaOfflineAirplay | The AirPlay receiver stays off while {player} is picked. | Dokler je izbran predvajalnik {player}, sprejemnik AirPlay ostane izklopljen. | Pri izbiri »{player}« sprejemnik AirPlay ostane izklopljen. | PREDLOG: prepreči podvojitev pri vrednosti »drug predvajalnik« |
| settings_media_player_general | mediaOfflineBoth | The Sendspin player and the AirPlay receiver stay offline while {player} is picked. | Dokler je izbran predvajalnik {player}, predvajalnik Sendspin in sprejemnik AirPlay ostaneta brez povezave. | Pri izbiri »{player}« predvajalnik Sendspin in sprejemnik AirPlay ostaneta brez povezave. | PREDLOG: prepreči podvojitev pri vrednosti »drug predvajalnik« |
| settings_media_player_sendspin | mediaSendspinPairingTokenHint | Paste into Reconfigure Player in Music Assistant to pair this player. | Prilepite ga v »Ponovno konfiguriraj predvajalnik« v strežniku Music Assistant, da seznanite ta predvajalnik. | Za seznanitev tega predvajalnika v vmesniku Music Assistant izberite »Ponovno konfiguriraj predvajalnik« in prilepite žeton. | PREDLOG: preveriti ime ukaza v vmesniku Music Assistant |
| settings_media_player_sendspin | mediaSendspinPairingTokenStored | Paired. Paste into Reconfigure Player in Music Assistant to pair another server. | Seznanjeno. Prilepite ga v »Ponovno konfiguriraj predvajalnik« v strežniku Music Assistant, da seznanite še en strežnik. | Seznanjeno. Za seznanitev še enega strežnika v vmesniku Music Assistant izberite »Ponovno konfiguriraj predvajalnik« in prilepite žeton. | PREDLOG: preveriti ime ukaza v vmesniku Music Assistant |
| settings_navigation | nativeDashboardsColorIconRulesHint | The first color and the first icon whose conditions are met show. | Prikažeta se prva barva in prva ikona, katerih pogoji so izpolnjeni. | Prikažeta se prva barva in prva ikona, za kateri so izpolnjeni pogoji. | PREDLOG: jasnejša navezava na barvo in ikono v dvojini |

### B08 · Kartice in izvorne nadzorne plošče

| datoteka | kljuc | anglesko | slovensko | popravek | razlog |
|---|---|---|---|---|---|
| settings_navigation | nativeDashboardsPageDots | Page dots | Pike strani | Pike za označevanje strani | PREDLOG: jasnejši namen oznak |
| settings_navigation | nativeDashboardsFoldedDocks | Docks that do not fit | Zasidrane vrstice, ki ne gredo na zaslon | Zasidrane vrstice, za katere ni prostora na zaslonu | PREDLOG: jasnejši opis prostorske omejitve |
| settings_navigation | nativeDashboardsCalendarWeekStrip | Week strip | Tedenski trak | Tedenska vrstica | PREDLOG: iz konteksta je razviden prikaz sedmih dni |

### B09 · Zaslon, zvok in ohranjevalnik zaslona

| datoteka | kljuc | anglesko | slovensko | popravek | razlog |
|---|---|---|---|---|---|
| settings_screen_audio_adaptive_brightness | screenAudioCurveHint | Drag a point, or tap it to type exact values. The Screen light in Home Assistant moves the top point and the curve follows. | Povlecite točko ali se je dotaknite, da vnesete natančne vrednosti. Luč zaslona v sistemu Home Assistant premakne zgornjo točko, krivulja pa ji sledi. | Točko povlecite ali se je dotaknite za vnos natančnih vrednosti. Ko v sistemu Home Assistant prilagodite svetlost zaslona prek entitete luči »Screen«, se zgornja točka premakne in krivulja se ji prilagodi. | PREDLOG: preveriti prikazno ime entitete Screen |
| settings_screen_audio_screen | screenAudioAlwaysOnHelp | Turning the screen off puts the device to sleep, but the always-on display lights the lock screen back up and no app can stop it. Turn off "Always show time and info" in Android settings under Display, near the lock screen options; some ROMs call it always-on display. The Home Assistant screen entity stays unavailable until you do. | Izklop zaslona napravo preklopi v stanje pripravljenosti, vendar vedno vklopljen zaslon znova osvetli zaklenjeni zaslon in nobena aplikacija tega ne more preprečiti. V nastavitvah Androida pod Zaslon, blizu možnosti zaklenjenega zaslona, izklopite »Vedno pokaži čas in podatke«; nekatere različice sistema to imenujejo »vedno vklopljen zaslon«. Entiteta zaslona v sistemu Home Assistant ostane nedosegljiva, dokler tega ne storite. | Ob izklopu zaslona naprava preide v stanje spanja, vendar funkcija vedno vklopljenega zaslona znova osvetli zaklenjeni zaslon. Tega ne more preprečiti nobena aplikacija. V nastavitvah Androida v razdelku »Zaslon« pri možnostih zaklenjenega zaslona izklopite »Vedno pokaži čas in podatke«. V nekaterih različicah sistema se ta možnost imenuje »Vedno vklopljen zaslon«. Dokler je ne izklopite, entiteta zaslona v sistemu Home Assistant ni na voljo. | PREDLOG: ime nastavitve se lahko razlikuje glede na različico Androida |
| settings_screensaver_celestial | celestialAltitudeShort | Alt | Viš | Viš. | PREDLOG: okrajšava za višino |
| settings_screensaver_celestial | celestialFovShort | FOV | VP | FOV | PREDLOG: prepoznavna oznaka za vidno polje |
| settings_screensaver_clock | settingScreensaverClock24hTitle | 24-hour clock | 24-urna ura | 24-urni prikaz časa | PREDLOG: naravnejša oznaka |
| settings_screensaver_face_detection | settingScreensaverFaceWhoTitle | Detect faces | Zaznavanje obrazov | Kdo lahko zapre ali odloži ohranjevalnik zaslona | PREDLOG: oznaka izbire osebe, skladna z možnostma |

### B10 · Fotografije, albumi in pogledi kamer

| datoteka | kljuc | anglesko | slovensko | popravek | razlog |
|---|---|---|---|---|---|
| settings_screensaver_immich_connection | settingScreensaverImmichApiKeyDescription | Created in Immich under Account Settings → API Keys. | Ustvari se v aplikaciji Immich pod Nastavitve računa → Ključi API. | Ključ ustvarite v aplikaciji Immich v razdelku Nastavitve računa → Ključi API. | PREDLOG: preveriti dejansko pot v vmesniku Immich |
| settings_screensaver_immich_filters | screensaverMediaDateFormat | Use YYYY-MM-DD. | Uporabite obliko LLLL-MM-DD. | Uporabite obliko LLLL-MM-DD, na primer 2026-03-15. | PREDLOG: številčni primer odpravi dvoumnost vzorca |
| settings_screensaver_immich_slideshow | settingScreensaverImmichPairPortraitDescription | Show two portrait photos side by side so they fill the screen. | Dve pokončni fotografiji prikaže drugo ob drugi, da zapolnita zaslon. | Dve pokončni fotografiji prikaže eno ob drugi, da zapolnita zaslon. | PREDLOG: običajnejša zveza v dvojini |
| settings_screensaver_schedule | screensaverNoTimes | No times yet | Še ni časov | Nastavljena ni še nobena ura | PREDLOG: naravnejše prazno stanje urnika |

### B11 · Pripomočki, opravila in glasovne seje

| datoteka | kljuc | anglesko | slovensko | popravek | razlog |
|---|---|---|---|---|---|
| settings_screensaver_widget_editor | screensaverOverlayClock24 | 24-hour clock | 24-urna ura | 24-urni prikaz časa | PREDLOG: naravnejša oznaka |
| settings_voice_satellite_appearance | voicePreviewAnswer | Sunny and 72° right now, with a light breeze. | Trenutno je sončno in 22 °C, piha rahel vetrič. | Trenutno je sončno, temperatura je 22 °C in piha rahel vetrič. | PREDLOG: naravnejši govorni primer, ohranjena prilagoditev temperature |
| settings_voice_satellite_setup | voiceValidate | Validate the connection under Home Assistant Setup first. | Najprej preverite povezavo v nastavitvah Home Assistant. | Najprej preverite povezavo v nastavitvah v razdelku »Home Assistant«. | PREDLOG: preveriti ime ciljne strani v aplikaciji |

### B12 · Aktivacijske besede, brskalnik in začetna nastavitev

| datoteka | kljuc | anglesko | slovensko | popravek | razlog |
|---|---|---|---|---|---|
| settings_voice_satellite_voice_match | settingVoiceMatchIsolationDescription | Other voices talking over the words of the person who said the wake word are removed too. The command waits for it once they stop. Needs Isolation on in Ground Control. | Odstranjeni so tudi drugi glasovi, ki govorijo čez besede osebe, ki je izgovorila aktivacijsko besedo. Ko ta oseba preneha govoriti, ukaz počaka, da se odstranjevanje konča. Potrebuje vklopljeno funkcijo Isolation v strežniku Ground Control. | Odstrani tudi glasove, ki se prekrivajo z govorom osebe, ki je izgovorila aktivacijsko besedo. Ko ta oseba neha govoriti, se obdelava ukaza nadaljuje šele po odstranitvi drugih glasov. Na strežniku Ground Control mora biti vklopljena funkcija Isolation. | PREDLOG: preveriti, ali obdelava ukaza res čaka na izolacijo glasu |
| settings_voice_satellite_wake_word | voiceModelOwwWindow | Not an openWakeWord model: it does not take the 16 x 96 embedding window. | To ni model openWakeWord: ne sprejme okna vdelav 16 x 96. | To ni model openWakeWord. Ne podpira vhodnega okna vektorskih predstavitev velikosti 16 x 96. | PREDLOG: preveriti strokovni izraz za embedding window |
| setup_remote_access | setupPasswordBeforeImport | Type an admin password above (at least 4 characters), then import the backup. | Zgoraj vnesite skrbniško geslo (vsaj 4 znaki), nato uvozite varnostno kopijo. | Zgoraj vnesite skrbniško geslo z vsaj 4 znaki, nato uvozite varnostno kopijo. | PREDLOG: tekoče navodilo z omejitvijo dolžine gesla |

### B13 · Opravila, uporabniške vloge in časovniki

| datoteka | kljuc | anglesko | slovensko | popravek | razlog |
|---|---|---|---|---|---|
| todo | todoUpcoming | Upcoming | Prihajajoče | Prihajajoča opravila | PREDLOG: ujemanje z besedo »opravila«, v glosarju je izraz še odprt |
| todo | todoOpenLabel | open | neopravljeno | · neopravljeno | PREDLOG: ločilo le, če številka in napis stojita v isti vrstici brez ločila |
| users | usersErrorPinInvalid | Enter a 4 to 8 digit PIN. | Vnesite kodo PIN s 4 do 8 števkami. | Vnesite kodo PIN, ki vsebuje od 4 do 8 števk. | PREDLOG: jasnejši zapis razpona |
| users | usersVisionSwitchAsk | Ask on recognition card | Vprašaj na kartici prepoznave | Vprašaj na kartici prepoznavanja | PREDLOG: različna izraza v C03 in C08, uskladitev z naslovom kartic |
| voice_match_enrollment | voiceMatchEnrollDoneDetail | {seconds} s of speech added. | Dodan govor: {seconds} s. | Trajanje dodanega govora: {seconds} s. | PREDLOG: jasnejša oznaka trajanja posnetka |
| voice_results | voiceFinancialOpen | Open: {value} | Otvoritev: {value} | Začetna cena: {value} | PREDLOG: natančnejša oznaka začetne cene |
| voice_results | voiceFinancialHigh | High: {value} | Najvišja: {value} | Najvišja cena: {value} | PREDLOG: če je dovolj prostora, poimenujte količino |
| voice_results | voiceFinancialLow | Low: {value} | Najnižja: {value} | Najnižja cena: {value} | PREDLOG: če je dovolj prostora, poimenujte količino |
| voice_results | voiceFinancialHigh24h | 24h High: {value} | Najvišja (24 h): {value} | Najvišja cena (24 h): {value} | PREDLOG: če je dovolj prostora, poimenujte količino |
| voice_results | voiceFinancialLow24h | 24h Low: {value} | Najnižja (24 h): {value} | Najnižja cena (24 h): {value} | PREDLOG: če je dovolj prostora, poimenujte količino |
| voice_results | voiceFinancialMarketCap | MCap: {value} | Tržna kap.: {value} | Tržna kapitalizacija: {value} | PREDLOG: če je dovolj prostora, razvežite kratico |

## Končno preverjanje

1. Preveri 629 različnih parov v A in 73 v B. Vrstice iz obeh sklopov se ne prekrivajo.
2. Preveri vsa sporočila z oznako `{count}`, zlasti pet parov iz uvoda in ločeni napis `todoOpenLabel`. Za preizkus uporabi 0, 1, 2, 3, 4, 5, 11, 12, 14, 21, 22, 101, 102, 103, 104, 111 in 112, kjer so te vrednosti smiselne.
3. Po prenosu primerjaj spremenljivke, število prelomov in tehnične oznake. Posebej preveri prazno vrstico med odstavkoma v vsakem od opozoril `screensaverNightTurnOffWarning` in `screensaverScreenOffWarning`.
4. Navedi število dejansko prenesenih, preskočenih in odprtih zapisov. Pri vsakem odstopanju navedi ime datoteke in ključ.
