"""Feature pages: one text per language, written by hand. No machine translation."""

P = "<p>{}</p>".format


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


FEATURES = {}

# ---------------------------------------------------------------- lean angle
FEATURES["lean"] = {
    "en": dict(
        slug="motorcycle-lean-angle-app",
        title="Motorcycle lean angle app for iPhone | Drivr",
        desc="Live lean angle on your motorbike, with your record left and right. Measured with GPS speed and the gyroscope, not just the tilt of your phone.",
        h1="Lean angle app for your motorbike",
        lead="Drivr shows your lean angle live in big digits, with your deepest angle left and right of the ride. Pick motorbike when you first open the app and the lean meter takes the place of the G-meter.",
        sections=[
            ("Why a phone alone gets it wrong", P("In a bend you barely feel a sideways force: you lean into it, and the phone leans with you. The accelerometer therefore sees almost nothing and cannot tell gravity from cornering force. Apps that only read the tilt of the phone can be ten degrees off.")
             + P("Drivr calculates the angle from the physics of the bend: the tangent of the lean angle equals speed times rate of turn, divided by g. Speed comes from GPS, the rate of turn from the gyroscope, and the phone's own roll angle refines the result. That is why the figure stays steady on a bumpy road.")),
            ("What you get", ul("Live lean angle with your record left and right of the current ride",
                                "Extra filtering for handlebar vibration and very large digits you can read with a visor down",
                                "Lean angle per bend on the trip map and records since you installed the app <span class='pill'>PRO</span>",
                                "Top speed and distance per ride, also in the friends competition <span class='pill'>PRO</span>")),
            ("Mounting tips", P("Use a solid handlebar mount with a vibration damper. Strong vibration can damage the camera stabiliser of an iPhone. Mount the phone in portrait or landscape, straight or slightly tilted: Drivr calibrates itself on the first straight stretch.")),
        ],
        faq=[
            ("Is the lean angle free?", "Yes. The live lean angle and your record of the ride are free. Drivr Pro adds the angle per bend on the map and your all-time records."),
            ("How accurate is it?", "Because Drivr combines GPS speed with the gyroscope, it is far steadier than apps that only use the tilt of the phone. Expect a few degrees of spread, more at very low speed when GPS is less precise."),
            ("Do I need to touch the phone while riding?", "No. Drivr starts measuring by itself and needs no input on the road. Set it up before you ride."),
            ("Does it work with gloves?", "You do not need to tap anything while riding. For setup, touchscreen gloves work like on any iPhone app."),
        ],
    ),
    "nl": dict(
        slug="hellingshoek-app-motor",
        title="Hellingshoek-app voor de motor op iPhone | Drivr",
        desc="Je hellingshoek live op de motor, met je record links en rechts. Gemeten met GPS-snelheid en de gyroscoop, niet alleen met de kanteling van je telefoon.",
        h1="Hellingshoek meten op de motor",
        lead="Drivr toont je hellingshoek live in grote cijfers, met de diepste hoek links en rechts van je rit. Kies bij de eerste start voor motor en de hellingshoekmeter neemt de plek van de G-meter in.",
        sections=[
            ("Waarom een telefoon het alleen niet goed meet", P("In een bocht voel je bijna geen zijwaartse kracht: je hangt erin, en de telefoon hangt mee. De versnellingsmeter ziet daardoor vrijwel niks en kan zwaartekracht en bochtkracht niet uit elkaar houden. Apps die alleen de kanteling van de telefoon lezen, zitten er al snel tien graden naast.")
             + P("Drivr rekent de hoek uit met de natuurkunde van de bocht: de tangens van de hellingshoek is snelheid maal draaisnelheid, gedeeld door g. De snelheid komt uit de GPS, de draaisnelheid uit de gyroscoop, en de rolhoek van de telefoon verfijnt de uitkomst. Daardoor blijft het getal rustig, ook op een hobbelige weg.")),
            ("Wat je krijgt", ul("Hellingshoek live, met je record links en rechts van de huidige rit",
                                 "Extra filter tegen trillingen van het stuur en heel grote cijfers, ook met je vizier dicht te lezen",
                                 "Hellingshoek per bocht op de kaart van je rit en records sinds je de app hebt <span class='pill'>PRO</span>",
                                 "Topsnelheid en afstand per rit, ook in de competitie met vrienden <span class='pill'>PRO</span>")),
            ("Tips voor de houder", P("Gebruik een stevige stuurhouder met trillingsdemper. Sterke trillingen kunnen de beeldstabilisatie van de iPhone-camera beschadigen. De telefoon mag staand of liggend, recht of iets scheef: Drivr kalibreert zichzelf op het eerste rechte stuk.")),
        ],
        faq=[
            ("Is de hellingshoek gratis?", "Ja. De hellingshoek live en je record van de rit zijn gratis. Drivr Pro voegt de hoek per bocht op de kaart en je records aller tijden toe."),
            ("Hoe nauwkeurig is het?", "Omdat Drivr GPS-snelheid combineert met de gyroscoop, is het veel stabieler dan apps die alleen de kanteling van de telefoon gebruiken. Reken op een paar graden spreiding, iets meer bij heel lage snelheid als de GPS minder precies is."),
            ("Moet ik de telefoon aanraken tijdens het rijden?", "Nee. Drivr begint vanzelf te meten en heeft onderweg niks van je nodig. Stel alles in voordat je vertrekt."),
            ("Werkt het met handschoenen?", "Tijdens het rijden hoef je niks aan te tikken. Voor het instellen werken touchscreenhandschoenen zoals bij elke iPhone-app."),
        ],
    ),
    "de": dict(
        slug="schraeglage-app-motorrad",
        title="Schräglage-App fürs Motorrad auf dem iPhone | Drivr",
        desc="Deine Schräglage live auf dem Motorrad, mit Rekord links und rechts. Gemessen mit GPS-Tempo und Gyroskop, nicht nur mit der Neigung des Handys.",
        h1="Schräglage messen auf dem Motorrad",
        lead="Drivr zeigt deine Schräglage live in großen Ziffern, dazu den tiefsten Winkel links und rechts der Fahrt. Wähle beim ersten Start Motorrad, dann ersetzt der Schräglagenmesser den G-Messer.",
        sections=[
            ("Warum ein Handy allein falsch misst", P("In der Kurve spürst du kaum Seitenkraft: Du legst dich hinein, und das Handy legt sich mit. Der Beschleunigungssensor sieht deshalb fast nichts und kann Schwerkraft und Fliehkraft nicht trennen. Apps, die nur die Neigung des Handys lesen, liegen schnell zehn Grad daneben.")
             + P("Drivr berechnet den Winkel aus der Physik der Kurve: Der Tangens der Schräglage ist Geschwindigkeit mal Drehrate, geteilt durch g. Das Tempo kommt vom GPS, die Drehrate vom Gyroskop, und der Rollwinkel des Handys verfeinert das Ergebnis. So bleibt die Zahl ruhig, auch auf welliger Straße.")),
            ("Was du bekommst", ul("Schräglage live, mit Rekord links und rechts der aktuellen Fahrt",
                                   "Zusätzlicher Filter gegen Lenkervibrationen und sehr große Ziffern, auch mit geschlossenem Visier lesbar",
                                   "Schräglage pro Kurve auf der Karte der Fahrt und Rekorde seit Installation <span class='pill'>PRO</span>",
                                   "Höchsttempo und Strecke pro Fahrt, auch im Wettbewerb mit Freunden <span class='pill'>PRO</span>")),
            ("Tipps zur Halterung", P("Nutze eine stabile Lenkerhalterung mit Vibrationsdämpfer. Starke Vibrationen können die Bildstabilisierung der iPhone-Kamera beschädigen. Das Handy darf hoch oder quer, gerade oder leicht schräg sitzen: Drivr kalibriert sich auf dem ersten geraden Stück selbst.")),
        ],
        faq=[
            ("Ist die Schräglage kostenlos?", "Ja. Die Live-Schräglage und dein Rekord der Fahrt sind kostenlos. Drivr Pro ergänzt den Winkel pro Kurve auf der Karte und deine Rekorde aller Zeiten."),
            ("Wie genau ist die Messung?", "Weil Drivr GPS-Tempo und Gyroskop kombiniert, ist sie viel stabiler als bei Apps, die nur die Neigung des Handys nutzen. Rechne mit wenigen Grad Streuung, etwas mehr bei sehr niedrigem Tempo, wenn das GPS ungenauer ist."),
            ("Muss ich das Handy während der Fahrt bedienen?", "Nein. Drivr misst von selbst und braucht unterwegs keine Eingabe. Richte alles vor der Fahrt ein."),
            ("Funktioniert es mit Handschuhen?", "Während der Fahrt musst du nichts antippen. Zum Einrichten funktionieren Touchscreen-Handschuhe wie bei jeder iPhone-App."),
        ],
    ),
    "fr": dict(
        slug="appli-angle-inclinaison-moto",
        title="Appli d'angle d'inclinaison moto pour iPhone | Drivr",
        desc="Votre angle d'inclinaison en direct à moto, avec le record à gauche et à droite. Mesuré avec la vitesse GPS et le gyroscope, pas seulement l'inclinaison du téléphone.",
        h1="Mesurer l'angle d'inclinaison à moto",
        lead="Drivr affiche votre angle d'inclinaison en direct, en grands chiffres, avec l'angle le plus fort à gauche et à droite du trajet. Choisissez moto au premier lancement et l'inclinomètre remplace l'accéléromètre G.",
        sections=[
            ("Pourquoi un téléphone seul se trompe", P("En virage, on ne ressent presque aucune force latérale : on se penche, et le téléphone se penche avec nous. L'accéléromètre ne voit donc presque rien et ne sait pas séparer la gravité de la force centrifuge. Les applis qui lisent seulement l'inclinaison du téléphone peuvent se tromper de dix degrés.")
             + P("Drivr calcule l'angle à partir de la physique du virage : la tangente de l'angle vaut la vitesse multipliée par la vitesse de rotation, divisée par g. La vitesse vient du GPS, la rotation du gyroscope, et l'angle de roulis du téléphone affine le résultat. Le chiffre reste stable, même sur une route bosselée.")),
            ("Ce que vous obtenez", ul("Angle d'inclinaison en direct, avec le record à gauche et à droite du trajet en cours",
                                       "Filtre supplémentaire contre les vibrations du guidon et très grands chiffres, lisibles visière fermée",
                                       "Angle par virage sur la carte du trajet et records depuis l'installation <span class='pill'>PRO</span>",
                                       "Vitesse maximale et distance par trajet, aussi dans la compétition entre amis <span class='pill'>PRO</span>")),
            ("Conseils de fixation", P("Utilisez un support de guidon rigide avec amortisseur de vibrations. De fortes vibrations peuvent abîmer la stabilisation de l'appareil photo de l'iPhone. Le téléphone peut être en portrait ou en paysage, droit ou un peu incliné : Drivr se calibre seul sur la première ligne droite.")),
        ],
        faq=[
            ("L'angle d'inclinaison est-il gratuit ?", "Oui. L'angle en direct et le record du trajet sont gratuits. Drivr Pro ajoute l'angle par virage sur la carte et vos records de tous les temps."),
            ("Quelle est la précision ?", "Comme Drivr combine la vitesse GPS et le gyroscope, la mesure est bien plus stable qu'avec une appli qui lit seulement l'inclinaison du téléphone. Comptez quelques degrés d'écart, un peu plus à très basse vitesse quand le GPS est moins précis."),
            ("Faut-il toucher le téléphone en roulant ?", "Non. Drivr mesure tout seul et n'a besoin de rien sur la route. Réglez tout avant de partir."),
            ("Ça marche avec des gants ?", "En roulant, vous n'avez rien à toucher. Pour le réglage, des gants tactiles fonctionnent comme avec n'importe quelle appli iPhone."),
        ],
    ),
    "es": dict(
        slug="app-angulo-inclinacion-moto",
        title="App de ángulo de inclinación para moto en iPhone | Drivr",
        desc="Tu ángulo de inclinación en directo en la moto, con tu récord a izquierda y derecha. Medido con la velocidad GPS y el giroscopio, no solo con la inclinación del móvil.",
        h1="Mide tu ángulo de inclinación en moto",
        lead="Drivr muestra tu ángulo de inclinación en directo con cifras grandes, junto con el ángulo máximo a izquierda y derecha del trayecto. Elige moto al abrir la app por primera vez y el medidor de inclinación ocupa el lugar del medidor G.",
        sections=[
            ("Por qué un móvil solo mide mal", P("En una curva apenas notas fuerza lateral: te inclinas y el móvil se inclina contigo. Por eso el acelerómetro casi no ve nada y no distingue la gravedad de la fuerza en curva. Las apps que solo leen la inclinación del móvil pueden fallar por diez grados.")
             + P("Drivr calcula el ángulo con la física de la curva: la tangente del ángulo es la velocidad por la velocidad de giro, dividido entre g. La velocidad viene del GPS, el giro del giroscopio, y el ángulo de balanceo del móvil afina el resultado. Así la cifra se mantiene estable, incluso en asfalto irregular.")),
            ("Qué obtienes", ul("Ángulo de inclinación en directo, con tu récord a izquierda y derecha del trayecto actual",
                                "Filtro extra para las vibraciones del manillar y cifras muy grandes, legibles con la visera bajada",
                                "Ángulo por curva en el mapa del trayecto y récords desde que instalaste la app <span class='pill'>PRO</span>",
                                "Velocidad máxima y distancia por trayecto, también en la competición con amigos <span class='pill'>PRO</span>")),
            ("Consejos de montaje", P("Usa un soporte de manillar firme con amortiguador de vibraciones. Las vibraciones fuertes pueden dañar el estabilizador de la cámara del iPhone. El móvil puede ir en vertical u horizontal, recto o algo inclinado: Drivr se calibra solo en la primera recta.")),
        ],
        faq=[
            ("¿El ángulo de inclinación es gratis?", "Sí. El ángulo en directo y el récord del trayecto son gratis. Drivr Pro añade el ángulo por curva en el mapa y tus récords de siempre."),
            ("¿Qué precisión tiene?", "Al combinar la velocidad GPS con el giroscopio, es mucho más estable que las apps que solo usan la inclinación del móvil. Cuenta con unos pocos grados de margen, algo más a muy baja velocidad, cuando el GPS es menos preciso."),
            ("¿Tengo que tocar el móvil mientras conduzco?", "No. Drivr empieza a medir solo y no necesita nada en carretera. Configúralo antes de salir."),
            ("¿Funciona con guantes?", "Mientras conduces no tienes que tocar nada. Para configurarlo, los guantes táctiles funcionan como en cualquier app de iPhone."),
        ],
    ),
    "it": dict(
        slug="app-angolo-piega-moto",
        title="App angolo di piega per moto su iPhone | Drivr",
        desc="Il tuo angolo di piega in tempo reale in moto, con il record a sinistra e a destra. Misurato con la velocità GPS e il giroscopio, non solo con l'inclinazione del telefono.",
        h1="Misura l'angolo di piega in moto",
        lead="Drivr mostra l'angolo di piega in tempo reale con cifre grandi, insieme alla piega massima a sinistra e a destra del giro. Scegli moto al primo avvio e il misuratore di piega prende il posto del G-meter.",
        sections=[
            ("Perché un telefono da solo sbaglia", P("In curva non senti quasi nessuna forza laterale: ti pieghi e il telefono si piega con te. L'accelerometro quindi non vede quasi nulla e non separa la gravità dalla forza in curva. Le app che leggono solo l'inclinazione del telefono possono sbagliare di dieci gradi.")
             + P("Drivr calcola l'angolo dalla fisica della curva: la tangente dell'angolo è la velocità per la velocità di rotazione, diviso g. La velocità arriva dal GPS, la rotazione dal giroscopio, e l'angolo di rollio del telefono affina il risultato. Così il numero resta stabile anche su asfalto sconnesso.")),
            ("Cosa ottieni", ul("Angolo di piega in tempo reale, con il record a sinistra e a destra del giro attuale",
                                "Filtro aggiuntivo per le vibrazioni del manubrio e cifre molto grandi, leggibili a visiera chiusa",
                                "Piega per curva sulla mappa del giro e record da quando hai l'app <span class='pill'>PRO</span>",
                                "Velocità massima e distanza per giro, anche nella sfida tra amici <span class='pill'>PRO</span>")),
            ("Consigli per il supporto", P("Usa un supporto da manubrio robusto con smorzatore di vibrazioni. Le vibrazioni forti possono danneggiare lo stabilizzatore della fotocamera dell'iPhone. Il telefono può stare in verticale o in orizzontale, dritto o un po' inclinato: Drivr si calibra da solo sul primo rettilineo.")),
        ],
        faq=[
            ("L'angolo di piega è gratuito?", "Sì. L'angolo in tempo reale e il record del giro sono gratuiti. Drivr Pro aggiunge la piega per curva sulla mappa e i record di sempre."),
            ("Quanto è preciso?", "Combinando velocità GPS e giroscopio, è molto più stabile delle app che usano solo l'inclinazione del telefono. Conta su pochi gradi di scarto, qualcuno in più a velocità molto bassa, quando il GPS è meno preciso."),
            ("Devo toccare il telefono mentre guido?", "No. Drivr misura da solo e non ha bisogno di nulla durante il giro. Impostalo prima di partire."),
            ("Funziona con i guanti?", "Durante la guida non devi toccare nulla. Per le impostazioni, i guanti touch funzionano come con qualsiasi app per iPhone."),
        ],
    ),
}

# ---------------------------------------------------------------- OBD
FEATURES["obd"] = {
    "en": dict(
        slug="obd2-app-iphone",
        title="OBD2 app for iPhone: fault codes and live engine data | Drivr",
        desc="Read fault codes, readiness and live engine data on your iPhone with a Bluetooth LE OBD2 adapter. Which adapter works, which cars are supported, and what it costs.",
        h1="OBD2 on your iPhone",
        lead="Plug a small Bluetooth adapter into your car's OBD port and Drivr reads fault codes, readiness status and live engine values next to your speed. Drivr itself is free to download; OBD diagnostics are part of Drivr Pro, which you can try free for a week.",
        sections=[
            ("Which adapter works", P("An iPhone only talks to OBD adapters with <strong>Bluetooth Low Energy</strong> (BLE). Classic Bluetooth adapters, the cheapest ELM327 clones, pair with Android but never show up on an iPhone. Look for an ELM327 compatible adapter that says BLE or Bluetooth 4.0 or newer and mentions iOS. Wi-Fi adapters are not supported.")
             + P("You do not pair the adapter in the iPhone's Bluetooth settings. Open Drivr, go to OBD diagnostics and pick the adapter from the list.")),
            ("What Drivr reads", ul("Stored and pending fault codes, with a short description, and clearing them after a repair",
                                    "Readiness status: which emission tests the car has completed, useful before an inspection",
                                    "Vehicle identification number (VIN)",
                                    "Live speed, engine speed (rpm) and coolant temperature, shown next to your GPS speed")),
            ("Which cars", P("Almost every car with an OBD2 port speaks the same standard set of codes. In the EU that means petrol cars from 2001 and diesels from 2004, in the US every car since model year 1996. Electric cars often keep battery data in brand-specific codes, so not every value is available on every EV.")),
        ],
        faq=[
            ("Is the OBD function free?", "Drivr is free to download, and OBD diagnostics are part of Drivr Pro. The yearly plan starts with a free week, so you can check whether your car and adapter work before you pay."),
            ("Why does my adapter not show up?", "Most likely it uses classic Bluetooth, which iPhones do not support for OBD. Check that the adapter says Bluetooth Low Energy or BLE. Also make sure the ignition is on."),
            ("Can clearing codes hurt my car?", "Clearing removes the stored codes and resets the readiness status. Do it only after the fault has been fixed, and not just before an inspection, because the car first needs to complete its self-tests again."),
            ("Does Drivr need OBD for speed?", "No. Speed, speed limits, G-meter and everything else work with GPS and the phone's sensors. OBD is an optional extra."),
        ],
    ),
    "nl": dict(
        slug="obd-app-iphone",
        title="OBD-app voor iPhone: foutcodes en motorwaarden uitlezen | Drivr",
        desc="Lees foutcodes, keuringsklaar-status en live motorwaarden uit op je iPhone met een Bluetooth LE OBD-stekker. Welke stekker werkt, welke auto's en wat het kost.",
        h1="OBD uitlezen met je iPhone",
        lead="Steek een kleine Bluetooth-stekker in de OBD-poort van je auto en Drivr leest foutcodes, de keuringsklaar-status en live motorwaarden uit, naast je snelheid. Drivr zelf is gratis; OBD-diagnose hoort bij Drivr Pro, dat je een week gratis kunt proberen.",
        sections=[
            ("Welke stekker werkt", P("Een iPhone praat alleen met OBD-stekkers met <strong>Bluetooth Low Energy</strong> (BLE). Stekkers met klassieke Bluetooth, zoals de goedkoopste ELM327-klonen, werken met Android maar verschijnen nooit op een iPhone. Kies een ELM327-compatibele stekker waarop BLE of Bluetooth 4.0 of nieuwer staat en die iOS noemt. Wifi-stekkers worden niet ondersteund.")
             + P("Je koppelt de stekker niet in de Bluetooth-instellingen van je iPhone. Open Drivr, ga naar OBD-diagnose en kies de stekker uit de lijst.")),
            ("Wat Drivr uitleest", ul("Opgeslagen en wachtende foutcodes, met een korte omschrijving, en wissen na een reparatie",
                                      "Keuringsklaar-status: welke emissietests de auto heeft afgerond, handig voor de APK",
                                      "Chassisnummer (VIN)",
                                      "Live snelheid, toerental en koelvloeistoftemperatuur, naast je GPS-snelheid")),
            ("Welke auto's", P("Bijna elke auto met een OBD2-poort spreekt dezelfde standaardcodes. In de EU zijn dat benzineauto's vanaf 2001 en diesels vanaf 2004, in de VS elke auto vanaf modeljaar 1996. Elektrische auto's bewaren accugegevens vaak in eigen codes per merk, dus niet elke waarde is bij elke EV beschikbaar.")),
        ],
        faq=[
            ("Is de OBD-functie gratis?", "Drivr is gratis te downloaden en OBD-diagnose hoort bij Drivr Pro. Het jaarabonnement begint met een gratis week, zodat je kunt checken of je auto en stekker werken voordat je betaalt."),
            ("Waarom zie ik mijn stekker niet?", "Waarschijnlijk gebruikt hij klassieke Bluetooth, en die ondersteunt een iPhone niet voor OBD. Kijk of er Bluetooth Low Energy of BLE op staat. Zet ook het contact aan."),
            ("Kan foutcodes wissen kwaad?", "Wissen haalt de opgeslagen codes weg en zet de keuringsklaar-status terug. Doe het alleen nadat de storing is verholpen, en niet vlak voor de APK, want de auto moet zijn zelftests eerst opnieuw doen."),
            ("Heeft Drivr OBD nodig voor de snelheid?", "Nee. Snelheid, limieten, G-meter en de rest werken met GPS en de sensoren van je telefoon. OBD is een extra."),
        ],
    ),
    "de": dict(
        slug="obd2-app-iphone",
        title="OBD2-App fürs iPhone: Fehlercodes und Motordaten auslesen | Drivr",
        desc="Fehlercodes, Readiness und Live-Motordaten auf dem iPhone auslesen, mit einem Bluetooth-LE-OBD2-Adapter. Welcher Adapter passt, welche Autos und was es kostet.",
        h1="OBD2 mit dem iPhone auslesen",
        lead="Steck einen kleinen Bluetooth-Adapter in die OBD-Buchse deines Autos, und Drivr liest Fehlercodes, den Readiness-Status und Live-Motorwerte aus, direkt neben deinem Tempo. Drivr selbst ist kostenlos; die OBD-Diagnose gehört zu Drivr Pro, das du eine Woche gratis testen kannst.",
        sections=[
            ("Welcher Adapter funktioniert", P("Ein iPhone spricht nur mit OBD-Adaptern mit <strong>Bluetooth Low Energy</strong> (BLE). Adapter mit klassischem Bluetooth, etwa die billigsten ELM327-Klone, laufen mit Android, tauchen auf dem iPhone aber nie auf. Achte auf einen ELM327-kompatiblen Adapter mit BLE oder Bluetooth 4.0 oder neuer und iOS-Angabe. WLAN-Adapter werden nicht unterstützt.")
             + P("Du koppelst den Adapter nicht in den Bluetooth-Einstellungen des iPhones. Öffne Drivr, geh zu OBD-Diagnose und wähle den Adapter aus der Liste.")),
            ("Was Drivr ausliest", ul("Gespeicherte und anstehende Fehlercodes mit kurzer Beschreibung, und Löschen nach der Reparatur",
                                      "Readiness-Status: welche Abgastests das Auto abgeschlossen hat, praktisch vor der HU",
                                      "Fahrgestellnummer (VIN)",
                                      "Live-Tempo, Drehzahl und Kühlmitteltemperatur neben deinem GPS-Tempo")),
            ("Welche Autos", P("Fast jedes Auto mit OBD2-Buchse spricht denselben Standard. In der EU sind das Benziner ab 2001 und Diesel ab 2004, in den USA jedes Auto ab Modelljahr 1996. Elektroautos legen Batteriedaten oft in herstellereigenen Codes ab, deshalb ist nicht jeder Wert bei jedem E-Auto verfügbar.")),
        ],
        faq=[
            ("Ist die OBD-Funktion kostenlos?", "Drivr ist kostenlos, die OBD-Diagnose gehört zu Drivr Pro. Das Jahresabo beginnt mit einer Gratiswoche, so kannst du prüfen, ob Auto und Adapter funktionieren, bevor du zahlst."),
            ("Warum erscheint mein Adapter nicht?", "Wahrscheinlich nutzt er klassisches Bluetooth, das iPhones für OBD nicht unterstützen. Prüfe, ob Bluetooth Low Energy oder BLE draufsteht, und schalte die Zündung ein."),
            ("Kann das Löschen von Fehlercodes schaden?", "Löschen entfernt die gespeicherten Codes und setzt den Readiness-Status zurück. Mach es nur, wenn der Fehler behoben ist, und nicht kurz vor der HU, denn das Auto muss seine Selbsttests erst wieder durchlaufen."),
            ("Braucht Drivr OBD für das Tempo?", "Nein. Tempo, Tempolimits, G-Messer und alles andere laufen über GPS und die Sensoren des Handys. OBD ist ein Extra."),
        ],
    ),
    "fr": dict(
        slug="appli-obd2-iphone",
        title="Appli OBD2 pour iPhone : codes défaut et données moteur | Drivr",
        desc="Lisez les codes défaut, l'état de préparation et les données moteur en direct sur iPhone avec un adaptateur OBD2 Bluetooth LE. Quel adaptateur, quelles voitures, quel prix.",
        h1="L'OBD2 sur votre iPhone",
        lead="Branchez un petit adaptateur Bluetooth sur la prise OBD de votre voiture et Drivr lit les codes défaut, l'état de préparation et les valeurs moteur en direct, à côté de votre vitesse. Drivr est gratuit ; le diagnostic OBD fait partie de Drivr Pro, que vous pouvez essayer gratuitement une semaine.",
        sections=[
            ("Quel adaptateur fonctionne", P("Un iPhone ne communique qu'avec les adaptateurs OBD en <strong>Bluetooth Low Energy</strong> (BLE). Les adaptateurs en Bluetooth classique, comme les clones ELM327 les moins chers, marchent sous Android mais n'apparaissent jamais sur un iPhone. Choisissez un adaptateur compatible ELM327 marqué BLE ou Bluetooth 4.0 ou plus, avec la mention iOS. Les adaptateurs Wi-Fi ne sont pas pris en charge.")
             + P("Ne jumelez pas l'adaptateur dans les réglages Bluetooth de l'iPhone. Ouvrez Drivr, allez dans Diagnostic OBD et choisissez l'adaptateur dans la liste.")),
            ("Ce que Drivr lit", ul("Codes défaut enregistrés et en attente, avec une courte description, et effacement après réparation",
                                    "État de préparation : les tests antipollution terminés par la voiture, utile avant le contrôle technique",
                                    "Numéro de châssis (VIN)",
                                    "Vitesse, régime moteur et température du liquide de refroidissement en direct, à côté de la vitesse GPS")),
            ("Quelles voitures", P("Presque toutes les voitures avec une prise OBD2 parlent le même standard. Dans l'UE, ce sont les voitures essence depuis 2001 et diesel depuis 2004, aux États-Unis toutes depuis le millésime 1996. Les voitures électriques gardent souvent les données de batterie dans des codes propres à la marque, donc toutes les valeurs ne sont pas disponibles sur chaque modèle.")),
        ],
        faq=[
            ("La fonction OBD est-elle gratuite ?", "Drivr est gratuit et le diagnostic OBD fait partie de Drivr Pro. L'abonnement annuel commence par une semaine offerte, pour vérifier que votre voiture et votre adaptateur fonctionnent avant de payer."),
            ("Pourquoi mon adaptateur n'apparaît pas ?", "Il utilise sans doute le Bluetooth classique, que l'iPhone ne prend pas en charge pour l'OBD. Vérifiez la mention Bluetooth Low Energy ou BLE, et mettez le contact."),
            ("Effacer les codes peut-il nuire ?", "L'effacement supprime les codes enregistrés et remet l'état de préparation à zéro. Faites-le seulement après réparation, et pas juste avant le contrôle technique, car la voiture doit refaire ses autotests."),
            ("Drivr a-t-il besoin de l'OBD pour la vitesse ?", "Non. Vitesse, limitations, accéléromètre et le reste fonctionnent avec le GPS et les capteurs du téléphone. L'OBD est un extra."),
        ],
    ),
    "es": dict(
        slug="app-obd2-iphone",
        title="App OBD2 para iPhone: códigos de avería y datos del motor | Drivr",
        desc="Lee códigos de avería, estado de preparación y datos del motor en directo en tu iPhone con un adaptador OBD2 Bluetooth LE. Qué adaptador, qué coches y cuánto cuesta.",
        h1="OBD2 en tu iPhone",
        lead="Conecta un pequeño adaptador Bluetooth a la toma OBD de tu coche y Drivr lee los códigos de avería, el estado de preparación y los valores del motor en directo, junto a tu velocidad. Drivr es gratis; el diagnóstico OBD forma parte de Drivr Pro, que puedes probar gratis una semana.",
        sections=[
            ("Qué adaptador funciona", P("Un iPhone solo se comunica con adaptadores OBD con <strong>Bluetooth Low Energy</strong> (BLE). Los adaptadores con Bluetooth clásico, como los clones ELM327 más baratos, funcionan con Android pero nunca aparecen en un iPhone. Busca un adaptador compatible con ELM327 que indique BLE o Bluetooth 4.0 o superior y que mencione iOS. Los adaptadores wifi no son compatibles.")
             + P("No emparejes el adaptador en los ajustes de Bluetooth del iPhone. Abre Drivr, ve a Diagnóstico OBD y elige el adaptador de la lista.")),
            ("Qué lee Drivr", ul("Códigos de avería guardados y pendientes, con una breve descripción, y borrado tras la reparación",
                                 "Estado de preparación: qué pruebas de emisiones ha completado el coche, útil antes de la ITV",
                                 "Número de bastidor (VIN)",
                                 "Velocidad, revoluciones y temperatura del refrigerante en directo, junto a tu velocidad GPS")),
            ("Qué coches", P("Casi todos los coches con toma OBD2 usan el mismo estándar. En la UE son los gasolina desde 2001 y los diésel desde 2004; en Estados Unidos, todos desde el año modelo 1996. Los eléctricos suelen guardar los datos de batería en códigos propios de cada marca, así que no todos los valores están disponibles en cada modelo.")),
        ],
        faq=[
            ("¿La función OBD es gratis?", "Drivr se descarga gratis y el diagnóstico OBD forma parte de Drivr Pro. La suscripción anual empieza con una semana gratis, así puedes comprobar que tu coche y tu adaptador funcionan antes de pagar."),
            ("¿Por qué no aparece mi adaptador?", "Lo más probable es que use Bluetooth clásico, que el iPhone no admite para OBD. Comprueba que indique Bluetooth Low Energy o BLE, y pon el contacto."),
            ("¿Borrar códigos puede dañar el coche?", "Borrar elimina los códigos guardados y reinicia el estado de preparación. Hazlo solo después de reparar la avería, y no justo antes de la ITV, porque el coche tiene que repetir sus autodiagnósticos."),
            ("¿Drivr necesita OBD para la velocidad?", "No. La velocidad, los límites, el medidor G y todo lo demás funcionan con el GPS y los sensores del móvil. El OBD es un extra."),
        ],
    ),
    "it": dict(
        slug="app-obd2-iphone",
        title="App OBD2 per iPhone: codici errore e dati motore | Drivr",
        desc="Leggi codici errore, stato di prontezza e dati motore in tempo reale su iPhone con un adattatore OBD2 Bluetooth LE. Quale adattatore, quali auto e quanto costa.",
        h1="OBD2 sul tuo iPhone",
        lead="Collega un piccolo adattatore Bluetooth alla presa OBD dell'auto e Drivr legge i codici errore, lo stato di prontezza e i valori del motore in tempo reale, accanto alla tua velocità. Drivr è gratuito; la diagnosi OBD fa parte di Drivr Pro, che puoi provare gratis per una settimana.",
        sections=[
            ("Quale adattatore funziona", P("Un iPhone comunica solo con adattatori OBD <strong>Bluetooth Low Energy</strong> (BLE). Gli adattatori con Bluetooth classico, come i cloni ELM327 più economici, funzionano con Android ma non compaiono mai su iPhone. Scegli un adattatore compatibile ELM327 con la dicitura BLE o Bluetooth 4.0 o superiore e che citi iOS. Gli adattatori Wi-Fi non sono supportati.")
             + P("Non abbinare l'adattatore nelle impostazioni Bluetooth dell'iPhone. Apri Drivr, vai su Diagnosi OBD e scegli l'adattatore dall'elenco.")),
            ("Cosa legge Drivr", ul("Codici errore memorizzati e in attesa, con una breve descrizione, e cancellazione dopo la riparazione",
                                    "Stato di prontezza: quali test sulle emissioni l'auto ha completato, utile prima della revisione",
                                    "Numero di telaio (VIN)",
                                    "Velocità, giri motore e temperatura del liquido di raffreddamento in tempo reale, accanto alla velocità GPS")),
            ("Quali auto", P("Quasi tutte le auto con presa OBD2 usano lo stesso standard. Nell'UE sono le auto a benzina dal 2001 e le diesel dal 2004, negli Stati Uniti tutte dall'anno modello 1996. Le auto elettriche spesso tengono i dati della batteria in codici propri di ogni marca, quindi non tutti i valori sono disponibili su ogni modello.")),
        ],
        faq=[
            ("La funzione OBD è gratuita?", "Drivr si scarica gratis e la diagnosi OBD fa parte di Drivr Pro. L'abbonamento annuale inizia con una settimana gratuita, così puoi verificare che auto e adattatore funzionino prima di pagare."),
            ("Perché il mio adattatore non compare?", "Probabilmente usa il Bluetooth classico, che l'iPhone non supporta per l'OBD. Controlla che riporti Bluetooth Low Energy o BLE, e accendi il quadro."),
            ("Cancellare i codici può fare danni?", "La cancellazione elimina i codici memorizzati e azzera lo stato di prontezza. Fallo solo dopo la riparazione, e non subito prima della revisione, perché l'auto deve ripetere i suoi autotest."),
            ("Drivr ha bisogno dell'OBD per la velocità?", "No. Velocità, limiti, G-meter e tutto il resto funzionano con il GPS e i sensori del telefono. L'OBD è un extra."),
        ],
    ),
}

# ---------------------------------------------------------------- HUD
FEATURES["hud"] = {
    "en": dict(
        slug="hud-windshield-app",
        title="HUD app for your windshield: speed reflected on the glass | Drivr",
        desc="Turn your iPhone into a head-up display. Drivr mirrors your speed so it reflects in the windshield. How to set it up, when it works best, and what it costs (nothing).",
        h1="A head-up display from your iPhone",
        lead="Lay your phone flat under the windshield and Drivr mirrors the screen, so your speed appears on the glass in front of you, the right way round. HUD mode is free.",
        sections=[
            ("How to set it up", ul("Turn on Settings, Display, HUD mode.",
                                    "Lay the phone flat on the dashboard, close to the windshield, with the top of the phone towards you.",
                                    "Turn screen brightness all the way up. A non-slip mat keeps the phone in place.",
                                    "Adjust your seat until the digits sit just below your line of sight.")),
            ("When it works best", P("At dusk and at night the reflection is sharp and calm. In bright daylight it fades, as with any phone HUD. In HUD mode Drivr drops the background grid and glow and shows only clean digits on black, because anything else would reflect as a grey haze.")
             + P("Windshields with a wedge-shaped HUD layer or a strongly curved rake can show a faint double image. Moving the phone a little forward or back usually fixes that.")),
            ("What you see", P("Your speed in large segment digits, in the colour you pick. With Drivr Pro the speed limit shows too, and the digits turn orange when you go over. Ice blue, white and grey are free; Pro adds every other colour and finish.")),
        ],
        faq=[
            ("Is HUD mode free?", "Yes. Mirroring for the windshield is part of the free app."),
            ("Does it drain the battery?", "Full brightness uses more power than normal. Keep the phone on a charger for longer drives."),
            ("Does the phone get hot on the dashboard?", "In direct summer sun a phone can overheat and dim itself. In that case use a normal mount and the regular view."),
            ("Can I use it on a motorbike?", "No, mirroring only makes sense behind a windshield. In motorbike mode the option is hidden."),
        ],
    ),
    "nl": dict(
        slug="hud-app-voorruit",
        title="HUD-app voor je voorruit: je snelheid in het glas | Drivr",
        desc="Maak van je iPhone een head-up display. Drivr spiegelt je snelheid zodat die in de voorruit weerspiegelt. Zo stel je het in, wanneer het het best werkt en wat het kost (niks).",
        h1="Een head-up display van je iPhone",
        lead="Leg je telefoon plat onder de voorruit en Drivr spiegelt het beeld, zodat je snelheid goed leesbaar in het glas voor je verschijnt. De HUD-stand is gratis.",
        sections=[
            ("Zo stel je het in", ul("Zet Instellingen, Weergave, HUD-stand aan.",
                                     "Leg de telefoon plat op het dashboard, dicht bij de voorruit, met de bovenkant naar je toe.",
                                     "Zet de helderheid helemaal open. Een antislipmatje houdt de telefoon op zijn plek.",
                                     "Stel je stoel zo in dat de cijfers net onder je kijklijn vallen.")),
            ("Wanneer het het best werkt", P("In de schemering en 's nachts is de weerspiegeling scherp en rustig. Bij fel daglicht vervaagt hij, zoals bij elke telefoon-HUD. In de HUD-stand laat Drivr het raster en de gloed weg en toont hij alleen strakke cijfers op zwart, want al het andere zou als grijze waas in het glas staan.")
             + P("Voorruiten met een wigvormige HUD-laag of een sterke helling kunnen een licht dubbel beeld geven. De telefoon iets naar voren of naar achteren schuiven helpt meestal.")),
            ("Wat je ziet", P("Je snelheid in grote segmentcijfers, in de kleur die je kiest. Met Drivr Pro staat ook de limiet erbij, en worden de cijfers oranje als je te hard gaat. IJsblauw, wit en grijs zijn gratis; Pro voegt alle andere kleuren en afwerkingen toe.")),
        ],
        faq=[
            ("Is de HUD-stand gratis?", "Ja. Spiegelen voor de voorruit zit in de gratis app."),
            ("Kost het veel batterij?", "Volle helderheid kost meer stroom dan normaal. Leg de telefoon aan de lader bij langere ritten."),
            ("Wordt de telefoon niet te warm op het dashboard?", "In de volle zomerzon kan een telefoon oververhit raken en zichzelf dimmen. Gebruik dan een gewone houder en de normale weergave."),
            ("Kan het op de motor?", "Nee, spiegelen heeft alleen zin achter een voorruit. In de motorstand is de optie verborgen."),
        ],
    ),
    "de": dict(
        slug="hud-app-windschutzscheibe",
        title="HUD-App für die Windschutzscheibe: Tempo in der Scheibe | Drivr",
        desc="Mach dein iPhone zum Head-up-Display. Drivr spiegelt dein Tempo, damit es sich in der Windschutzscheibe zeigt. So richtest du es ein, wann es am besten wirkt und was es kostet (nichts).",
        h1="Ein Head-up-Display aus deinem iPhone",
        lead="Leg dein Handy flach unter die Windschutzscheibe, und Drivr spiegelt das Bild, sodass dein Tempo richtig herum in der Scheibe vor dir erscheint. Der HUD-Modus ist kostenlos.",
        sections=[
            ("So richtest du es ein", ul("Schalte Einstellungen, Anzeige, HUD-Modus ein.",
                                         "Leg das Handy flach aufs Armaturenbrett, nah an die Scheibe, mit der Oberseite zu dir.",
                                         "Dreh die Helligkeit ganz auf. Eine Antirutschmatte hält das Handy an seinem Platz.",
                                         "Stell den Sitz so ein, dass die Ziffern knapp unter deiner Blicklinie liegen.")),
            ("Wann es am besten wirkt", P("In der Dämmerung und nachts ist die Spiegelung scharf und ruhig. Bei grellem Tageslicht verblasst sie, wie bei jedem Handy-HUD. Im HUD-Modus lässt Drivr Raster und Leuchten weg und zeigt nur klare Ziffern auf Schwarz, denn alles andere würde als grauer Schleier in der Scheibe stehen.")
             + P("Scheiben mit keilförmiger HUD-Folie oder starker Neigung können ein leichtes Doppelbild zeigen. Das Handy etwas nach vorn oder hinten zu schieben, hilft meistens.")),
            ("Was du siehst", P("Dein Tempo in großen Segmentziffern, in der Farbe deiner Wahl. Mit Drivr Pro steht auch das Tempolimit daneben, und die Ziffern werden orange, wenn du zu schnell bist. Eisblau, Weiß und Grau sind kostenlos; Pro bringt alle anderen Farben und Oberflächen.")),
        ],
        faq=[
            ("Ist der HUD-Modus kostenlos?", "Ja. Das Spiegeln für die Windschutzscheibe gehört zur kostenlosen App."),
            ("Kostet es viel Akku?", "Volle Helligkeit braucht mehr Strom als sonst. Häng das Handy bei längeren Fahrten ans Ladekabel."),
            ("Wird das Handy auf dem Armaturenbrett nicht zu heiß?", "In praller Sommersonne kann ein Handy überhitzen und sich selbst dimmen. Nutze dann eine normale Halterung und die normale Ansicht."),
            ("Geht das auch auf dem Motorrad?", "Nein, Spiegeln ergibt nur hinter einer Windschutzscheibe Sinn. Im Motorradmodus ist die Option ausgeblendet."),
        ],
    ),
    "fr": dict(
        slug="appli-hud-pare-brise",
        title="Appli HUD pour le pare-brise : la vitesse dans la vitre | Drivr",
        desc="Transformez votre iPhone en affichage tête haute. Drivr inverse l'écran pour que votre vitesse se reflète dans le pare-brise. Réglage, meilleures conditions et prix (rien).",
        h1="Un affichage tête haute avec votre iPhone",
        lead="Posez votre téléphone à plat sous le pare-brise et Drivr inverse l'écran, pour que votre vitesse apparaisse à l'endroit dans la vitre devant vous. Le mode HUD est gratuit.",
        sections=[
            ("Comment le régler", ul("Activez Réglages, Affichage, Mode HUD.",
                                     "Posez le téléphone à plat sur le tableau de bord, près du pare-brise, le haut du téléphone vers vous.",
                                     "Montez la luminosité au maximum. Un tapis antidérapant garde le téléphone en place.",
                                     "Réglez votre siège pour que les chiffres soient juste sous votre ligne de regard.")),
            ("Quand ça marche le mieux", P("Au crépuscule et la nuit, le reflet est net et calme. En plein soleil il s'estompe, comme pour tout HUD sur téléphone. En mode HUD, Drivr retire la grille et la lueur de fond et n'affiche que des chiffres nets sur du noir, car tout le reste se refléterait comme un voile gris.")
             + P("Les pare-brise avec un film HUD en biseau ou très inclinés peuvent créer un léger dédoublement. Avancer ou reculer un peu le téléphone suffit en général.")),
            ("Ce que vous voyez", P("Votre vitesse en grands chiffres à segments, dans la couleur de votre choix. Avec Drivr Pro, la limitation s'affiche aussi et les chiffres passent à l'orange en cas de dépassement. Bleu glacier, blanc et gris sont gratuits ; Pro ajoute toutes les autres couleurs et finitions.")),
        ],
        faq=[
            ("Le mode HUD est-il gratuit ?", "Oui. L'inversion pour le pare-brise fait partie de l'appli gratuite."),
            ("Ça vide la batterie ?", "La luminosité maximale consomme plus que d'habitude. Branchez le téléphone pour les longs trajets."),
            ("Le téléphone ne chauffe-t-il pas sur le tableau de bord ?", "En plein soleil d'été, un téléphone peut surchauffer et baisser sa luminosité. Utilisez alors un support classique et l'affichage normal."),
            ("Peut-on l'utiliser à moto ?", "Non, l'inversion n'a de sens que derrière un pare-brise. En mode moto, l'option est masquée."),
        ],
    ),
    "es": dict(
        slug="app-hud-parabrisas",
        title="App HUD para el parabrisas: tu velocidad en el cristal | Drivr",
        desc="Convierte tu iPhone en un head-up display. Drivr refleja tu velocidad para que se vea en el parabrisas. Cómo configurarlo, cuándo funciona mejor y cuánto cuesta (nada).",
        h1="Un head-up display con tu iPhone",
        lead="Deja el móvil plano bajo el parabrisas y Drivr invierte la pantalla, para que tu velocidad aparezca bien orientada en el cristal delante de ti. El modo HUD es gratis.",
        sections=[
            ("Cómo configurarlo", ul("Activa Ajustes, Pantalla, Modo HUD.",
                                     "Deja el móvil plano sobre el salpicadero, cerca del parabrisas, con la parte superior hacia ti.",
                                     "Sube el brillo al máximo. Una alfombrilla antideslizante mantiene el móvil en su sitio.",
                                     "Ajusta el asiento para que las cifras queden justo debajo de tu línea de visión.")),
            ("Cuándo funciona mejor", P("Al anochecer y de noche el reflejo es nítido y tranquilo. Con luz de día intensa se desvanece, como en cualquier HUD de móvil. En modo HUD, Drivr quita la cuadrícula y el brillo de fondo y muestra solo cifras limpias sobre negro, porque todo lo demás se reflejaría como un velo gris.")
             + P("Los parabrisas con lámina HUD en cuña o muy inclinados pueden mostrar una ligera imagen doble. Mover el móvil un poco hacia delante o hacia atrás suele solucionarlo.")),
            ("Qué ves", P("Tu velocidad en grandes cifras de segmentos, en el color que elijas. Con Drivr Pro también aparece el límite, y las cifras se vuelven naranjas si lo superas. Azul hielo, blanco y gris son gratis; Pro añade todos los demás colores y acabados.")),
        ],
        faq=[
            ("¿El modo HUD es gratis?", "Sí. La imagen invertida para el parabrisas está incluida en la app gratuita."),
            ("¿Gasta mucha batería?", "El brillo máximo consume más de lo normal. En trayectos largos, conecta el móvil al cargador."),
            ("¿No se calienta el móvil en el salpicadero?", "Con sol directo en verano un móvil puede sobrecalentarse y bajar el brillo. En ese caso, usa un soporte normal y la vista habitual."),
            ("¿Sirve en moto?", "No, la imagen invertida solo tiene sentido detrás de un parabrisas. En el modo moto la opción está oculta."),
        ],
    ),
    "it": dict(
        slug="app-hud-parabrezza",
        title="App HUD per il parabrezza: la velocità sul vetro | Drivr",
        desc="Trasforma il tuo iPhone in un head-up display. Drivr specchia la velocità perché si rifletta sul parabrezza. Come impostarlo, quando rende meglio e quanto costa (niente).",
        h1="Un head-up display con il tuo iPhone",
        lead="Appoggia il telefono in piano sotto il parabrezza e Drivr specchia lo schermo, così la velocità appare nel verso giusto sul vetro davanti a te. La modalità HUD è gratuita.",
        sections=[
            ("Come impostarlo", ul("Attiva Impostazioni, Schermo, Modalità HUD.",
                                   "Appoggia il telefono in piano sul cruscotto, vicino al parabrezza, con la parte superiore verso di te.",
                                   "Porta la luminosità al massimo. Un tappetino antiscivolo tiene fermo il telefono.",
                                   "Regola il sedile in modo che le cifre stiano appena sotto la tua linea di vista.")),
            ("Quando rende meglio", P("Al tramonto e di notte il riflesso è nitido e tranquillo. Con luce diurna forte svanisce, come con ogni HUD da telefono. In modalità HUD Drivr toglie la griglia e il bagliore di sfondo e mostra solo cifre pulite sul nero, perché tutto il resto si rifletterebbe come un velo grigio.")
             + P("I parabrezza con pellicola HUD a cuneo o molto inclinati possono dare una leggera immagine doppia. Spostare il telefono un po' avanti o indietro di solito risolve.")),
            ("Cosa vedi", P("La velocità in grandi cifre a segmenti, nel colore che scegli. Con Drivr Pro compare anche il limite, e le cifre diventano arancioni se lo superi. Azzurro ghiaccio, bianco e grigio sono gratuiti; Pro aggiunge tutti gli altri colori e finiture.")),
        ],
        faq=[
            ("La modalità HUD è gratuita?", "Sì. Lo schermo specchiato per il parabrezza fa parte dell'app gratuita."),
            ("Consuma molta batteria?", "La luminosità massima consuma più del solito. Nei viaggi lunghi tieni il telefono in carica."),
            ("Il telefono non si scalda sul cruscotto?", "Sotto il sole estivo diretto un telefono può surriscaldarsi e abbassare la luminosità. In quel caso usa un supporto normale e la vista standard."),
            ("Si può usare in moto?", "No, lo schermo specchiato ha senso solo dietro un parabrezza. In modalità moto l'opzione è nascosta."),
        ],
    ),
}

# ---------------------------------------------------------------- 0-100 timer
_SAFE = {
    "en": "Measure only where it is safe and allowed, such as a track day or a closed road. On public roads the speed limit applies, also to timing runs.",
    "nl": "Meet alleen waar het veilig en toegestaan is, zoals op een circuitdag of een afgesloten terrein. Op de openbare weg geldt gewoon de limiet, ook voor een meting.",
    "de": "Miss nur dort, wo es sicher und erlaubt ist, etwa bei einem Trackday oder auf abgesperrtem Gelände. Auf öffentlichen Straßen gilt das Tempolimit, auch für Messfahrten.",
    "fr": "Ne mesurez que là où c'est sûr et autorisé, comme lors d'une journée sur circuit ou sur un terrain fermé. Sur la voie publique, la limitation s'applique, même pour une mesure.",
    "es": "Mide solo donde sea seguro y esté permitido, como en una tanda en circuito o en un recinto cerrado. En la vía pública rige el límite, también para medir.",
    "it": "Misura solo dove è sicuro e consentito, come in pista o su un'area chiusa. Sulle strade pubbliche vale il limite, anche per una misurazione.",
}
FEATURES["sprint"] = {
    "en": dict(
        slug="0-60-timer-app",
        title="0-60 mph and 0-100 km/h timer app for iPhone | Drivr",
        desc="Time your car's 0-60 mph or 0-100 km/h from a standstill with GPS, no extra hardware. How the timer starts, how accurate it is, and where you may use it.",
        h1="0-60 and 0-100 timer",
        lead="Turn on the timer and Drivr times your acceleration from a standstill: 0-60 mph if you drive in mph, 0-100 km/h in km/h. The best time is kept as a record. The timer is free.",
        sections=[
            ("How it works", P("The clock starts the moment the car moves off from a standstill and stops when you reach 60 mph or 100 km/h. While it runs, the time counts under your speed; afterwards it stays on screen for a moment. You do not have to press anything, so your hands stay on the wheel.")
             + P("GPS measures speed once per second. Between those fixes Drivr follows your acceleration with the motion sensor, so the finish is not rounded to whole seconds. The phone needs a clear view of the sky: under trees or in a car park the result is less precise.")),
            ("Get a clean time", ul("Wait a few seconds at a standstill so GPS can settle.",
                                    "Mount the phone firmly; a phone sliding on the seat disturbs the motion sensor.",
                                    "Compare runs on the same stretch in both directions to cancel out slope and wind.")),
            ("Safety first", P(_SAFE["en"])),
        ],
        faq=[
            ("Is the timer free?", "Yes. The timer and your best time are in the free app. Turn it on under Settings, Driving."),
            ("How accurate is a phone timer?", "Close to a dedicated GPS meter on a straight, open road, usually within a few tenths. Standing starts on a slope or a poor GPS signal make it less precise."),
            ("Does it work on a motorbike?", "Yes, the timer works the same on a motorbike."),
            ("Can I see older runs?", "Your best time is kept as a record. With Drivr Pro your records stay available since you installed the app."),
        ],
    ),
    "nl": dict(
        slug="0-100-meting-app",
        title="0-100-meting app voor iPhone: optrektijd meten met GPS | Drivr",
        desc="Meet de 0-100 km/u van je auto vanuit stilstand met GPS, zonder extra hardware. Zo start de timer, zo nauwkeurig is hij, en hier mag je hem gebruiken.",
        h1="0-100 km/u meten",
        lead="Zet de timer aan en Drivr meet je optrektijd vanuit stilstand: 0-100 km/u, of 0-60 mph als je in mph rijdt. Je beste tijd blijft bewaard als record. De timer is gratis.",
        sections=[
            ("Zo werkt het", P("De klok start zodra de auto wegrijdt uit stilstand en stopt bij 100 km/u. Terwijl hij loopt, telt de tijd mee onder je snelheid; daarna blijft hij even in beeld. Je hoeft niks in te drukken, dus je handen blijven aan het stuur.")
             + P("De GPS meet de snelheid één keer per seconde. Daartussen volgt Drivr je optrekken met de bewegingssensor, zodat de eindtijd niet op hele seconden wordt afgerond. De telefoon moet vrij zicht op de lucht hebben: onder bomen of in een parkeergarage is de uitkomst minder precies.")),
            ("Zo krijg je een zuivere tijd", ul("Wacht een paar seconden stil, zodat de GPS tot rust komt.",
                                                "Zet de telefoon stevig vast; een telefoon die over de stoel schuift, verstoort de bewegingssensor.",
                                                "Vergelijk metingen op hetzelfde stuk in beide richtingen, dan vallen helling en wind weg.")),
            ("Veiligheid eerst", P(_SAFE["nl"])),
        ],
        faq=[
            ("Is de timer gratis?", "Ja. De timer en je beste tijd zitten in de gratis app. Zet hem aan onder Instellingen, Rijden."),
            ("Hoe nauwkeurig is een telefoon?", "Op een recht, open stuk weg zit hij dicht bij een losse GPS-meter, meestal binnen een paar tienden. Een start op een helling of slecht GPS-bereik maakt het minder precies."),
            ("Werkt het op de motor?", "Ja, de timer werkt op de motor precies hetzelfde."),
            ("Kan ik oudere metingen terugzien?", "Je beste tijd blijft bewaard als record. Met Drivr Pro blijven je records bewaard sinds je de app hebt."),
        ],
    ),
    "de": dict(
        slug="0-100-messung-app",
        title="0-100-Messung per App auf dem iPhone: Beschleunigung mit GPS | Drivr",
        desc="Miss die 0-100 km/h deines Autos aus dem Stand per GPS, ohne Zusatzgerät. So startet der Timer, so genau ist er, und hier darfst du ihn nutzen.",
        h1="0-100 km/h messen",
        lead="Schalte den Timer ein, und Drivr misst deine Beschleunigung aus dem Stand: 0-100 km/h, oder 0-60 mph, wenn du in mph fährst. Die beste Zeit bleibt als Rekord gespeichert. Der Timer ist kostenlos.",
        sections=[
            ("So funktioniert es", P("Die Uhr startet, sobald das Auto aus dem Stand losfährt, und stoppt bei 100 km/h. Während sie läuft, zählt die Zeit unter deinem Tempo mit; danach bleibt sie kurz stehen. Du musst nichts drücken, die Hände bleiben am Lenkrad.")
             + P("Das GPS misst das Tempo einmal pro Sekunde. Dazwischen verfolgt Drivr die Beschleunigung mit dem Bewegungssensor, damit die Endzeit nicht auf ganze Sekunden gerundet wird. Das Handy braucht freie Sicht zum Himmel: Unter Bäumen oder im Parkhaus ist das Ergebnis ungenauer.")),
            ("So wird die Zeit sauber", ul("Warte ein paar Sekunden im Stand, damit sich das GPS beruhigt.",
                                           "Befestige das Handy fest; ein Handy, das über den Sitz rutscht, stört den Bewegungssensor.",
                                           "Vergleiche Messungen auf derselben Strecke in beide Richtungen, dann heben sich Steigung und Wind auf.")),
            ("Sicherheit zuerst", P(_SAFE["de"])),
        ],
        faq=[
            ("Ist der Timer kostenlos?", "Ja. Timer und Bestzeit gehören zur kostenlosen App. Du schaltest ihn unter Einstellungen, Fahren ein."),
            ("Wie genau misst ein Handy?", "Auf einer geraden, offenen Straße nah an einem separaten GPS-Messgerät, meist innerhalb weniger Zehntel. Ein Start am Hang oder schlechter GPS-Empfang machen es ungenauer."),
            ("Funktioniert es auf dem Motorrad?", "Ja, der Timer funktioniert auf dem Motorrad genauso."),
            ("Kann ich ältere Messungen sehen?", "Deine Bestzeit bleibt als Rekord gespeichert. Mit Drivr Pro bleiben deine Rekorde seit der Installation erhalten."),
        ],
    ),
    "fr": dict(
        slug="appli-chrono-0-100",
        title="Appli chrono 0 à 100 km/h pour iPhone : mesurer l'accélération | Drivr",
        desc="Chronométrez le 0 à 100 km/h de votre voiture départ arrêté avec le GPS, sans boîtier. Démarrage du chrono, précision et où l'utiliser.",
        h1="Chrono 0 à 100 km/h",
        lead="Activez le chrono et Drivr mesure votre accélération départ arrêté : 0 à 100 km/h, ou 0 à 60 mph si vous roulez en mph. Le meilleur temps est gardé comme record. Le chrono est gratuit.",
        sections=[
            ("Comment ça marche", P("Le chrono démarre dès que la voiture quitte l'arrêt et s'arrête à 100 km/h. Pendant la mesure, le temps défile sous votre vitesse, puis reste affiché un instant. Rien à appuyer : les mains restent sur le volant.")
             + P("Le GPS mesure la vitesse une fois par seconde. Entre deux mesures, Drivr suit l'accélération avec le capteur de mouvement, pour que le temps final ne soit pas arrondi à la seconde. Le téléphone doit voir le ciel : sous les arbres ou dans un parking, le résultat est moins précis.")),
            ("Pour un temps propre", ul("Attendez quelques secondes à l'arrêt pour que le GPS se stabilise.",
                                        "Fixez bien le téléphone ; un téléphone qui glisse sur le siège perturbe le capteur.",
                                        "Comparez des mesures sur le même tronçon dans les deux sens pour annuler pente et vent.")),
            ("La sécurité d'abord", P(_SAFE["fr"])),
        ],
        faq=[
            ("Le chrono est-il gratuit ?", "Oui. Le chrono et votre meilleur temps font partie de l'appli gratuite. Activez-le dans Réglages, Conduite."),
            ("Quelle précision pour un téléphone ?", "Sur une route droite et dégagée, proche d'un boîtier GPS dédié, en général à quelques dixièmes près. Un départ en pente ou un mauvais signal GPS réduisent la précision."),
            ("Ça marche à moto ?", "Oui, le chrono fonctionne de la même façon à moto."),
            ("Puis-je revoir mes anciennes mesures ?", "Votre meilleur temps est gardé comme record. Avec Drivr Pro, vos records sont conservés depuis l'installation."),
        ],
    ),
    "es": dict(
        slug="app-cronometro-0-100",
        title="App cronómetro 0-100 km/h para iPhone: mide la aceleración | Drivr",
        desc="Cronometra el 0-100 km/h de tu coche desde parado con GPS, sin aparatos extra. Cómo arranca el cronómetro, qué precisión tiene y dónde puedes usarlo.",
        h1="Cronómetro 0-100 km/h",
        lead="Activa el cronómetro y Drivr mide tu aceleración desde parado: 0-100 km/h, o 0-60 mph si conduces en mph. El mejor tiempo se guarda como récord. El cronómetro es gratis.",
        sections=[
            ("Cómo funciona", P("El reloj arranca en cuanto el coche sale desde parado y se detiene al llegar a 100 km/h. Mientras corre, el tiempo avanza bajo tu velocidad y después se queda un momento en pantalla. No tienes que pulsar nada: las manos siguen en el volante.")
             + P("El GPS mide la velocidad una vez por segundo. Entre medidas, Drivr sigue la aceleración con el sensor de movimiento, para que el tiempo final no se redondee a segundos enteros. El móvil necesita ver el cielo: bajo árboles o en un aparcamiento el resultado es menos preciso.")),
            ("Para un tiempo limpio", ul("Espera unos segundos parado para que el GPS se estabilice.",
                                         "Sujeta bien el móvil; si se desliza por el asiento, altera el sensor de movimiento.",
                                         "Compara mediciones en el mismo tramo en ambos sentidos para anular la pendiente y el viento.")),
            ("La seguridad primero", P(_SAFE["es"])),
        ],
        faq=[
            ("¿El cronómetro es gratis?", "Sí. El cronómetro y tu mejor tiempo están en la app gratuita. Actívalo en Ajustes, Conducción."),
            ("¿Qué precisión tiene un móvil?", "En una recta despejada se acerca a un medidor GPS dedicado, normalmente a pocas décimas. Salir en pendiente o con mala señal GPS lo hace menos preciso."),
            ("¿Funciona en moto?", "Sí, el cronómetro funciona igual en moto."),
            ("¿Puedo ver mediciones anteriores?", "Tu mejor tiempo se guarda como récord. Con Drivr Pro tus récords se conservan desde que instalaste la app."),
        ],
    ),
    "it": dict(
        slug="app-cronometro-0-100",
        title="App cronometro 0-100 km/h per iPhone: misura l'accelerazione | Drivr",
        desc="Cronometra lo 0-100 km/h della tua auto da fermo con il GPS, senza dispositivi extra. Come parte il cronometro, quanto è preciso e dove puoi usarlo.",
        h1="Cronometro 0-100 km/h",
        lead="Attiva il cronometro e Drivr misura l'accelerazione da fermo: 0-100 km/h, oppure 0-60 mph se guidi in mph. Il tempo migliore resta salvato come record. Il cronometro è gratuito.",
        sections=[
            ("Come funziona", P("Il cronometro parte appena l'auto si muove da ferma e si ferma a 100 km/h. Mentre corre, il tempo scorre sotto la velocità e poi resta sullo schermo per un momento. Non devi premere nulla: le mani restano sul volante.")
             + P("Il GPS misura la velocità una volta al secondo. Tra una misura e l'altra Drivr segue l'accelerazione con il sensore di movimento, così il tempo finale non viene arrotondato al secondo. Il telefono deve vedere il cielo: sotto gli alberi o in un parcheggio il risultato è meno preciso.")),
            ("Per un tempo pulito", ul("Aspetta qualche secondo da fermo perché il GPS si stabilizzi.",
                                       "Fissa bene il telefono; se scivola sul sedile disturba il sensore di movimento.",
                                       "Confronta misure sullo stesso tratto nei due sensi per annullare pendenza e vento.")),
            ("Prima la sicurezza", P(_SAFE["it"])),
        ],
        faq=[
            ("Il cronometro è gratuito?", "Sì. Il cronometro e il tempo migliore sono nell'app gratuita. Attivalo in Impostazioni, Guida."),
            ("Quanto è preciso un telefono?", "Su un rettilineo libero si avvicina a un misuratore GPS dedicato, di solito entro pochi decimi. Una partenza in salita o un segnale GPS debole lo rendono meno preciso."),
            ("Funziona in moto?", "Sì, il cronometro funziona allo stesso modo in moto."),
            ("Posso rivedere le misure precedenti?", "Il tempo migliore resta salvato come record. Con Drivr Pro i record restano disponibili da quando hai l'app."),
        ],
    ),
}
