"""Speed camera and average speed check pages. Only for countries where such warnings are legal.

Never added: Germany, Switzerland, Austria (banned or unclear). Italy is left out because article 45
of the Codice della Strada is read strictly by some courts. France gets danger zone wording only.
Every page is written by hand per country and language.
"""

P = "<p>{}</p>".format


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


# Shared paragraph on how the warning looks in Drivr, per language.
HOW = {
    "en": "Before a camera or the start of a section, Drivr shows a calm warning next to your speed. With the speed limit on screen you see straight away whether you need to slow down: above the limit the digits turn orange. No pop-ups to tap away, so you never need to touch the phone.",
    "nl": "Voor een flitser of het begin van een traject toont Drivr een rustige waarschuwing naast je snelheid. Met de limiet in beeld zie je meteen of je moet afremmen: boven de limiet worden de cijfers oranje. Geen meldingen om weg te tikken, dus je hoeft de telefoon nooit aan te raken.",
    "fr": "Avant un radar ou le début d'un tronçon, Drivr affiche un avertissement discret à côté de votre vitesse. Avec la limitation à l'écran, vous voyez tout de suite s'il faut ralentir : au-dessus de la limite, les chiffres passent à l'orange. Aucune fenêtre à fermer, vous n'avez jamais à toucher le téléphone.",
    "es": "Antes de un radar o del inicio de un tramo, Drivr muestra un aviso discreto junto a tu velocidad. Con el límite en pantalla ves enseguida si tienes que frenar: por encima del límite las cifras se vuelven naranjas. Sin ventanas que cerrar, así que nunca tienes que tocar el móvil.",
}

CAMERA = {}
AVERAGE = {}

CAMERA["nl"] = {
    "nl": dict(
        slug="flitser-app-nederland",
        title="Flitser-app voor Nederland: flitspalen en trajectcontroles | Drivr",
        desc="Waarschuwingen voor vaste flitspalen en trajectcontroles in Nederland, rustig in je HUD. Wat is toegestaan, wat niet, en hoe Drivr waarschuwt.",
        h1="Flitsers in Nederland",
        lead="Drivr waarschuwt voor vaste flitspalen en trajectcontroles, naast je snelheid en de limiet. In Nederland is dat gewoon toegestaan.",
        sections=[
            ("Wat mag in Nederland", P("Apps die waarschuwen voor flitsers en trajectcontroles zijn in Nederland legaal. Verboden zijn radardetectoren en stoorzenders: apparaten die zelf radar- of lasersignalen opvangen of verstoren. Drivr doet dat niet, het gebruikt alleen bekende locaties.")
             + P("Let wel op de telefoonregel: een telefoon vasthouden tijdens het rijden is verboden, ook in een houder als je hem omklemt. Drivr werkt zonder aanraken.")),
            ("Hoe Drivr waarschuwt", P(HOW["nl"])),
            ("Waar je op let", ul("Vaste flitspalen staan langs snelwegen, provinciale wegen en bij kruispunten, vaak gecombineerd met roodlicht.",
                                  "Trajectcontroles meten je gemiddelde snelheid over enkele kilometers. Zie de <a href=\"{avg}\">uitleg over trajectcontroles</a>.",
                                  "Mobiele controles en lasercontroles staan niet in Drivr. De limiet in beeld helpt daar meer dan een waarschuwing.")),
        ],
        faq=[
            ("Is een flitser-app legaal in Nederland?", "Ja. Waarschuwen voor flitsers met een app is toegestaan. Alleen radardetectoren en stoorzenders zijn verboden."),
            ("Waarschuwt Drivr ook voor mobiele flitsers?", "Nee. Drivr waarschuwt voor vaste flitspalen en trajectcontroles. Mobiele controles wisselen te vaak van plek."),
            ("Kost het extra?", "Nee, de waarschuwingen horen bij dezelfde app. Snelheidslimieten zijn onderdeel van Drivr Pro."),
        ],
    ),
    "en": dict(
        slug="speed-camera-app-netherlands",
        title="Speed camera app for the Netherlands: fixed and average speed cameras | Drivr",
        desc="Warnings for fixed speed cameras and average speed checks in the Netherlands, calm in your HUD. What is allowed, what is not, and how Drivr warns you.",
        h1="Speed cameras in the Netherlands",
        lead="Drivr warns you about fixed speed cameras and average speed checks (trajectcontroles), right next to your speed and the limit. In the Netherlands that is perfectly legal.",
        sections=[
            ("What is allowed", P("Apps that warn about speed cameras and average speed checks are legal in the Netherlands. Radar detectors and jammers, devices that pick up or disturb radar and laser signals themselves, are banned. Drivr only uses known locations.")
             + P("Mind the phone rule: holding a phone while driving is banned, even in a mount if you grip it. Drivr needs no touching at all.")),
            ("How Drivr warns you", P(HOW["en"])),
            ("Worth knowing", ul("Fixed cameras stand along motorways, provincial roads and at junctions, often combined with red light cameras.",
                                 "Average speed checks measure your average over several kilometres. See the <a href=\"{avg}\">average speed check guide</a>.",
                                 "Mobile and laser checks are not in Drivr. The limit on screen helps more there than any warning.")),
        ],
        faq=[
            ("Is a speed camera app legal in the Netherlands?", "Yes. Warnings from an app are allowed. Only radar detectors and jammers are banned."),
            ("Does Drivr warn about mobile cameras?", "No. Drivr warns about fixed cameras and average speed checks. Mobile checks move too often."),
            ("Does it cost extra?", "No, the warnings are part of the same app. Speed limits are part of Drivr Pro."),
        ],
    ),
}

CAMERA["be"] = {
    "nl": dict(
        slug="flitser-app-belgie",
        title="Flitser-app voor België: flitspalen en trajectcontroles | Drivr",
        desc="Waarschuwingen voor vaste flitspalen en trajectcontroles in Vlaanderen, Brussel en Wallonië. Wat is toegestaan en hoe Drivr waarschuwt.",
        h1="Flitsers in België",
        lead="Drivr waarschuwt voor vaste flitspalen en trajectcontroles in heel België, naast je snelheid en de limiet.",
        sections=[
            ("Wat mag in België", P("Een app die waarschuwt voor vaste flitspalen en trajectcontroles is in België toegestaan. Verboden zijn toestellen die controles opsporen of verstoren, zoals radardetectoren en stoorzenders. Er is politiek wel discussie over het melden van mobiele politiecontroles, maar daar waarschuwt Drivr niet voor.")),
            ("Hoe Drivr waarschuwt", P(HOW["nl"])),
            ("Waar je op let", ul("Vlaanderen heeft veel trajectcontroles, ook op gewestwegen en in de bebouwde kom. Zie de <a href=\"{avg}\">uitleg over trajectcontroles</a>.",
                                  "In Brussel geldt bijna overal 30 km/u, en daar staan ook flitspalen op afgesteld.",
                                  "Buiten de bebouwde kom is de limiet 70 in Vlaanderen en 90 in Wallonië. Een flitspaal over de gewestgrens kan dus op een andere snelheid staan.")),
        ],
        faq=[
            ("Is een flitser-app legaal in België?", "Ja, voor vaste flitspalen en trajectcontroles. Radardetectoren en stoorzenders zijn wel verboden."),
            ("Waarschuwt Drivr voor politiecontroles?", "Nee. Drivr waarschuwt alleen voor vaste flitspalen en trajectcontroles."),
            ("Werkt het ook in Wallonië en Brussel?", "Ja, in heel België."),
        ],
    ),
    "fr": dict(
        slug="appli-radars-belgique",
        title="Appli radars pour la Belgique : radars fixes et contrôles-trajets | Drivr",
        desc="Avertissements pour les radars fixes et les contrôles-trajets en Wallonie, à Bruxelles et en Flandre. Ce qui est autorisé et comment Drivr vous prévient.",
        h1="Les radars en Belgique",
        lead="Drivr vous avertit des radars fixes et des contrôles-trajets dans toute la Belgique, à côté de votre vitesse et de la limite.",
        sections=[
            ("Ce qui est autorisé", P("Une appli qui signale les radars fixes et les contrôles-trajets est autorisée en Belgique. Les appareils qui détectent ou perturbent les contrôles, comme les détecteurs de radar et les brouilleurs, sont interdits. Le signalement des contrôles de police mobiles fait débat, mais Drivr ne les signale pas.")),
            ("Comment Drivr prévient", P(HOW["fr"])),
            ("À savoir", ul("La Flandre compte beaucoup de contrôles-trajets, aussi sur les routes régionales et en agglomération. Voir le <a href=\"{avg}\">guide des contrôles-trajets</a>.",
                            "À Bruxelles, 30 km/h s'applique presque partout, et les radars sont réglés en conséquence.",
                            "Hors agglomération, la limite est de 90 en Wallonie et de 70 en Flandre. Un radar de l'autre côté de la frontière régionale peut donc flasher à une autre vitesse.")),
        ],
        faq=[
            ("Une appli radars est-elle légale en Belgique ?", "Oui, pour les radars fixes et les contrôles-trajets. Les détecteurs et brouilleurs sont interdits."),
            ("Drivr signale-t-il les contrôles de police ?", "Non. Drivr signale uniquement les radars fixes et les contrôles-trajets."),
            ("Ça marche aussi en Flandre ?", "Oui, dans toute la Belgique."),
        ],
    ),
    "en": dict(
        slug="speed-camera-app-belgium",
        title="Speed camera app for Belgium: fixed and average speed cameras | Drivr",
        desc="Warnings for fixed speed cameras and average speed checks in Flanders, Brussels and Wallonia. What is allowed and how Drivr warns you.",
        h1="Speed cameras in Belgium",
        lead="Drivr warns you about fixed speed cameras and average speed checks across Belgium, next to your speed and the limit.",
        sections=[
            ("What is allowed", P("An app that warns about fixed speed cameras and average speed checks is allowed in Belgium. Devices that detect or disturb checks, such as radar detectors and jammers, are banned. Reporting mobile police checks is under political debate, but Drivr does not warn about those.")),
            ("How Drivr warns you", P(HOW["en"])),
            ("Worth knowing", ul("Flanders has many average speed checks, also on regional roads and in towns. See the <a href=\"{avg}\">average speed check guide</a>.",
                                 "Brussels has 30 km/h almost everywhere, and cameras are set accordingly.",
                                 "Outside built-up areas the limit is 70 in Flanders and 90 in Wallonia, so a camera across the regional border may be set to a different speed.")),
        ],
        faq=[
            ("Is a speed camera app legal in Belgium?", "Yes, for fixed cameras and average speed checks. Radar detectors and jammers are banned."),
            ("Does Drivr warn about police checks?", "No. Drivr only warns about fixed cameras and average speed checks."),
            ("Does it work in all three regions?", "Yes, in all of Belgium."),
        ],
    ),
}

CAMERA["es"] = {
    "es": dict(
        slug="avisador-radares-app-espana",
        title="Avisador de radares para España: radares fijos y tramos | Drivr",
        desc="Avisos de radares fijos y tramos de velocidad media en España, tranquilos en tu HUD. Qué es legal según la DGT y cómo avisa Drivr.",
        h1="Radares en España",
        lead="Drivr avisa de los radares fijos y los tramos de velocidad media, junto a tu velocidad y el límite. En España un avisador es legal.",
        sections=[
            ("Qué es legal", P("Los avisadores de radares son legales en España: la DGT publica la ubicación de los radares fijos. Lo que está prohibido son los detectores, que captan la señal del radar, y los inhibidores, que la bloquean. Drivr no capta ninguna señal, solo usa ubicaciones conocidas.")),
            ("Cómo avisa Drivr", P(HOW["es"])),
            ("Conviene saber", ul("Los tramos de velocidad media calculan tu media entre dos puntos. Más en la <a href=\"{avg}\">guía de tramos</a>.",
                                  "Los radares móviles y los de los helicópteros Pegasus no están en Drivr. El límite en pantalla te ayuda más ahí.",
                                  "En ciudad, muchas calles están a 30 km/h desde 2021 y algunos radares urbanos ya están ajustados a ese límite.")),
        ],
        faq=[
            ("¿Es legal un avisador de radares en España?", "Sí. Avisar de radares fijos es legal. Los detectores y los inhibidores están prohibidos."),
            ("¿Avisa Drivr de radares móviles?", "No. Drivr avisa de radares fijos y tramos de velocidad media."),
            ("¿Cuesta algo más?", "No, los avisos forman parte de la misma app. Los límites de velocidad son parte de Drivr Pro."),
        ],
    ),
    "en": dict(
        slug="speed-camera-app-spain",
        title="Speed camera app for Spain: fixed and average speed cameras | Drivr",
        desc="Warnings for fixed speed cameras and average speed sections in Spain, calm in your HUD. What the DGT allows and how Drivr warns you.",
        h1="Speed cameras in Spain",
        lead="Drivr warns you about fixed speed cameras and average speed sections (tramos), next to your speed and the limit. In Spain a warning app is legal.",
        sections=[
            ("What is allowed", P("Speed camera warning apps (avisadores) are legal in Spain: the traffic authority DGT publishes the locations of fixed cameras itself. Detectors, which pick up the radar signal, and jammers, which block it, are banned. Drivr picks up no signal and only uses known locations.")),
            ("How Drivr warns you", P(HOW["en"])),
            ("Worth knowing", ul("Average speed sections calculate your average between two points. See the <a href=\"{avg}\">average speed guide</a>.",
                                 "Mobile cameras and those on the Pegasus helicopters are not in Drivr. The limit on screen helps more there.",
                                 "In towns many streets have been 30 km/h since 2021, and some urban cameras are set to that limit.")),
        ],
        faq=[
            ("Is a speed camera app legal in Spain?", "Yes. Warnings for fixed cameras are legal. Detectors and jammers are banned."),
            ("Does Drivr warn about mobile cameras?", "No. Drivr warns about fixed cameras and average speed sections."),
            ("Does it cost extra?", "No, the warnings are part of the same app. Speed limits are part of Drivr Pro."),
        ],
    ),
}

CAMERA["uk"] = {
    "en": dict(
        slug="speed-camera-app-uk",
        title="Speed camera app for the UK: fixed and average speed cameras | Drivr",
        desc="Warnings for fixed speed cameras and average speed cameras in the UK and Northern Ireland, calm in your HUD, in mph. What is legal and how Drivr warns you.",
        h1="Speed cameras in the UK",
        lead="Drivr warns you about fixed speed cameras and average speed cameras, next to your speed and the limit in mph. Camera warnings are legal throughout the UK.",
        sections=[
            ("What is legal", P("Speed camera warning apps and sat nav camera alerts are legal in England, Wales, Scotland and Northern Ireland. Laser jammers are illegal, and using one can be treated as perverting the course of justice. Drivr only uses known camera locations and sends no signal.")),
            ("How Drivr warns you", P(HOW["en"])),
            ("Worth knowing", ul("Average speed cameras are common on motorways, at roadworks and on rural A roads. See the <a href=\"{avg}\">average speed camera guide</a>.",
                                 "Many fixed cameras are painted yellow and signed in advance, but not all of them.",
                                 "Mobile vans and handheld checks are not in Drivr. The limit on screen helps more there.")),
        ],
        faq=[
            ("Are speed camera apps legal in the UK?", "Yes. Camera warnings from apps and sat navs are legal. Jammers are not."),
            ("Does Drivr use mph?", "Yes. Set mph in Settings and both your speed and the limits are shown in mph."),
            ("Does it warn about mobile vans?", "No. Drivr warns about fixed and average speed cameras."),
        ],
    ),
}

CAMERA["ie"] = {
    "en": dict(
        slug="speed-camera-app-ireland",
        title="Speed camera app for Ireland: safety cameras and average speed zones | Drivr",
        desc="Warnings for fixed safety cameras and average speed zones in Ireland, calm in your HUD. What is legal and how Drivr warns you.",
        h1="Speed cameras in Ireland",
        lead="Drivr warns you about fixed safety cameras and average speed zones in Ireland, next to your speed and the limit.",
        sections=[
            ("What is legal", P("Apps that warn about speed cameras are legal in Ireland. Radar detectors and jammers are banned. Drivr only uses known locations.")),
            ("How Drivr warns you", P(HOW["en"])),
            ("Worth knowing", ul("Much of the enforcement in Ireland comes from mobile safety camera vans, which move around and are not in Drivr. Their published zones change often.",
                                 "Average speed cameras run in a few places, such as the Dublin Port Tunnel and stretches of motorway.",
                                 "Since February 2025 many rural local roads are 60 km/h. A camera zone you knew at 80 may now catch you at 61.")),
        ],
        faq=[
            ("Are speed camera apps legal in Ireland?", "Yes. Detectors and jammers are not."),
            ("Does Drivr warn about safety camera vans?", "No. Drivr warns about fixed cameras and average speed zones."),
            ("Does it also cover Northern Ireland?", "Yes. The download for Ireland and Great Britain is the same, and Drivr shows limits in the unit you choose."),
        ],
    ),
}

CAMERA["us"] = {
    "en": dict(
        slug="speed-camera-app-usa",
        title="Speed camera app for the USA: speed and red light cameras | Drivr",
        desc="Warnings for fixed speed cameras in US states and cities that use them, calm in your HUD and in mph. Where cameras are used and what is legal.",
        h1="Speed cameras in the United States",
        lead="Drivr warns you about fixed speed cameras, next to your speed and the limit in mph. Camera warning apps are legal in every state.",
        sections=[
            ("What is legal", P("Apps that warn about cameras are legal across the US. Radar detectors are legal in most states for private cars, but not in Virginia and Washington, D.C., and not in commercial trucks. Laser jammers are banned in several states. Drivr only uses known camera locations and detects nothing.")),
            ("How Drivr warns you", P(HOW["en"])),
            ("Where cameras are", ul("Several states ban automated speed cameras altogether, while others allow them in cities, school zones or work zones. Maryland, New York City, Chicago and Washington, D.C. are well-known examples.",
                                     "School zone cameras are often active only during school hours.",
                                     "Police radar and aircraft patrols are not in Drivr. The limit on screen helps more there.")),
        ],
        faq=[
            ("Are speed camera apps legal in the US?", "Yes, in every state."),
            ("Why are there no cameras in my state?", "Some states do not allow automated speed cameras. Then there is nothing to warn about."),
            ("Does Drivr use mph?", "Yes, set mph in Settings."),
        ],
    ),
    "es": dict(
        slug="avisador-radares-app-estados-unidos",
        title="Avisador de radares para Estados Unidos: cámaras de velocidad | Drivr",
        desc="Avisos de cámaras de velocidad fijas en los estados y ciudades de Estados Unidos que las usan, en tu HUD y en mph. Dónde hay cámaras y qué es legal.",
        h1="Cámaras de velocidad en Estados Unidos",
        lead="Drivr avisa de las cámaras de velocidad fijas, junto a tu velocidad y el límite en mph. Las apps de aviso son legales en todos los estados.",
        sections=[
            ("Qué es legal", P("Las apps que avisan de cámaras son legales en todo Estados Unidos. Los detectores de radar son legales en la mayoría de los estados para coches particulares, pero no en Virginia ni en Washington, D.C., ni en camiones comerciales. Los inhibidores láser están prohibidos en varios estados. Drivr solo usa ubicaciones conocidas y no detecta nada.")),
            ("Cómo avisa Drivr", P(HOW["es"])),
            ("Dónde hay cámaras", ul("Varios estados prohíben las cámaras de velocidad automáticas, mientras que otros las permiten en ciudades, zonas escolares o zonas de obras. Maryland, Nueva York, Chicago y Washington, D.C. son ejemplos conocidos.",
                                     "Las cámaras de zonas escolares suelen funcionar solo en horario escolar.",
                                     "Los radares de la policía y las patrullas aéreas no están en Drivr. El límite en pantalla te ayuda más ahí.")),
        ],
        faq=[
            ("¿Son legales las apps de radares en Estados Unidos?", "Sí, en todos los estados."),
            ("¿Por qué no hay cámaras en mi estado?", "Algunos estados no permiten cámaras de velocidad automáticas. En ese caso no hay nada que avisar."),
            ("¿Drivr usa mph?", "Sí, elige mph en Ajustes."),
        ],
    ),
}

CAMERA["fr"] = {
    "fr": dict(
        slug="appli-zones-de-danger-france",
        title="Appli zones de danger pour la France : légal et sans radar précis | Drivr",
        desc="En France, signaler l'emplacement exact des radars est interdit. Drivr affiche uniquement des zones de danger, comme la loi l'exige. Explications.",
        h1="Zones de danger en France",
        lead="En France, une appli n'a pas le droit d'indiquer l'emplacement précis des radars. Drivr affiche donc des zones de danger, comme le prévoit la loi.",
        sections=[
            ("Ce que dit la loi", P("Depuis 2012, les avertisseurs de radars sont interdits. Les aides à la conduite peuvent seulement signaler des zones de danger : des portions de route de plusieurs kilomètres où se trouve un risque, sans dire s'il s'agit d'un radar ni où il est. Les détecteurs et brouilleurs de radar sont interdits, avec une forte amende, la perte de points et la confiscation de l'appareil.")
             + P("Depuis 2021, le préfet peut aussi interdire le signalement de certains contrôles de police, comme les contrôles d'alcoolémie. Drivr ne signale aucun contrôle de police.")),
            ("Comment Drivr le montre", P("À l'approche d'une zone de danger, Drivr affiche un avertissement discret à côté de votre vitesse. La limitation reste affichée en permanence, c'est elle qui compte. Vous n'avez jamais à toucher le téléphone.")),
            ("Bon à savoir", ul("Les zones font en général 2 km sur route et 4 km sur autoroute ; le radar peut se trouver n'importe où dans la zone, ou il peut ne pas y en avoir.",
                                "Les radars tronçons mesurent la vitesse moyenne sur plusieurs kilomètres. Ils sont eux aussi signalés comme des zones de danger.",
                                "En France, la limite baisse par temps de pluie. Drivr affiche la limite normale.")),
        ],
        faq=[
            ("Est-ce légal d'utiliser Drivr en France ?", "Oui. Drivr n'indique que des zones de danger, ce qui est autorisé."),
            ("Pourquoi je ne vois pas où est le radar ?", "La loi française interdit d'indiquer l'emplacement exact. La zone indique seulement qu'il faut être attentif."),
            ("Drivr signale-t-il les contrôles de police ?", "Non, jamais."),
        ],
    ),
    "en": dict(
        slug="danger-zone-app-france",
        title="Danger zone app for France: legal, without exact camera locations | Drivr",
        desc="In France, showing the exact location of speed cameras is banned. Drivr shows only danger zones, as the law requires. Here is how it works.",
        h1="Danger zones in France",
        lead="In France, an app may not show the exact location of speed cameras. Drivr therefore shows danger zones, as French law requires.",
        sections=[
            ("What the law says", P("Since 2012, speed camera warnings are banned in France. Driving aids may only show danger zones: stretches of road several kilometres long that contain a risk, without saying whether it is a camera or where it is. Radar detectors and jammers are banned, with a heavy fine, penalty points and confiscation.")
             + P("Since 2021, prefects can also ban reports of certain police checks, such as alcohol checks. Drivr never reports police checks.")),
            ("How Drivr shows it", P("As you approach a danger zone, Drivr shows a calm warning next to your speed. The speed limit stays on screen the whole time, and that is what matters. You never need to touch the phone.")),
            ("Worth knowing", ul("Zones are usually 2 km on ordinary roads and 4 km on motorways; the camera can be anywhere in the zone, or there may be none.",
                                 "Average speed sections (radars tronçons) measure your average over several kilometres. They are shown as danger zones too.",
                                 "In France the limit drops in the rain. Drivr shows the normal limit.")),
        ],
        faq=[
            ("Is it legal to use Drivr in France?", "Yes. Drivr only shows danger zones, which is allowed."),
            ("Why can I not see where the camera is?", "French law bans showing the exact location. The zone only tells you to pay attention."),
            ("Does Drivr report police checks?", "No, never."),
        ],
    ),
}

# ---------------------------------------------------------------- average speed checks
AVERAGE["nl"] = {
    "nl": dict(
        slug="trajectcontrole-app-nederland",
        title="Trajectcontrole-app voor Nederland: je gemiddelde in beeld | Drivr",
        desc="Zo werkt een trajectcontrole in Nederland, waar je op let en hoe Drivr je waarschuwt voor het begin van een traject.",
        h1="Trajectcontroles in Nederland",
        lead="Bij een trajectcontrole telt niet je snelheid op één punt, maar je gemiddelde over het hele traject. Drivr waarschuwt voor het begin, zodat je weet dat je de limiet het hele stuk moet aanhouden.",
        sections=[
            ("Zo werkt een trajectcontrole", P("Camera's aan het begin en het eind van het traject registreren je kenteken en de tijd. Uit de afstand en de tijd volgt je gemiddelde snelheid. Lag die boven de limiet, dan krijg je een boete, ook als je onderweg nooit langs een flitspaal kwam. Remmen vlak voor een camera helpt dus niet.")),
            ("Waar ze staan", P("Trajectcontroles staan op een aantal snelwegen en provinciale wegen, vaak op stukken met veel ongelukken of bij tunnels en bruggen. Een bord met de tekst trajectcontrole kondigt ze aan.")),
            ("Hoe Drivr helpt", P(HOW["nl"]) + P("Zet de limiet in beeld aan, dan zie je het hele traject of je eronder blijft.")),
        ],
        faq=[
            ("Is een app die waarschuwt voor trajectcontroles legaal?", "Ja, in Nederland is dat toegestaan."),
            ("Helpt het om onderweg even harder te rijden en daarna langzamer?", "Het gemiddelde telt, maar te hard rijden blijft te hard rijden. Houd gewoon de limiet aan."),
            ("Wat gebeurt er als de limiet op het traject verandert?", "Dan rekent het systeem met de limieten per deel. Drivr toont steeds de limiet van het stuk waar je bent."),
        ],
    ),
    "en": dict(
        slug="average-speed-check-app-netherlands",
        title="Average speed check app for the Netherlands (trajectcontrole) | Drivr",
        desc="How average speed checks (trajectcontroles) work in the Netherlands, what to watch for, and how Drivr warns you before a section starts.",
        h1="Average speed checks in the Netherlands",
        lead="On a trajectcontrole it is not your speed at one point that counts, but your average over the whole section. Drivr warns you before it starts, so you know to keep to the limit all the way.",
        sections=[
            ("How it works", P("Cameras at the start and end of the section record your number plate and the time. Distance and time give your average speed. If it was above the limit, you get a fine, even if you never passed a fixed camera. Braking just before a camera does not help.")),
            ("Where they are", P("Average speed checks run on several motorways and provincial roads, often on stretches with many crashes or near tunnels and bridges. A sign reading trajectcontrole announces them.")),
            ("How Drivr helps", P(HOW["en"]) + P("Keep the speed limit on screen and you can see along the whole section whether you are below it.")),
        ],
        faq=[
            ("Is an app that warns about average speed checks legal?", "Yes, in the Netherlands it is allowed."),
            ("What if the limit changes along the section?", "The system accounts for the limit on each part. Drivr always shows the limit of the stretch you are on."),
            ("Do I get one fine or several?", "One per section, based on your average speed."),
        ],
    ),
}

AVERAGE["be"] = {
    "nl": dict(
        slug="trajectcontrole-app-belgie",
        title="Trajectcontrole-app voor België: waarschuwing voor elk traject | Drivr",
        desc="Zo werken trajectcontroles in Vlaanderen, Brussel en Wallonië, en hoe Drivr je waarschuwt voor het begin van een traject.",
        h1="Trajectcontroles in België",
        lead="België, en vooral Vlaanderen, heeft veel trajectcontroles, ook buiten de snelweg. Drivr waarschuwt voor het begin van een traject.",
        sections=[
            ("Zo werkt een trajectcontrole", P("Camera's registreren je nummerplaat aan het begin en het eind van het traject. Uit de afstand en de tijd volgt je gemiddelde snelheid. Ligt die boven de limiet, dan volgt een boete.")),
            ("Waar ze staan", P("Vlaanderen plaatst trajectcontroles op snelwegen, maar ook op gewestwegen, in tunnels en in de bebouwde kom, soms over maar een paar honderd meter. In Wallonië en Brussel komen er ook steeds meer bij. Omdat de limiet buiten de bebouwde kom in Vlaanderen 70 is, liggen veel trajecten op dat getal.")),
            ("Hoe Drivr helpt", P(HOW["nl"])),
        ],
        faq=[
            ("Is een waarschuwing voor trajectcontroles legaal in België?", "Ja. Radardetectoren en stoorzenders zijn wel verboden."),
            ("Kan een traject ook kort zijn?", "Ja, in Vlaanderen soms maar een paar honderd meter, bijvoorbeeld in een dorpskern of tunnel."),
            ("Werkt het in Wallonië?", "Ja, Drivr waarschuwt in heel België."),
        ],
    ),
    "fr": dict(
        slug="controle-trajet-app-belgique",
        title="Appli contrôle-trajet pour la Belgique : chaque tronçon signalé | Drivr",
        desc="Comment fonctionnent les contrôles-trajets en Wallonie, à Bruxelles et en Flandre, et comment Drivr vous prévient avant le début du tronçon.",
        h1="Les contrôles-trajets en Belgique",
        lead="La Belgique, et surtout la Flandre, compte beaucoup de contrôles-trajets, aussi en dehors des autoroutes. Drivr vous prévient avant le début d'un tronçon.",
        sections=[
            ("Comment ça marche", P("Des caméras enregistrent votre plaque au début et à la fin du tronçon. La distance et le temps donnent votre vitesse moyenne. Si elle dépasse la limite, une amende suit.")),
            ("Où ils se trouvent", P("La Flandre en installe sur autoroute, mais aussi sur les routes régionales, dans les tunnels et en agglomération, parfois sur quelques centaines de mètres seulement. En Wallonie et à Bruxelles, leur nombre augmente aussi. En Wallonie, la limite hors agglomération est de 90, contre 70 en Flandre.")),
            ("Comment Drivr aide", P(HOW["fr"])),
        ],
        faq=[
            ("Est-ce légal d'être averti des contrôles-trajets en Belgique ?", "Oui. Les détecteurs et brouilleurs de radar sont en revanche interdits."),
            ("Un tronçon peut-il être court ?", "Oui, en Flandre parfois quelques centaines de mètres, dans un centre de village ou un tunnel."),
            ("Ça marche en Flandre ?", "Oui, Drivr prévient dans toute la Belgique."),
        ],
    ),
    "en": dict(
        slug="average-speed-check-app-belgium",
        title="Average speed check app for Belgium (trajectcontrole) | Drivr",
        desc="How average speed checks work in Flanders, Brussels and Wallonia, and how Drivr warns you before a section starts.",
        h1="Average speed checks in Belgium",
        lead="Belgium, and Flanders in particular, has many average speed checks, also away from motorways. Drivr warns you before a section starts.",
        sections=[
            ("How it works", P("Cameras record your number plate at the start and end of the section. Distance and time give your average speed. If it is above the limit, a fine follows.")),
            ("Where they are", P("Flanders installs them on motorways but also on regional roads, in tunnels and in towns, sometimes over just a few hundred metres. Wallonia and Brussels are adding more too. Because the rural limit in Flanders is 70, many sections are set to that.")),
            ("How Drivr helps", P(HOW["en"])),
        ],
        faq=[
            ("Is a warning for average speed checks legal in Belgium?", "Yes. Radar detectors and jammers are banned."),
            ("Can a section be short?", "Yes, in Flanders sometimes only a few hundred metres, for example through a village centre or a tunnel."),
            ("Does it work in Wallonia?", "Yes, Drivr warns across Belgium."),
        ],
    ),
}

AVERAGE["uk"] = {
    "en": dict(
        slug="average-speed-camera-app-uk",
        title="Average speed camera app for the UK | Drivr",
        desc="How average speed cameras work in the UK, where you find them, and how Drivr warns you before a section starts, in mph.",
        h1="Average speed cameras in the UK",
        lead="Average speed cameras time you between two or more points and work out your average. Drivr warns you before the section starts, with the limit in mph on screen the whole way.",
        sections=[
            ("How they work", P("Cameras on gantries read your number plate at each point. Distance and time give your average speed. Slowing down for the cameras alone does not help: what counts is the average between them.")),
            ("Where you find them", P("They are common through roadworks on motorways, where the temporary limit is often 50 mph, and on long rural A roads with a poor crash record. Signs with a camera symbol and the words average speed check announce them.")),
            ("How Drivr helps", P(HOW["en"]) + P("Roadworks limits change often and are not always mapped yet. Watch the signs, and use the limit in Drivr as a backup.")),
        ],
        faq=[
            ("Are average speed camera warnings legal in the UK?", "Yes."),
            ("Are they active all the time?", "Assume they are. Some sections at roadworks stay in place for months."),
            ("Does Drivr show the roadworks limit?", "Only when it is mapped. The signs always take priority."),
        ],
    ),
}

AVERAGE["es"] = {
    "es": dict(
        slug="app-tramos-velocidad-media-espana",
        title="App de tramos de velocidad media en España | Drivr",
        desc="Cómo funcionan los tramos de control de velocidad media de la DGT, dónde están y cómo te avisa Drivr antes de empezar un tramo.",
        h1="Tramos de velocidad media en España",
        lead="En un tramo de velocidad media no cuenta tu velocidad en un punto, sino tu media a lo largo del tramo. Drivr te avisa antes del inicio para que mantengas el límite todo el recorrido.",
        sections=[
            ("Cómo funciona", P("Cámaras al inicio y al final del tramo registran tu matrícula y la hora. Con la distancia y el tiempo se calcula tu velocidad media. Si supera el límite, te multan aunque no hayas pasado por ningún radar fijo.")),
            ("Dónde están", P("La DGT publica la lista de tramos. Suelen estar en carreteras convencionales con muchos accidentes, en túneles y en algunos tramos de autovía. Una señal indica el inicio del control.")),
            ("Cómo ayuda Drivr", P(HOW["es"]) + P("Con el límite en pantalla ves durante todo el tramo si vas por debajo.")),
        ],
        faq=[
            ("¿Es legal que una app avise de los tramos?", "Sí. La DGT publica los tramos y los avisadores son legales."),
            ("¿Qué pasa si el límite cambia dentro del tramo?", "El sistema tiene en cuenta cada límite. Drivr muestra siempre el límite del punto donde estás."),
            ("¿Sirve frenar al final del tramo?", "No mucho: cuenta la media de todo el tramo."),
        ],
    ),
    "en": dict(
        slug="average-speed-check-app-spain",
        title="Average speed section app for Spain (tramos) | Drivr",
        desc="How the DGT's average speed sections (tramos) work in Spain, where they are, and how Drivr warns you before a section starts.",
        h1="Average speed sections in Spain",
        lead="On an average speed section it is not your speed at one point that counts, but your average along the whole tramo. Drivr warns you before it starts so you keep to the limit all the way.",
        sections=[
            ("How it works", P("Cameras at the start and end of the section record your number plate and the time. Distance and time give your average speed. If it is above the limit you are fined, even without passing a fixed camera.")),
            ("Where they are", P("The DGT publishes the list of sections. They are mostly on conventional roads with many crashes, in tunnels and on some stretches of motorway. A sign marks the start.")),
            ("How Drivr helps", P(HOW["en"]) + P("With the limit on screen you can see along the whole section whether you are below it.")),
        ],
        faq=[
            ("Is it legal for an app to warn about sections?", "Yes. The DGT publishes the sections and warning apps are legal."),
            ("What if the limit changes within the section?", "The system accounts for each limit. Drivr always shows the limit where you are."),
            ("Does braking at the end help?", "Not much: the average over the whole section counts."),
        ],
    ),
}

CAMERA_HREFLANG = {
    "nl": {"nl": "nl-NL"}, "be": {"nl": "nl-BE", "fr": "fr-BE"}, "es": {"es": "es-ES"},
    "uk": {"en": "en-GB"}, "ie": {"en": "en-IE"}, "us": {"en": "en-US", "es": "es-US"}, "fr": {"fr": "fr-FR"},
}
