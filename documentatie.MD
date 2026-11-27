# Opdracht TI1: Hardware toepassen

**soort van snake game op een Raspberry Pi Pico W**

| |                    |
|---|--------------------|
| Naam | Richy Gomez        |
| Studentnummer | 1920590            |
| Cursus | TICT-V1SE1-24      |

## Inhoud

1. [Wat moet ik maken?](#1-wat-moet-ik-maken)
2. [Benodigde componenten](#2-benodigde-componenten)
3. [Aansluiten](#3-aansluiten)
4. [Reflectie](#4-reflectie)
5. [Bronnen](#5-bronnen)

---

## 1. Wat moet ik maken?

Ik maak een simpele versie van Snake.
Het spelletje dat we gaan maken is een eenvoudigere versie van Snake en moet aan de volgende eisen voldoen:

- De 'speler' is een enkele pixel op het scherm.
- Elke keer als je op een van de knoppen van de keypad drukt beweegt de speler steeds één pixel in de aangegeven richting
- Er is ook een andere pixel actief op het scherm (voedsel) - deze moet je 'opeten' (verdwijnt nadat je deze hebt aangeraakt)
- Als je deze pakt gaat één LEDje branden
- Dit herhaalt zich totdat je 5 stukken voedsel hebt opgegeten en er dus 5 LEDs aan staan, daarna is het spel afgelopen
- Ik hoef niet langer te worden, niet automatisch te bewegen en niet door muren heen te kunnen. Bij een muur stop ik gewoon.

Regels waar je geen rekening mee hoeft te houden (die wel in de originele Snake zitten):

- Je hoeft niet langer te worden na het eten van voedsel
- Je hoeft niet automatisch te bewegen
- Je hoeft niet 'door' muren te kunnen bewegen - simpelweg stoppen met bewegen als je de muur raakt is voldoende
- Mijn oplossing voor de vragen uit de opdracht:

| Vraag | Mijn antwoord |
|---|---|
| Hoe zie ik het verschil tussen speler en voedsel? | Allebei zijn het 1 pixel. De speler beweegt en het voedsel staat stil. Na het pakken springt het voedsel naar een vaste nieuwe plek. |
| Hoe begint het spel? | Het spel begint meteen. De speler start in het midden (3,3) en het voedsel staat op (5,5). |
| Hoe eindigt het spel? | Bij 5 voedsel branden alle 5 LEDs en knippert het scherm. Met een druk op een knop begin ik opnieuw. |
---

## 2. Benodigde componenten

Voor dit project heb ik deze onderdelen nodig. Ze zitten in de onderdelenkit van de les
([Les 1](resources/presentaties/Les%201%20-%20Wat%20is%20Technische%20Informatica_25.pptx)).

| Onderdeel | Foto | Waarvoor? |
|---|---|---|
| Raspberry Pi Pico WH | <img src="resources/componenten/pico.jpeg" width="150"> | Dit is de microcontroller. Hierop draait mijn code. |
| LED Matrix 8x8 met MAX7219 | <img src="resources/componenten/LED_matrix.jpeg" width="150"> | Het scherm van het spel. |
| Keypad (Keyestudio AD KEY) | <img src="resources/componenten/keypad.jpeg" width="150"> | Hiermee bestuur ik de speler. |
| 5 LEDs | <img src="resources/componenten/5_LEDs.jpeg" width="150"> | Laten de score zien. |
| 5 weerstanden van 1 kΩ | <img src="resources/componenten/weerstanden.jpeg" width="150"> | Beschermen de LEDs. |
| Breadboard | <img src="resources/componenten/breadboard.jpeg" width="150"> | Hierop bouw ik de schakeling zonder te solderen. |
| Jumper draadjes | <img src="resources/componenten/jumperwires.jpeg" width="150"> | Verbinden alles met elkaar. |
| USB-kabel (USB-A naar micro-USB) | <img src="resources/componenten/USB_A_naar_micro_USB.jpeg" width="150"> | Voor stroom en om de code op de Pico te zetten. |

Bron: onderdelenlijst en plaatjes in
[Les 1](resources/presentaties/Les%201%20-%20Wat%20is%20Technische%20Informatica_25.pptx).
Mijn eigen foto's staan in de map [`resources/componenten`](resources/componenten).

---
## 3. Aansluiten

### LED matrix

| LED matrix | Pico | Resultaat |
|---|---|---|
| VCC | VBUS (5V) | <img src="resources/componenten/matrix_test.jpeg" width="150"> |
| GND | GND | |
| DIN | GPIO3 | |
| CS | GPIO5 | |
| CLK | GPIO2 | |

Bron: [Les 4](resources/presentaties/Les%204%20-%20Seri%C3%ABel_25.pptx)

### Keypad

| Keypad | Pico | Resultaat |
|---|---|---|
| VCC | 3V3 | <img src="resources/componenten/keypad_test.jpeg" width="150"> |
| GND | GND | |
| OUT | GPIO26 | |

GPIO26 kan analoog lezen (ADC). Dat heb ik nodig voor het keypad.

Bron: [Les 3](resources/presentaties/Les%203%20-%20Elektronica_25.pptx)

### LEDs

| LEDs | Pico | Resultaat |
|---|---|---|
| LED 1 | GPIO10 | <img src="resources/componenten/LED_TEST.jpeg" width="150"> |
| LED 2 | GPIO11 | |
| LED 3 | GPIO12 | |
| LED 4 | GPIO13 | |
| LED 5 | GPIO14 | |

De LEDs zitten op GPIO10 t/m GPIO14. Bij elke LED zit een weerstand van 1 kΩ.

Waarom een weerstand? Anders gaat er te veel stroom door de LED en gaat hij kapot.
Speaking from experience.


Bron: [Les 3](resources/presentaties/Les%203%20-%20Elektronica_25.pptx)

---
## 4. Reflectie

*Het opbouwen van de hardware ging best soepel dus dat was fijn. Ik had geen echte problemen met aansluiten. Alleen was een van mijn vijf Led lightjes stuk. Ik was eerst in de war waarom het lampje niet ging branden. Maar toen ik 2 punten had en het tweede lampje ging branden en bij 3 punten de andere lampjes ook, trok ik de conclusie dat de eerste LED gewoon stuk was. Verder geen probleem, de rest werkte prima.*

*Aan het begin hielp mijn klasgenoot Louise mij erg veel met het onderscheiden van het voedsel. Hij liet me zien hoe hij het had gedaan, want hij was iets langer bezig dan ik met deze opdracht. Dat was erg fijn.*

---
## 5. Bronnen

Alle presentaties staan in de map [`resources/presentaties`](resources/presentaties).

| Les | Gebruikt voor |
|---|---|
| [Les 1 – Wat is Technische Informatica](resources/presentaties/Les%201%20-%20Wat%20is%20Technische%20Informatica_25.pptx) | Onderdelenkit, Pico W |
| [Les 2 – GPIO](resources/presentaties/Les%202%20-%20GPIO_25.pptx) | LEDs aansturen, functies |
| [Les 3 – Elektronica](resources/presentaties/Les%203%20-%20Elektronica_25.pptx) | ADC, keypad, weerstand uitrekenen |
| [Les 4 – Seriële communicatie](resources/presentaties/Les%204%20-%20Seri%C3%ABel_25.pptx) | LED matrix aansluiten en gebruiken |
| [Les 5 – Communicatieprotocollen](resources/presentaties/Les%205%20-%20Communicatieprotocollen.pptx) | Tijd bijhouden met `ticks_diff` (adc_x demo) |
| Voorbeeldcode van Canvas | `max7219` library voor de LED matrix |