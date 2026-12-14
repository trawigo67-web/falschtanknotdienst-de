"""Unterseiten für die Google-Suche: Ratgeber zu den Fällen, Kosten und das Einsatzgebiet (Köln, Würselen, NRW).

Jede Seite ist eine eigene Adresse mit eigenem Titel, eigener Beschreibung und echtem Inhalt, der ohne JavaScript
lesbar ist. Ortsseiten: Köln und Würselen hier, weitere Orte in tools/orte.py. Jede Seite braucht eigenen Inhalt zum Ort (Stadtteile,
Nachbarorte, Autobahnen, Anfahrt); Seiten nur mit ausgetauschtem Ortsnamen wertet Google als Brückenseiten.
Fakten zu Sofortmaßnahmen, Fällen und Versicherung: ADAC-Ratgeber „Falsch getankt?“ (Stand November 2026).
"""
import html as htmlmod
import json

E = htmlmod.escape


def call_box(cfg, only=None):
    rows = []
    for key, label in (("west", "Köln, Würselen und ganz NRW"), ("rm", "Frankfurt und Rhein-Main"), ("by", "Bayern")):
        if only and key not in only:
            continue
        r = cfg["regions"][key]
        rows.append('<a class="pg-call" href="tel:%s"><span class="pg-call-l">Jetzt anrufen</span><span class="pg-call-n">%s</span>'
                    '<span class="pg-call-w">%s</span></a>' % (r["tel"], E(r["num"]), E(label)))
    return '<div class="pg-calls">%s</div>' % "".join(rows)


def pages(cfg):
    car, camper = cfg["price"]["car"], cfg["price"]["camper"]
    W, R, B = (cfg["regions"][k]["num"] for k in ("west", "rm", "by"))
    first = """<div class="pg-alert"><strong>Motor aus lassen.</strong> Nicht starten, die Zündung nicht einschalten. Sind Sie schon gefahren:
an der nächsten sicheren Stelle anhalten, Motor abstellen, nicht erneut starten.</div>"""
    P = []

    P.append(dict(slug="falsch-getankt", short="Falsch getankt: was tun?",
        title="Falsch getankt? Was Sie jetzt tun sollten | {brand}",
        desc="Falsch getankt: Motor aus lassen, Zündung aus, Tank abpumpen lassen. Was bei Benzin statt Diesel, Diesel statt Benzin und AdBlue gilt, auch wenn Sie schon gefahren sind.",
        h1="Falsch getankt: was Sie jetzt tun sollten",
        lead="Wer an der Zapfsäule den falschen Kraftstoff erwischt, kann den Schaden bei einer Falschbetankung meist klein halten. Entscheidend ist, was in den nächsten Minuten passiert.",
        body=first + """
<h2>Die ersten Schritte</h2>
<ol>
<li><strong>Tankvorgang sofort stoppen.</strong> Je weniger falscher Kraftstoff im Tank ist, desto besser.</li>
<li><strong>Motor nicht starten, Zündung aus lassen.</strong> Bei manchen Autos läuft die Kraftstoffpumpe schon an, wenn die Fahrertür geöffnet oder die Zündung eingeschaltet wird. Dann gelangt das Gemisch aus dem Tank in die Leitungen.</li>
<li><strong>Schon losgefahren?</strong> Anhalten, sobald es sicher geht, Motor abstellen und nicht erneut starten.</li>
<li><strong>Fahrzeug nicht selbst leeren.</strong> Kraftstoff ist leicht entzündlich und muss fachgerecht entsorgt werden.</li>
<li><strong>Anrufen.</strong> Unser Abpumpservice sagt Ihnen am Telefon den Preis und wann wir da sind, und pumpt den Tank direkt vor Ort ab. Sie brauchen keinen Abschleppwagen.</li>
</ol>
<h2>Welcher Fall liegt vor?</h2>
<ul class="pg-cards">
<li><a href="/benzin-im-diesel/"><strong>Benzin statt Diesel</strong><span>Der häufigste und heikelste Fall, auch Super oder E10 im Diesel.</span></a></li>
<li><a href="/diesel-im-benziner/"><strong>Diesel statt Benzin</strong><span>Seltener, weil der Stutzen meist kleiner ist.</span></a></li>
<li><a href="/adblue-im-dieseltank/"><strong>AdBlue im Dieseltank</strong><span>Zündung aus lassen ist hier besonders wichtig.</span></a></li>
<li><a href="/motorrad/"><strong>Motorrad</strong><span>Diesel im Benziner, E10 ohne Freigabe.</span></a></li>
<li><a href="/transporter-lkw/"><strong>Transporter und Lkw</strong><span>Auch große Tanks, auch AdBlue.</span></a></li>
</ul>
<h2>Was nicht so schlimm ist</h2>
<p><strong>Super Plus statt Super</strong> ist unkritisch, Sie haben nur mehr bezahlt. Auch <strong>Super statt Super Plus</strong> muss nicht abgepumpt werden: Der Klopfsensor stellt den Motor auf die niedrigere Oktanzahl ein. <strong>E10 statt E5</strong> ist unbedenklich, wenn Ihr Auto für E10 freigegeben ist; das steht in den Herstellerangaben. Ist es nicht freigegeben, tanken Sie möglichst bald ethanolarmen Kraftstoff nach und fragen Sie im Zweifel kurz bei uns nach.</p>
<h2>Woran Sie den richtigen Kraftstoff erkennen</h2>
<p>An der Form des Zeichens auf Zapfpistole und Tankklappe: Ein <strong>Kreis</strong> steht für Benzin (E5, E10), ein <strong>Quadrat</strong> für Diesel (B7). AdBlue gehört nur in den eigenen Einfüllstutzen, meist mit blauem Deckel.</p>
<p>Schon gefahren? Was dem Auto dann droht: <a href="/falsch-getankt-und-gefahren/">Falsch getankt und gefahren</a>. Wie Sie Verwechslungen künftig vermeiden: <a href="/falsch-tanken-vermeiden/">Falsch tanken vermeiden</a>.</p>
<h2>Wer die Kosten trägt</h2>
<p>In der Regel zahlt der Fahrer selbst; die Kfz-Haftpflicht springt meist nicht ein. Manche Schutzbriefe übernehmen einen Teil. Mehr dazu: <a href="/versicherung/">Zahlt die Versicherung?</a> und <a href="/kosten/">Was das Abpumpen kostet</a>.</p>
"""))

    P.append(dict(slug="benzin-im-diesel", short="Benzin statt Diesel",
        title="Benzin statt Diesel getankt und gefahren? | {brand}",
        desc="Benzin statt Diesel getankt, vielleicht schon gefahren? Woran Sie es merken, was jetzt zu tun ist, was es kostet und wie das Abpumpen vor Ort abläuft.",
        h1="Benzin statt Diesel getankt",
        lead="Der häufigste Fall an der Zapfsäule: Die Benzinpistole passt problemlos in den Dieselstutzen. Ob Super, Super Plus oder E10, für den Diesel ist es Benzin. Für moderne Dieselmotoren ist das ernst.",
        body=first + """
<h2>Warum Benzin dem Diesel schadet</h2>
<p>Dieselkraftstoff schmiert die Hochdruckpumpe und die Einspritzdüsen mit. Benzin tut das nicht. Läuft der Motor mit dem Gemisch, kann das Einspritzsystem Schaden nehmen. Dann müssen im schlimmsten Fall Hochdruckpumpe, Injektoren, Leitungen und Tank getauscht werden, was mehrere tausend Euro kosten kann.</p>
<p>Dass ein paar Liter Benzin im Diesel nichts ausmachen, galt für alte Vorkammer- und Wirbelkammer-Diesel. Bei heutigen Motoren mit Common-Rail- oder Pumpe-Düse-Einspritzung stimmt das nicht mehr.</p>
<h2>Solange der Motor nicht gelaufen ist</h2>
<p>Dann ist das Gemisch nur im Tank. Der Tank wird abgepumpt, das System gespült, und Sie tanken richtigen Diesel. In aller Regel können Sie danach weiterfahren.</p>
<h2>Benzin statt Diesel getankt und gefahren</h2>
<p>Typische Anzeichen: Der Motor läuft unruhig oder klopft, verliert Leistung, ruckelt oder geht aus und springt danach schlecht an. Manchmal merken Sie zunächst gar nichts, wenn nur wenig Benzin im Tank ist. Verlassen Sie sich nicht darauf.</p>
<p>Anhalten, Motor aus, nicht erneut starten. Sagen Sie uns am Telefon, wie weit Sie gefahren sind und ob der Motor unruhig lief. Oft reichen auch dann Abpumpen und Spülen. Ob zusätzlich eine Werkstatt nötig ist, sagen wir Ihnen ehrlich.</p>
<h2>Was kostet das?</h2>
<p>Solange der Motor nicht gelaufen ist, ist Abpumpen meist die günstigste Lösung. Den Festpreis nennen wir Ihnen am Telefon. Mehr dazu: <a href="/kosten/">Kosten</a> und <a href="/versicherung/">Zahlt die Versicherung?</a></p>
<h2>So läuft der Einsatz</h2>
<ol>
<li>Sie rufen an und sagen, wo Sie stehen, welches Auto und wie viel getankt wurde.</li>
<li>Sie erfahren den Festpreis, bevor wir losfahren.</li>
<li>Wir pumpen das Gemisch vor Ort ab, spülen und füllen richtigen Kraftstoff auf.</li>
<li>Den abgepumpten Kraftstoff nehmen wir zur fachgerechten Entsorgung mit.</li>
</ol>
<p>Andere Fälle: <a href="/diesel-im-benziner/">Diesel statt Benzin</a> · <a href="/adblue-im-dieseltank/">AdBlue im Dieseltank</a> · <a href="/falsch-getankt/">alle Sofortmaßnahmen</a></p>
"""))

    P.append(dict(slug="diesel-im-benziner", short="Diesel statt Benzin",
        title="Diesel statt Benzin getankt und gefahren? | {brand}",
        desc="Diesel statt Benzin getankt, vielleicht schon gefahren? Woran Sie es merken, was Diesel im Benzinmotor anrichtet und wie wir den Tank vor Ort abpumpen.",
        h1="Diesel statt Benzin getankt",
        lead="Seltener als der umgekehrte Fall, weil die Dieselpistole bei vielen Autos nicht in den Benzinstutzen passt. Bei aktuellen Modellen klappt es trotzdem oft.",
        body=first + """
<h2>Was Diesel im Benzinmotor anrichtet</h2>
<p>Diesel zündet im Benzinmotor schlecht. Der Motor läuft unrund, ruckelt oder geht aus. Schäden an der Einspritzanlage und an der Abgasreinigung, etwa am Katalysator, sind nicht auszuschließen.</p>
<h2>Diesel statt Benzin getankt und gefahren: woran Sie es merken</h2>
<p>Meist schon nach kurzer Strecke: Der Motor ruckelt, verliert Leistung, qualmt aus dem Auspuff oder geht aus. Dann anhalten, sobald es sicher geht, Motor abstellen und nicht erneut starten.</p>
<h2>Kommt es auf die Menge an?</h2>
<p>Ja. Wenige Liter Diesel in einem fast vollen Benzintank sind weniger kritisch als ein halb voller Tank Diesel. Was für Ihr Auto gilt, steht in der Betriebsanleitung. Im Zweifel: Motor aus lassen und anrufen. Am Telefon klären wir mit Ihnen, ob Abpumpen nötig ist.</p>
<h2>So helfen wir</h2>
<p>Wir pumpen den Tank vor Ort ab, spülen das Kraftstoffsystem und füllen richtigen Kraftstoff auf. Ohne Abschleppen und ohne Werkstatttermin. Den Festpreis nennen wir Ihnen vorab am Telefon.</p>
<p>Andere Fälle: <a href="/benzin-im-diesel/">Benzin statt Diesel</a> · <a href="/adblue-im-dieseltank/">AdBlue im Dieseltank</a> · <a href="/falsch-getankt/">alle Sofortmaßnahmen</a></p>
"""))

    P.append(dict(slug="adblue-im-dieseltank", short="AdBlue im Dieseltank",
        title="AdBlue im Dieseltank? Zündung aus lassen | {brand}",
        desc="AdBlue versehentlich in den Dieseltank gefüllt: Warum die Zündung aus bleiben muss, was eine Tankreinigung bringt und wie wir vor Ort helfen.",
        h1="AdBlue im Dieseltank",
        lead="AdBlue ist eine Harnstofflösung für die Abgasreinigung. Im Dieseltank hat sie nichts verloren, und hier zählt besonders, dass die Zündung aus bleibt.",
        body=first + """
<h2>Warum die Zündung aus bleiben muss</h2>
<p>Solange die Zündung nicht eingeschaltet war, ist das AdBlue nur im Tank. Dann genügt meist eine gründliche Reinigung des Tanks. Wird die Zündung eingeschaltet, kann die Kraftstoffpumpe AdBlue in das Einspritzsystem befördern. Dann müssen oft Pumpen, Leitungen, Filter und Injektoren erneuert werden.</p>
<h2>Der umgekehrte Fall</h2>
<p>Diesel oder Benzin im AdBlue-Tank ist kaum möglich: Der AdBlue-Stutzen ist mit 19,75 Millimetern enger als die Zapfpistolen für Diesel (25 Millimeter) und Benzin (21 Millimeter).</p>
<h2>So helfen wir</h2>
<p>Wir pumpen den Tank vor Ort ab und reinigen ihn, bevor richtiger Diesel hineinkommt. Sagen Sie uns am Telefon, ob die Zündung eingeschaltet war. Dann sagen wir Ihnen ehrlich, ob zusätzlich eine Werkstatt nötig ist.</p>
<p>Andere Fälle: <a href="/benzin-im-diesel/">Benzin im Diesel</a> · <a href="/diesel-im-benziner/">Diesel im Benziner</a> · <a href="/falsch-getankt/">alle Sofortmaßnahmen</a></p>
"""))

    P.append(dict(slug="kosten", short="Kosten",
        title="Tank abpumpen nach Falschbetankung: Kosten | {brand}",
        desc="Abpumpen nach Falschbetankung: Pkw ab %s €, Wohnmobil ab %s €. Festpreis am Telefon, bevor wir losfahren. Wer die Kosten trägt und wie Sie bezahlen." % (car, camper),
        h1="Was das Abpumpen kostet",
        lead="Was kostet es, den Tank abpumpen zu lassen? Sie erfahren den Festpreis am Telefon, bevor wir losfahren. Erst wenn Sie zustimmen, kommen wir.",
        body="""
<div class="pg-prices"><div><span>Pkw</span><strong>ab %s €</strong><small>Abpumpen und Spülen</small></div><div><span>Wohnmobil</span><strong>ab %s €</strong><small>Größerer Tank, längere Absaugung</small></div></div>
<h2>Wovon der Preis abhängt</h2>
<ul>
<li>Fahrzeug und Tankgröße</li>
<li>wie viel falscher Kraftstoff im Tank ist</li>
<li>ob der Motor schon gelaufen ist und gespült werden muss</li>
<li>wo Sie stehen</li>
</ul>
<p>Transporter, Motorrad oder ein anderes Fahrzeug? Den Preis erfahren Sie ebenfalls direkt am Telefon.</p>
<h2>Wer die Kosten trägt</h2>
<p>Meist der Fahrer selbst: Die Kfz-Versicherung zahlt bei einer Falschbetankung in der Regel nicht. Manche Schutzbriefe und Kaskoverträge übernehmen einen Teil. Sie erhalten eine Rechnung, die Sie einreichen können. Mehr dazu: <a href="/versicherung/">Zahlt die Versicherung?</a></p>
<h2>Warum Abpumpen sich lohnt</h2>
<p>Läuft der Motor mit dem falschen Kraftstoff, kann ein Schaden am Einspritzsystem entstehen, der mehrere tausend Euro kostet. Abpumpen, solange das Gemisch nur im Tank ist, ist dagegen günstig.</p>
<h2>So bezahlen Sie</h2>
<p>Direkt vor Ort: bar, per Echtzeit-Überweisung, mit PayPal oder mit Karte (Visa, Mastercard, American Express, Maestro).</p>
""" % (car, camper)))

    P.append(dict(slug="versicherung", short="Zahlt die Versicherung?",
        title="Falschbetankung: Zahlt die Versicherung? | {brand}",
        desc="Haftpflicht, Teilkasko, Vollkasko, Schutzbrief: wer bei Falschbetankung zahlt, was im Vertrag steht und was Sie für die Versicherung festhalten sollten.",
        h1="Falsch getankt: Zahlt die Versicherung?",
        lead="Meistens nicht. Ganz ausgeschlossen ist es aber nicht. Entscheidend sind Ihr Vertrag und wie es zur Falschbetankung kam.",
        body="""
<h2>Die Versicherungen im Überblick</h2>
<ul>
<li><strong>Kfz-Haftpflicht:</strong> Sie zahlt für Schäden, die Sie anderen zufügen, nicht für Ihr eigenes Auto. Für das Abpumpen oder eine Reparatur am eigenen Fahrzeug ist sie in der Regel nicht zuständig.</li>
<li><strong>Vollkasko:</strong> Viele Bedingungen schließen sogenannte Betriebs- oder Bedienungsschäden aus, und dazu zählt eine Falschbetankung meist. Ein Blick in Ihre Vertragsbedingungen lohnt sich trotzdem.</li>
<li><strong>Teilkasko:</strong> Das Oberlandesgericht Düsseldorf hat 2008 entschieden (Az. I-4 U 12/08): Der Motorschaden durch das Falschtanken selbst war nicht versichert. Weil das Auto danach in Brand geriet, musste die Teilkasko den Brandschaden aber zahlen. Daraus folgt kein Anspruch für jeden Vertrag; es kommt auf den Einzelfall und die Bedingungen an.</li>
<li><strong>Schutzbrief und Automobilclub:</strong> Je nach Tarif werden Pannenhilfe oder Abschleppen übernommen. Das Abpumpen selbst oder Schäden am Kraftstoffsystem sind damit nicht automatisch abgedeckt. Fragen Sie im Zweifel kurz bei Ihrem Anbieter nach.</li>
</ul>
<h2>Wenn die Tankstelle schuld sein könnte</h2>
<p>Hat Tankstellenpersonal falsch getankt oder war die Zapfsäule falsch beschriftet, kann die Tankstelle haften. Das hängt vom Einzelfall und vom Nachweis ab. Machen Sie deshalb sofort Fotos von Zapfsäule, Zapfpistole und Beschilderung, heben Sie den Kassenbon auf und notieren Sie Zeugen.</p>
<h2>Kulanz: Nachfragen lohnt sich</h2>
<p>Auch wenn der Vertrag die Falschbetankung nicht abdeckt, helfen manche Versicherer langjährigen, schadenfreien Kunden aus Kulanz und übernehmen die Kosten ganz oder zum Teil. Einen Anspruch darauf gibt es nicht, und jede Versicherung entscheidet selbst. Rufen Sie Ihren Versicherer an, schildern Sie den Fall und fragen Sie ausdrücklich nach einer Kulanzregelung. Sprechen Sie uns am Telefon darauf an: Wir sagen Ihnen, welche Unterlagen Sie dafür brauchen, und geben Ihnen die Rechnung über den Einsatz mit.</p>
<h2>Was Sie für die Versicherung festhalten sollten</h2>
<ol>
<li>Kassenbon mit Kraftstoffsorte und Menge</li>
<li>Fotos von Zapfsäule und Tankklappe</li>
<li>ob der Motor gelaufen ist und wie weit Sie gefahren sind</li>
<li>die Rechnung über das Abpumpen</li>
</ol>
<p>Wir sind kein Versicherungsberater. Was Ihr Vertrag abdeckt, kann nur Ihre Versicherung verbindlich sagen.</p>
<p>Mehr dazu: <a href="/kosten/">Was das Abpumpen kostet</a> · <a href="/falsch-getankt/">Was Sie jetzt tun sollten</a></p>
"""))

    P.append(dict(slug="mietwagen-firmenwagen", short="Mietwagen, Leasing, Firmenwagen",
        title="Mietwagen oder Firmenwagen falsch getankt? | {brand}",
        desc="Falsch getankt mit Mietwagen, Leasing- oder Firmenwagen: zuerst Vermieter oder Arbeitgeber anrufen, Motor aus lassen, alles festhalten. So helfen wir danach.",
        h1="Falsch getankt mit Mietwagen, Leasing- oder Firmenwagen",
        lead="Das Auto gehört nicht Ihnen. Deshalb gilt neben „Motor aus lassen“ vor allem eins: zuerst den Eigentümer anrufen.",
        body=first + """
<h2>So gehen Sie vor</h2>
<ol>
<li><strong>Motor aus lassen</strong>, Zündung nicht einschalten.</li>
<li><strong>Vermieter, Leasinggeber oder Arbeitgeber anrufen.</strong> Viele Vermieter haben eine eigene Pannennummer und schreiben vor, wer das Auto abpumpen darf. Wer ohne Zustimmung selbst einen Dienst beauftragt, verstößt womöglich gegen die Mietbedingungen.</li>
<li><strong>Alles festhalten:</strong> Kassenbon, Fotos von Zapfsäule und Tankklappe, Uhrzeit, ob der Motor gelaufen ist.</li>
<li><strong>Erst dann uns beauftragen</strong>, wenn der Vermieter oder Ihr Fuhrpark zustimmt oder Sie selbst entscheiden dürfen.</li>
</ol>
<h2>Wer zahlt?</h2>
<p>Bei einem Mietwagen haftet in der Regel, wer den falschen Kraftstoff getankt hat. Typische Mietbedingungen verpflichten dazu, den richtigen Kraftstoff zu verwenden; eine vereinbarte Haftungsreduzierung kann bei Falschbetankung entfallen. Was genau gilt, steht in Ihrem Mietvertrag. Bei Leasing- und Firmenwagen regeln das der Leasingvertrag oder die Firmenwagenregelung.</p>
<h2>So helfen wir</h2>
<p>Wenn Sie uns beauftragen dürfen, pumpen wir vor Ort ab, spülen und füllen richtigen Kraftstoff auf. Sie bekommen eine Rechnung mit allen Angaben, die Vermieter oder Fuhrpark brauchen. Auf Wunsch sprechen wir vorher am Telefon direkt mit Ihrem Fuhrpark.</p>
<p>Mehr dazu: <a href="/versicherung/">Zahlt die Versicherung?</a> · <a href="/kosten/">Kosten</a></p>
"""))

    P.append(dict(slug="motorrad", short="Motorrad falsch getankt",
        title="Motorrad falsch getankt? Abpumpen vor Ort | {brand}",
        desc="Motorrad falsch getankt, etwa Diesel im Benziner oder E10 ohne Freigabe: Motor aus lassen, nicht weiterfahren. Wir pumpen den Tank vor Ort ab.",
        h1="Motorrad falsch getankt",
        lead="Auch am Motorrad passiert es: An vielen Tankstellen passt die Dieselpistole in den Tankstutzen. Dann gilt dasselbe wie beim Auto.",
        body=first + """
<h2>Was jetzt wichtig ist</h2>
<ul>
<li><strong>Nicht starten.</strong> Motorräder fahren mit Benzin; Diesel verbrennt im Benzinmotor schlecht, der Motor läuft unrund oder geht aus.</li>
<li><strong>Nicht selbst ablassen.</strong> Benzin ist leicht entzündlich und muss fachgerecht entsorgt werden.</li>
<li><strong>E10 statt Super?</strong> Unbedenklich, wenn Ihr Motorrad für E10 freigegeben ist. Das steht in den Herstellerangaben. Im Zweifel fragen Sie kurz bei uns nach.</li>
</ul>
<h2>So helfen wir</h2>
<p>Wir kommen zu Ihnen, pumpen den Tank ab, spülen bei Bedarf und füllen richtigen Kraftstoff auf. Sagen Sie uns am Telefon Marke, Modell und wie viel getankt wurde. Den Preis erfahren Sie, bevor wir losfahren.</p>
<p>Mehr dazu: <a href="/diesel-im-benziner/">Diesel im Benziner</a> · <a href="/falsch-getankt/">alle Sofortmaßnahmen</a></p>
"""))

    P.append(dict(slug="transporter-lkw", short="Transporter und Lkw",
        title="Transporter oder Lkw falsch getankt? Abpumpen vor Ort | {brand}",
        desc="Transporter, Lkw oder Bus falsch getankt, auch AdBlue im Dieseltank: Wir pumpen auch große Tanks vor Ort ab, rund um die Uhr. Preis vorab am Telefon.",
        h1="Transporter oder Lkw falsch getankt",
        lead="Bei Nutzfahrzeugen zählt jede Stunde Standzeit. Wir pumpen auch große Tanks direkt vor Ort ab, an der Tankstelle, auf dem Firmenhof oder auf dem Rastplatz.",
        body=first + """
<h2>Typische Fälle</h2>
<ul>
<li><strong>Benzin im Diesel:</strong> Transporter fahren meist mit Diesel. Schon wenig Benzin kann der Einspritzanlage schaden, wenn der Motor läuft. Mehr dazu: <a href="/benzin-im-diesel/">Benzin im Diesel</a>.</li>
<li><strong>AdBlue im Dieseltank:</strong> Bei Lkw liegen Diesel- und AdBlue-Stutzen oft nah beieinander. Zündung aus lassen, dann reicht meist eine gründliche Tankreinigung. Mehr dazu: <a href="/adblue-im-dieseltank/">AdBlue im Dieseltank</a>.</li>
</ul>
<h2>Was wir am Telefon wissen müssen</h2>
<ol>
<li>Fahrzeug und ungefähre Tankgröße</li>
<li>wie viel falscher Kraftstoff getankt wurde</li>
<li>ob der Motor oder die Zündung an war</li>
<li>wo das Fahrzeug steht und ob es dort sicher stehen kann</li>
</ol>
<p>Den Preis erfahren Sie, bevor wir losfahren. Sie bekommen eine Rechnung für Ihre Buchhaltung oder Ihren Fuhrpark.</p>
<p>Mehr dazu: <a href="/mietwagen-firmenwagen/">Firmen- und Leasingfahrzeuge</a> · <a href="/kosten/">Kosten</a></p>
"""))

    steps = """<h2>So läuft der Einsatz</h2>
<ol>
<li>Sie rufen an und sagen, wo Sie stehen, welches Fahrzeug und welcher Kraftstoff.</li>
<li>Sie erfahren den Festpreis und wann wir bei Ihnen sind, bevor wir losfahren.</li>
<li>Wir pumpen direkt vor Ort ab, spülen und füllen richtigen Kraftstoff auf.</li>
<li>Sie bezahlen vor Ort und bekommen eine Rechnung.</li>
</ol>"""
    P.append(dict(key="west", slug="einsatzgebiet/koeln", short="Köln",
        h1="Falsch getankt in Köln",
        title="Falsch getankt in Köln? Tank abpumpen vor Ort, 24/7 | {brand}",
        desc="Falsch getankt in Köln: Motor aus lassen und anrufen. Wir pumpen in allen Stadtbezirken und im Umland direkt vor Ort ab, rund um die Uhr unter %s. Festpreis vorab." % W,
        lead="Sie stehen in Köln mit dem falschen Kraftstoff im Tank? Lassen Sie den Motor aus und rufen Sie an. Wir kommen zur Tankstelle, auf den Parkplatz oder vor Ihre Haustür.",
        calls=["west"], service_area=["Köln", "Leverkusen", "Bergisch Gladbach", "Hürth", "Frechen", "Bonn"],
        body=first + """
<h2>In ganz Köln unterwegs</h2>
<p>Wir kommen in alle neun Kölner Stadtbezirke: Innenstadt, Rodenkirchen, Lindenthal, Ehrenfeld, Nippes, Chorweiler, Porz, Kalk und Mülheim. Dazu ins Umland, zum Beispiel nach Leverkusen, Bergisch Gladbach, Hürth, Frechen, Pulheim, Brühl, Wesseling, Troisdorf und Bonn.</p>
<h2>An der Tankstelle</h2>
<p>Sagen Sie dem Personal Bescheid, dass Sie falsch getankt haben. Muss das Auto aus dem Weg, schieben Sie es mit Helfern auf einen Parkplatz, ohne den Motor zu starten. Dort pumpen wir ab.</p>
<h2>Auf der Autobahn rund um Köln</h2>
<p>Auf dem Kölner Autobahnring (A1, A3, A4) und auf Strecken wie der A57 oder der A555 geht Ihre Sicherheit vor: Warnblinker an, Warnweste anziehen, hinter die Schutzplanke gehen. Steht das Fahrzeug gefährlich, rufen Sie die Polizei unter 110. Auf Rastplätzen, Autohöfen und an Tankstellen pumpen wir direkt vor Ort ab.</p>
""" + steps + """
<p>Mehr dazu: <a href="/falsch-getankt/">Was Sie jetzt tun sollten</a> · <a href="/kosten/">Kosten</a> · <a href="/einsatzgebiet/wuerselen/">Falsch getankt in Würselen</a></p>
"""))

    P.append(dict(key="west", slug="einsatzgebiet/wuerselen", short="Würselen",
        h1="Falsch getankt in Würselen",
        title="Falsch getankt in Würselen oder Aachen? Abpumpen vor Ort | {brand}",
        desc="Falsch getankt in Würselen, Aachen oder Umgebung: Motor aus lassen und anrufen. Wir pumpen den Tank direkt vor Ort ab, rund um die Uhr unter %s. Festpreis vorab." % W,
        lead="Sie stehen in Würselen oder in der Nähe mit dem falschen Kraftstoff im Tank? Lassen Sie den Motor aus und rufen Sie an. Wir kommen zu Ihnen, pumpen ab und füllen richtigen Kraftstoff auf.",
        calls=["west"], service_area=["Würselen", "Aachen", "Herzogenrath", "Alsdorf", "Eschweiler", "Stolberg"],
        body=first + """
<h2>Würselen und die StädteRegion Aachen</h2>
<p>Wir kommen nach Würselen, auch nach Broichweiden und Bardenberg, und in die Nachbarorte: Aachen, Herzogenrath, Alsdorf, Baesweiler, Eschweiler und Stolberg. Auch Übach-Palenberg und Düren liegen in unserem Einsatzgebiet.</p>
<h2>Rund um das Autobahnkreuz Aachen</h2>
<p>Würselen liegt nahe am Autobahnkreuz Aachen, wo sich A4 und A44 treffen. Sind Sie nach dem Tanken schon losgefahren: an der nächsten sicheren Stelle anhalten, Motor aus, Warnblinker an, Warnweste anziehen und hinter die Schutzplanke gehen. Auf Rastplätzen, Autohöfen und an Tankstellen pumpen wir direkt vor Ort ab.</p>
<h2>Mit Kennzeichen aus den Niederlanden oder Belgien</h2>
<p>Sie kommen über die Grenze und haben in Deutschland falsch getankt? Kein Problem: Wir helfen jedem Fahrzeug in unserem Einsatzgebiet, egal woher es kommt. Den Festpreis erfahren Sie am Telefon, bevor wir losfahren.</p>
""" + steps + """
<p>Mehr dazu: <a href="/falsch-getankt/">Was Sie jetzt tun sollten</a> · <a href="/kosten/">Kosten</a> · <a href="/einsatzgebiet/koeln/">Falsch getankt in Köln</a></p>
"""))

    P.append(dict(slug="falsch-getankt-und-gefahren", short="Falsch getankt und gefahren",
        title="Falsch getankt und gefahren: Folgen, Schäden, was der ADAC rät | {brand}",
        desc="Falsch getankt und schon gefahren? Was bei Benzin im Diesel, Diesel im Benziner und AdBlue im Tank am Auto kaputtgehen kann und was der ADAC rät. Sofort anhalten, Motor aus.",
        h1="Falsch getankt und gefahren: was dem Auto droht",
        lead="Sie haben den Fehler erst unterwegs bemerkt? Halten Sie an der nächsten sicheren Stelle an und stellen Sie den Motor ab. Wie groß der Schaden wird, hängt vom Kraftstoff ab und davon, wie lange der Motor lief.",
        body=first + """
<h2>Was der ADAC rät</h2>
<ul>
<li><strong>Tanken sofort abbrechen,</strong> sobald Ihnen der Irrtum auffällt.</li>
<li><strong>Motor nicht starten, Zündung nicht einschalten.</strong></li>
<li><strong>Fahrertür geschlossen lassen.</strong> Bei vielen modernen Autos läuft die empfindliche Vorförderpumpe schon an, wenn die Fahrertür geöffnet wird, spätestens beim Einschalten der Zündung.</li>
<li><strong>In die Betriebsanleitung schauen.</strong> Dort steht, was der Hersteller für Ihr Modell vorschreibt.</li>
<li><strong>Fehler erst während der Fahrt bemerkt?</strong> Sofort anhalten, wenn es sicher geht, und den Motor ausschalten.</li>
</ul>
<h2>Benzin im Diesel und gefahren</h2>
<p>Das ist der teuerste Fall. Lief der Motor, kann laut ADAC der Austausch des gesamten Einspritzsystems nötig werden: Hochdruckpumpe, Injektoren, Leitungen und Tank. Das kostet mehrere tausend Euro. Haben sich Späne im Kraftstoffsystem gebildet, führt an der Reparatur kein Weg vorbei. War der Motor dagegen noch aus und die Menge klein, reicht oft das Abpumpen. Mehr dazu: <a href="/benzin-im-diesel/">Benzin statt Diesel</a>.</p>
<h2>Diesel im Benziner und gefahren</h2>
<p>Schäden an der Einspritzanlage und an der Abgasnachbehandlung sind nicht auszuschließen. Je nach Motor und Menge kann es reichen, vorsichtig weiterzufahren und immer wieder richtigen Kraftstoff nachzutanken. In anderen Fällen muss der Tank leer gepumpt werden. Welcher Weg für Ihr Auto gilt, sagt der Hersteller. Im Zweifel ist Abpumpen die sichere Lösung. Mehr dazu: <a href="/diesel-im-benziner/">Diesel statt Benzin</a>.</p>
<h2>AdBlue im Dieseltank</h2>
<p>War die Zündung noch aus, reicht meist eine gründliche Reinigung des Tanks. War sie eingeschaltet, kann AdBlue ins Einspritzsystem gelangen. Dann müssen Pumpen, Leitungen, Filter und Injektoren erneuert werden, und das wird teuer. Mehr dazu: <a href="/adblue-im-dieseltank/">AdBlue im Dieseltank</a>.</p>
<h2>Warum frühes Anhalten Geld spart</h2>
<p>Mit jeder Minute Laufzeit verteilt sich das Gemisch weiter im Kraftstoffsystem. Solange der falsche Kraftstoff nur im Tank ist, genügen Abpumpen und Spülen, bei uns ab %s € für Pkw. Den Festpreis für Ihren Fall erfahren Sie am Telefon. Mehr dazu: <a href="/kosten/">Kosten</a>.</p>
<h2>Wer den Schaden zahlt</h2>
<p>Abpumpen und Folgeschäden zahlt in der Regel, wer falsch getankt hat. Die Kfz-Versicherung springt meist nicht ein. Mehr dazu: <a href="/versicherung/">Zahlt die Versicherung?</a></p>
<p><small>Fakten nach dem ADAC-Ratgeber „Falsch getankt? Das müssen Sie unbedingt beachten!“ (veröffentlicht am 26.08.2025), in eigenen Worten zusammengefasst.</small></p>
""" % car + steps))

    P.append(dict(slug="falsch-tanken-vermeiden", short="Falsch tanken vermeiden",
        title="Falsch tanken vermeiden: Ursachen, Tipps und Irrtümer | {brand}",
        desc="Warum falsch getankt wird und wie Sie es vermeiden: Zapfsäulen mit vielen Sorten, fremde Autos, Reservekanister, Diesel-Namen im Ausland und häufige Irrtümer.",
        h1="Falsch tanken vermeiden",
        lead="Falsch getankt wird selten aus Leichtsinn. Meist kommen ein fremdes Auto, eine unübersichtliche Zapfsäule und ein Moment Ablenkung zusammen. Wer die typischen Fallen kennt, greift seltener daneben.",
        body="""<h2>Warum es passiert</h2>
<ul>
<li><strong>Viele Sorten an einer Säule.</strong> Hängen mehrere Zapfpistolen dicht nebeneinander, ist der Griff zur falschen schnell passiert.</li>
<li><strong>Werbung statt Sortenname.</strong> Große Aufkleber auf der Pistole und Fantasienamen der Premiumsorten verraten nicht auf den ersten Blick, ob Benzin oder Diesel dahintersteckt.</li>
<li><strong>Ein fremdes Auto.</strong> Bei Mietwagen, Carsharing und Firmenwagen fehlt die Routine. Moderne Diesel klingen zudem fast wie Benziner.</li>
<li><strong>Kein Schutz am Stutzen.</strong> Die meisten Diesel haben einen Fehlbetankungsschutz, viele Benziner nicht. Die dickere Dieselpistole lässt sich dort oft trotzdem einführen.</li>
</ul>
<h2>So beugen Sie vor</h2>
<ol>
<li><strong>Erst lesen, dann tanken.</strong> Vergleichen Sie den Sortennamen an der Säule mit dem Zeichen in der Tankklappe: ein Kreis steht für Benzin, ein Quadrat für Diesel.</li>
<li><strong>Bei fremden Autos vorher klären.</strong> Welcher Kraftstoff passt, steht in der Tankklappe, im Fahrzeugschein (Feld P.3) und im Mietvertrag.</li>
<li><strong>Kleine oder fehlende Angabe am Tankdeckel?</strong> Kleben Sie sich einen gut lesbaren Hinweis in die Tankklappe.</li>
</ol>
<h2>Reservekanister und AdBlue</h2>
<p>Kanister mit dünnem Einfüllrohr passen in Benzin- und in Dieselstutzen. Beschriften Sie den Kanister oder nehmen Sie im Zweifel einen anderen. Dasselbe gilt für AdBlue aus dem 5- oder 10-Liter-Kanister: Ohne Schutz am Stutzen landet es leicht im Dieseltank. Der umgekehrte Fall ist selten, weil der AdBlue-Stutzen mit 19,75 mm schmaler ist als die Zapfpistolen für Benzin (21 mm) und Diesel (25 mm). Mehr dazu: <a href="/adblue-im-dieseltank/">AdBlue im Dieseltank</a>.</p>
<h2>Im Ausland heißt Diesel anders</h2>
<p>An der Zapfsäule steht dann zum Beispiel Gasóleo, Gazole, Nafta oder Mazot. Verlassen Sie sich auf die Zeichen, die in der EU einheitlich sind: Kreis für Benzin, Quadrat für Diesel.</p>
<h2>Häufige Irrtümer</h2>
<ul>
<li><strong>„Ein bisschen Benzin schadet dem Diesel nicht.“</strong> Das galt für alte Vorkammer- und Wirbelkammer-Diesel. Für heutige Direkteinspritzer gilt es nicht mehr, hier kann schon wenig Benzin teuer werden. Mehr dazu: <a href="/benzin-im-diesel/">Benzin statt Diesel</a>.</li>
<li><strong>„Super Plus bringt mehr Leistung.“</strong> Nein. Es schadet nicht, Sie haben nur mehr bezahlt.</li>
<li><strong>„Super statt Super Plus muss abgepumpt werden.“</strong> Nein. Der Klopfsensor stellt den Motor auf die niedrigere Oktanzahl ein. Nur sehr alte Autos ohne Klopfsensor sollten Sie bis zum nächsten Tanken schonen: nicht Vollgas, nicht steil bergauf, kein Anhänger.</li>
<li><strong>„E10 ist immer ein Problem.“</strong> Die allermeisten Autos sind für E10 freigegeben, dann ist es unbedenklich. Ohne Freigabe fragen Sie den Hersteller: Je nach Menge reicht es, mit Super Plus nachzutanken, oder der Tank muss abgepumpt werden.</li>
</ul>
<h2>Wenn es doch passiert ist</h2>
<p>Motor aus lassen, Zündung nicht einschalten und die Fahrertür möglichst geschlossen halten, weil bei vielen Autos schon dann die Kraftstoffpumpe anläuft. Dann anrufen. Alle Schritte: <a href="/falsch-getankt/">Falsch getankt: was tun?</a></p>
<p><small>Fakten nach dem ADAC-Ratgeber „Falsch getankt? Das müssen Sie unbedingt beachten!“ (veröffentlicht am 26.08.2025), in eigenen Worten zusammengefasst.</small></p>
"""))

    P.append(dict(slug="ueber-uns", short="Über uns",
        title="Über uns: Zentrale, Partnerbetriebe und Grundsätze | {brand}",
        desc="Wer Ihnen hilft, wenn Sie falsch getankt haben: eine Zentrale, die rund um die Uhr erreichbar ist, erfahrene Partnerbetriebe vor Ort und klare Grundsätze.",
        h1="Wer Ihnen hilft, wenn Sie falsch getankt haben",
        lead="Hinter diesem Service steht %s aus Köln. Wir nehmen Ihren Anruf an und schicken das Team los, das am schnellsten bei Ihnen ist. Vor Ort arbeiten erfahrene Partnerbetriebe." % E(cfg["company"]),
        body="""<h2>Rund um die Uhr ein Mensch am Telefon</h2>
<p>Tagsüber sitzt der Inhaber selbst in der Zentrale und nimmt Ihren Anruf an. Nachts hat unser Partnerbetrieb Bereitschaft. So erreichen Sie an jedem Tag und zu jeder Uhrzeit jemanden, der Ihnen sagt, wann Hilfe kommt und was sie kostet.</p>
<h2>So arbeiten wir</h2>
<p>Unsere Einsatzfahrzeuge sind in Köln, Haan und Würselen stationiert. Die Zentrale verfolgt alle Fahrzeuge per GPS und schickt das los, das gerade am besten liegt. Das Abpumpen übernehmen Partnerbetriebe. Die Google-Bewertungen auf unserer Startseite sind ihre Bewertungen, nicht unsere. Wir bleiben an jedem Auftrag dran, bis Sie weiterfahren.</p>
<h2>Unsere Grundsätze</h2>
<ul>
<li><strong>Wer liegen bleibt, dem wird geholfen.</strong> Egal wo, egal wann.</li>
<li><strong>Kein Kunde ist zu klein.</strong> Ob Kleinwagen, Motorrad oder Lkw: Jeder Auftrag ist uns gleich wichtig.</li>
<li><strong>Zufriedenheit vor Umsatz.</strong> Sie erfahren den Festpreis, bevor wir losfahren, und entscheiden dann in Ruhe.</li>
<li><strong>Ehrliche Auskunft.</strong> Können wir nicht schnell genug bei Ihnen sein, sagen wir Ihnen das am Telefon.</li>
</ul>
<h2>Der Inhaber</h2>
<p>%s steht seit seinem zwölften Lebensjahr hinter der Ladentheke. Aus dieser Zeit stammt sein wichtigster Grundsatz: Erst kommt der Kunde, dann das Geschäft.</p>
<h2>Versicherung und Kulanz</h2>
<p>Manche Versicherer helfen langjährigen Kunden bei einer Falschbetankung aus Kulanz. Sprechen Sie uns am Telefon darauf an, wir erklären Ihnen, wie Sie vorgehen. Mehr dazu: <a href="/versicherung/">Zahlt die Versicherung?</a></p>
<p>Mehr dazu: <a href="/einsaetze/">Unsere Einsätze</a> · <a href="/einsatzgebiet/">Einsatzgebiet</a> · <a href="/kosten/">Kosten</a> · <a href="/falsch-getankt/">Was Sie jetzt tun sollten</a></p>
""" % E(cfg["owner"])))

    import orte
    cards = []
    for slug, name, base, zeit, teile, nachbarn, bahn, (bh, bt) in orte.ORTE:
        cards.append('<li><a href="/einsatzgebiet/%s/"><strong>%s</strong><span>%s</span></a></li>' % (slug, E(name), E("Auch " + nachbarn)))
        P.append(dict(key="west", ort=True, slug="einsatzgebiet/" + slug, short=name,
            h1="Falsch getankt in " + name,
            title="Falsch getankt in %s? Tank abpumpen vor Ort, 24/7 | {brand}" % name,
            desc="Falsch getankt in %s: Motor aus lassen und anrufen. Wir pumpen den Tank direkt vor Ort ab, rund um die Uhr unter %s. Festpreis vorab." % (name, W),
            lead="Sie stehen in %s mit dem falschen Kraftstoff im Tank? Lassen Sie den Motor aus und rufen Sie an. Wir kommen zur Tankstelle, auf den Parkplatz oder vor Ihre Haustür." % name,
            calls=["west"], service_area=[x.strip() for x in nachbarn.replace(" und ", ", ").split(",") if x.strip()][:6],
            body=first + """
<h2>Wo wir in %s helfen</h2>
<p>Wir kommen nach %s. Auch in der Umgebung sind wir im Einsatz: %s.</p>%s
<h2>%s</h2>
<p>%s</p>
<h2>Wie schnell wir da sind</h2>
<p>Unsere Einsatzfahrzeuge sind in Köln, Haan und Würselen stationiert und oft schon unterwegs. Für diesen Ort ist der Standort %s am nächsten. Unsere Zentrale sieht per GPS, welches Fahrzeug gerade am besten liegt, und schickt genau dieses los. So sind wir %s bei Ihnen, je nach Verkehr und Auftragslage. Die Ankunftszeit und den Festpreis nennen wir Ihnen am Telefon, bevor wir losfahren.</p>
<h2>Auf der Autobahn</h2>
<p>Rund um %s verlaufen %s. Sind Sie nach dem Tanken schon losgefahren: an der nächsten sicheren Stelle anhalten, Motor aus, Warnblinker an, Warnweste anziehen und hinter die Schutzplanke gehen. Steht das Fahrzeug gefährlich, rufen Sie die Polizei unter 110. Auf Rastplätzen, Autohöfen und an Tankstellen pumpen wir direkt vor Ort ab.</p>
""" % (E(name), E(teile), E(nachbarn), ("\n<h2>Städte und Gemeinden im Umkreis</h2>\n<p>Wir fahren auch diese Orte an: %s. Ihr Ort steht nicht dabei? Rufen Sie an, wir sagen Ihnen sofort, ob wir kommen können.</p>" % E(orte.UMLAND[slug]) if slug in orte.UMLAND else ""), E(bh), E(bt), E(base), orte.ZEIT[zeit], E(name), E(bahn)) + steps + """
<p>Mehr dazu: <a href="/falsch-getankt/">Was Sie jetzt tun sollten</a> · <a href="/kosten/">Kosten</a> · <a href="/einsatzgebiet/">Alle Orte im Einsatzgebiet</a></p>
"""))

    P.append(dict(slug="einsatzgebiet", short="Einsatzgebiet",
        title="Einsatzgebiet: Köln, Würselen und NRW | {brand}",
        desc="Standort Köln: Abpumpen bei Falschbetankung in Köln, Würselen und ganz NRW, rund um die Uhr unter %s. Partnerteams in Rhein-Main und Bayern." % W,
        h1="Unser Einsatzgebiet",
        lead="Unser Standort ist Köln. Wir sind in Köln, in Würselen und in ganz Nordrhein-Westfalen im Einsatz. Für Frankfurt und Rhein-Main sowie für Bayern gibt es Partnerteams mit eigener Nummer.",
        body="""<ul class="pg-cards">
<li><a href="/einsatzgebiet/koeln/"><strong>Köln</strong><span>Alle Stadtbezirke und das Umland, zum Beispiel Leverkusen, Bergisch Gladbach und Bonn</span></a></li>
<li><a href="/einsatzgebiet/wuerselen/"><strong>Würselen</strong><span>Würselen, Aachen und die Nachbarorte der StädteRegion Aachen</span></a></li>
</ul>
<h2>Weitere Orte rund um Köln, Haan und Würselen</h2>
<p>Unsere Einsatzfahrzeuge sind in Köln, Haan und Würselen stationiert. Die Zentrale verfolgt alle Fahrzeuge per GPS und schickt das los, das gerade am nächsten ist. Die meisten Orte erreichen wir so in einer halben bis einer Stunde, je nach Verkehr und Auftragslage.</p>
<ul class="pg-cards">
""" + "\n".join(cards) + """
</ul>
<h2>Ganz Nordrhein-Westfalen</h2>
<p>Auch in Düsseldorf, Dortmund, Essen, Duisburg, Bochum, Wuppertal, Gelsenkirchen, Mönchengladbach, Krefeld, Solingen und den Orten dazwischen sind wir für Sie da.</p>
<h2>Partnerteams in Rhein-Main und Bayern</h2>
<p>Frankfurt und Rhein-Main: %s, zum Beispiel für Frankfurt am Main, Offenbach, Darmstadt, Wiesbaden, Mainz und Hanau.</p>
<p>Bayern: %s, zum Beispiel für München, Nürnberg, Augsburg, Regensburg und Würzburg.</p>
<p>Sie stehen in einem anderen Bundesland? Rufen Sie die Nummer für Köln und NRW an, wir sagen Ihnen sofort, ob wir kommen können.</p>
""" % (E(R), E(B))))
    P += einsatz_pages()
    return P


# Einsatzberichte (Blog): neuester Eintrag zuerst. Kennzeichen von Kundenfahrzeugen im Video immer unkenntlich machen.
EINSAETZE = [
    dict(slug="2026-12-14-koeln", datum="14. Dezember 2026", iso="2026-12-14", ort="Köln",
         short="Einsatz in Köln am 14.12.2026",
         titel="Falsch getankt in Köln: um 8:45 Uhr angerufen, um 10:30 Uhr erledigt",
         teaser="Unser erster Kunde, der uns im Internet gefunden hat: Anruf am Morgen, Tank vor Ort abgepumpt, Kunde zufrieden weitergefahren.",
         video="2026-12-14-koeln",
         text="""<p>Am Montagmorgen um 8:45 Uhr klingelte das Telefon: Ein Autofahrer aus Köln hatte falsch getankt und uns im Internet gefunden. Für uns ein besonderer Einsatz, denn er ist der erste Kunde, der über unsere Website zu uns kam.</p>
<h2>So lief der Einsatz</h2>
<ul>
<li><strong>8:45 Uhr:</strong> Anruf in der Zentrale. Wir haben den Einsatz sofort organisiert und unser Team losgeschickt.</li>
<li><strong>Vor Ort:</strong> İhsan Gerçek, unser Partner, hat den Tank direkt auf dem Parkplatz abgepumpt. Der Wagen musste nicht abgeschleppt werden.</li>
<li><strong>Gegen 10:30 Uhr:</strong> Alles erledigt, als das Video entstand. Der Kunde konnte zufrieden weiterfahren.</li>
</ul>
<p>Das Kennzeichen des Kunden ist im Video unkenntlich gemacht.</p>
<h2>Ihnen ist das auch passiert?</h2>
<p>Motor aus lassen, nicht starten und anrufen. Alle Schritte: <a href="/falsch-getankt/">Falsch getankt: was tun?</a> · <a href="/kosten/">Kosten</a> · <a href="/einsatzgebiet/koeln/">Einsatzgebiet Köln</a></p>
"""),
]


def einsatz_pages():
    P = []
    cards = []
    for e in EINSAETZE:
        cards.append('<li><a href="/einsaetze/%s/"><strong>%s</strong><span>%s · %s</span></a></li>' % (e["slug"], E(e["titel"]), E(e["datum"]), E(e["teaser"])))
        vid = ('<figure class="pg-vid"><video controls playsinline preload="metadata" poster="/einsaetze/media/%s.jpg" width="720" height="1280">'
               '<source src="/einsaetze/media/%s.mp4" type="video/mp4"></video><figcaption>Video vom Einsatz in %s, %s</figcaption></figure>'
               % (e["video"], e["video"], E(e["ort"]), E(e["datum"])))
        P.append(dict(slug="einsaetze/" + e["slug"], short=e["short"], hide=True, article=e,
            title=e["titel"] + " | {brand}", desc=e["teaser"], h1=e["titel"],
            lead="%s · %s" % (e["datum"], e["teaser"]), body=vid + e["text"] + '<p><a href="/einsaetze/">Alle Einsätze ansehen</a></p>'))
    P.insert(0, dict(slug="einsaetze", short="Unsere Einsätze",
        title="Unsere Einsätze: echte Hilfe bei Falschbetankung | {brand}",
        desc="Einsatzberichte mit Video: So helfen wir Autofahrern, die falsch getankt haben, direkt vor Ort in Köln, Würselen und ganz NRW.",
        h1="Unsere Einsätze",
        lead="Hier zeigen wir, was wir jeden Tag erleben: echte Einsätze, echte Kunden. Kennzeichen machen wir unkenntlich.",
        body='<ul class="pg-cards">\n' + "\n".join(cards) + "\n</ul>"))
    return P


CSS = """
.pg{max-width:760px;margin:0 auto;padding:0 20px 120px;font:400 1.0625rem/1.6 var(--font-body);color:var(--ink)}
body{margin:0;background:var(--paper);font-family:var(--font-body);color:var(--ink);-webkit-text-size-adjust:100%}
.pg-top{background:linear-gradient(155deg,var(--sign-hi),var(--sign-lo));color:#fff}
.pg-top-in{max-width:760px;margin:0 auto;padding:14px 20px;display:flex;align-items:center;justify-content:space-between;gap:12px}
.pg-brand{color:#fff;text-decoration:none;font:800 1.25rem/1 var(--font-display);letter-spacing:.01em}
.pg-brand b{color:var(--signal)}
.pg-home{color:#fff;font-size:.9375rem}
.pg-crumbs{font-size:.875rem;color:var(--muted);margin:18px 0 0}
.pg-crumbs a{color:var(--muted)}
.pg h1{font:800 clamp(2rem,6vw,2.75rem)/1.05 var(--font-display);margin:10px 0 12px;letter-spacing:-.005em}
.pg h2{font:800 1.5rem/1.15 var(--font-display);margin:34px 0 10px}
.pg .lead{font-size:1.1875rem;color:var(--muted);margin:0 0 20px}
.pg a{color:var(--link)}
.pg li{margin:6px 0}
.pg-alert{background:var(--surface);border-inline-start:6px solid var(--signal);border-radius:var(--r-s);padding:14px 16px;margin:22px 0;box-shadow:var(--shadow-card)}
.pg-calls{display:grid;gap:10px;margin:18px 0 6px}
.pg-call{display:grid;grid-template-columns:1fr auto;grid-template-areas:"n l" "w l";column-gap:12px;align-items:center;min-height:64px;padding:10px 16px;border-radius:var(--r-btn);
  background:linear-gradient(180deg,var(--signal-hi),var(--signal-lo));color:var(--on-signal)!important;text-decoration:none;box-shadow:var(--shadow-card)}
.pg-call-l{grid-area:l;white-space:nowrap;font-weight:800;font-size:.9375rem;padding:6px 10px;border-radius:999px;background:rgba(0,0,0,.12)}
.pg-call-n{grid-area:n;font:800 1.5rem/1.1 var(--font-display);direction:ltr;white-space:nowrap}
.pg-call-w{grid-area:w;font-size:.875rem;font-weight:600}
.pg-cards{list-style:none;padding:0;display:grid;gap:10px}
.pg-cards a{display:grid;gap:2px;padding:14px 16px;border-radius:var(--r-s);background:var(--surface);border:1px solid var(--line);text-decoration:none;color:var(--ink)}
.pg-cards span{color:var(--muted);font-size:.9375rem}
.pg-prices{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:10px 0}
.pg-prices div{background:var(--surface);border:1px solid var(--line);border-radius:var(--r-s);padding:14px 16px;display:grid}
.pg-prices strong{font:800 2rem/1.1 var(--font-display)}
.pg-prices small{color:var(--muted)}
.pg-more{margin-top:40px;padding-top:20px;border-top:1px solid var(--line)}
.pg-more ul{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:8px 16px}
.pg-foot{background:linear-gradient(180deg,var(--foot-a),var(--foot-b));color:#fff;font-size:.9375rem}
.pg-foot .pg-top-in{flex-wrap:wrap}
.pg-foot a{color:#fff}
.pg-sticky{position:fixed;inset-inline:0;bottom:0;padding:10px 14px calc(10px + env(safe-area-inset-bottom));background:var(--surface);box-shadow:0 -8px 24px -12px rgba(0,0,0,.35);display:flex;justify-content:center}
.pg-sticky a{flex:1;max-width:520px;text-align:center;min-height:52px;display:flex;align-items:center;justify-content:center;border-radius:var(--r-btn);
  background:var(--signal);color:var(--on-signal);font-weight:800;text-decoration:none}
.pg-vid{margin:20px auto;max-width:420px}.pg-vid video{width:100%;height:auto;border-radius:var(--r-s);background:#000;display:block;box-shadow:var(--shadow-card)}.pg-vid figcaption{font-size:.875rem;color:var(--muted);margin-top:6px;text-align:center}
a:focus-visible{outline:3px solid var(--focus);outline-offset:3px}
@media (min-width:700px){.pg-calls{grid-template-columns:repeat(auto-fit,minmax(220px,1fr))}.pg-call{grid-template-columns:1fr;grid-template-areas:"l" "n" "w";row-gap:4px;padding:14px 16px}.pg-call-l{justify-self:start}.pg-sticky{display:none}.pg{padding-bottom:60px}}
"""


def render(cfg, p, base_css, theme, url, canon_base, display, brand_html, all_pages, tc=("#FFFFFF", "#000000")):
    path = "/%s/" % p["slug"]
    title = p["title"].format(brand=display)
    canon = canon_base + p["slug"] + "/"
    crumbs = [("Startseite", "/")]
    ld_crumbs = [{"@type": "ListItem", "position": 1, "name": "Startseite", "item": canon_base}]
    if p["slug"].startswith("einsatzgebiet/"):
        crumbs.append(("Einsatzgebiet", "/einsatzgebiet/"))
        ld_crumbs.append({"@type": "ListItem", "position": 2, "name": "Einsatzgebiet", "item": canon_base + "einsatzgebiet/"})
    if p["slug"].startswith("einsaetze/"):
        crumbs.append(("Unsere Einsätze", "/einsaetze/"))
        ld_crumbs.append({"@type": "ListItem", "position": 2, "name": "Unsere Einsätze", "item": canon_base + "einsaetze/"})
    ld_crumbs.append({"@type": "ListItem", "position": len(ld_crumbs) + 1, "name": p["short"], "item": canon})
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": ld_crumbs}]
    if p.get("service_area"):
        r = cfg["regions"][p["key"]]
        ld.append({"@context": "https://schema.org", "@type": "Service", "serviceType": "Abpumpen bei Falschbetankung",
                   "name": p["h1"], "url": canon, "areaServed": p["service_area"],
                   "provider": {"@type": "AutomotiveBusiness", "name": display, "url": canon_base, "telephone": r["tel"]},
                   "availableChannel": {"@type": "ServiceChannel", "servicePhone": {"@type": "ContactPoint", "telephone": r["tel"], "contactType": "emergency"}}})
    elif p.get("article"):
        a = p["article"]
        ld.append({"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["titel"], "datePublished": a["iso"], "url": canon,
                   "inLanguage": "de", "image": canon_base + "einsaetze/media/%s.jpg" % a["video"],
                   "author": {"@type": "Organization", "name": display, "url": canon_base},
                   "publisher": {"@type": "Organization", "name": display, "url": canon_base}})
        ld.append({"@context": "https://schema.org", "@type": "VideoObject", "name": a["titel"], "description": a["teaser"],
                   "uploadDate": a["iso"], "thumbnailUrl": canon_base + "einsaetze/media/%s.jpg" % a["video"],
                   "contentUrl": canon_base + "einsaetze/media/%s.mp4" % a["video"]})
    else:
        ld.append({"@context": "https://schema.org", "@type": "WebPage", "name": p["h1"], "url": canon, "inLanguage": "de",
                   "publisher": {"@type": "Organization", "name": display, "url": canon_base}})
    crumb_html = " › ".join('<a href="%s">%s</a>' % (h, E(n)) for n, h in crumbs) + " › " + E(p["short"])
    more = "".join('<li><a href="/%s/">%s</a></li>' % (q["slug"], E(q["short"])) for q in all_pages if q["slug"] != p["slug"] and not q.get("ort") and not q.get("hide"))
    sticky_tel = cfg["regions"][p["calls"][0]]["tel"] if p.get("calls") else cfg["regions"]["west"]["tel"]
    sticky_num = cfg["regions"][p["calls"][0]]["num"] if p.get("calls") else cfg["regions"]["west"]["num"]
    sticky_lbl = "Jetzt anrufen: %s" % sticky_num if p.get("calls") else "Anrufen (Köln und NRW): %s" % sticky_num
    return """<!DOCTYPE html>
<html lang="de" data-theme="%(theme)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="robots" content="index, follow">
<link rel="canonical" href="%(canon)s">
<meta name="format-detection" content="telephone=no">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="%(tc_light)s">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="%(tc_dark)s">
<meta property="og:type" content="article">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="%(display)s">
<meta property="og:title" content="%(h1)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(own)s">
<meta property="og:image" content="%(url)sbrand/%(theme)s/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/png">
<meta property="og:image:alt" content="%(display)s: Falsch getankt? Motor aus lassen.">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/brand/%(theme)s/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="96x96" href="/brand/%(theme)s/icon-96.png">
<link rel="icon" type="image/svg+xml" href="/brand/%(theme)s/icon.svg">
<link rel="apple-touch-icon" href="/brand/%(theme)s/icon-180.png">
<link rel="preload" href="/fonts/ssc-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>%(css)s</style>
<script>(function(d){if(!window.fetch||!/^https?:$/.test(location.protocol))return;fetch('/theme.txt',{cache:'no-store'}).then(function(r){return r.ok?r.text():''}).then(function(t){t=t.trim();if(/^[a-z]+$/.test(t)&&t!==d.getAttribute('data-theme')){d.setAttribute('data-theme',t);[].forEach.call(document.querySelectorAll('link[rel~=icon],link[rel=apple-touch-icon]'),function(l){l.href=l.getAttribute('href').replace(/brand\\/[a-z]+\\//,'brand/'+t+'/')})}}).catch(function(){})})(document.documentElement);</script>
<script type="application/ld+json">%(ld)s</script>
</head>
<body>
<header class="pg-top"><div class="pg-top-in"><a class="pg-brand" href="/">%(brand_html)s</a><a class="pg-home" href="/">Zur Startseite</a></div></header>
<main class="pg">
<p class="pg-crumbs">%(crumbs)s</p>
<h1>%(h1)s</h1>
<p class="lead">%(lead)s</p>
%(calls)s
%(body)s
<nav class="pg-more" aria-label="Weitere Seiten"><h2>Weitere Themen</h2><ul>%(more)s</ul></nav>
</main>
<footer class="pg-foot"><div class="pg-top-in"><span>%(display)s · %(company)s</span><span><a href="/#impressum">Impressum</a> · <a href="/#datenschutz">Datenschutz</a></span></div></footer>
<div class="pg-sticky"><a href="tel:%(stel)s">%(slbl)s</a></div>
</body>
</html>
""" % dict(theme=theme, title=E(title), desc=E(p["desc"]), canon=canon, display=E(display), h1=E(p["h1"]), url=url,
           own=url + p["slug"] + "/", tc_light=tc[0], tc_dark=tc[1],
           css=base_css + CSS, ld=json.dumps(ld, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"),
           brand_html=brand_html, crumbs=crumb_html, lead=E(p["lead"]), calls=call_box(cfg, p.get("calls")), body=p["body"],
           more=more, company=E(cfg["company"]), stel=sticky_tel, slbl=E(sticky_lbl))
