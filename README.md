# Vorsten van Catan (2 spelers) – Digitale versie

Dit project bouwt een digitale, interactieve versie van **Vorsten van Catan voor 2 spelers** met focus op:

- **Hotseat** (single device play)
- **Spelen tegen AI** met 3 moeilijkheidsgraden
- Een ervaring die zo dicht mogelijk aanleunt bij het fysieke kaartspel

> “Het echte kaartspel… maar dan zonder kaarten die van tafel vallen en discussies over regels.”

## Doel

Een robuuste game-implementatie met duidelijke regels, consistente kaartinteracties en een leesbare UI die op desktop/tablet goed werkt.

## Kern van de game

Elke speler bouwt zijn/haar eigen vorstendom uit met:

- Regio’s (grondstoffen)
- Nederzettingen en steden
- Gebouwen en units

**Winconditie:** eerste speler met **7 overwinningspunten**.

## Core gameplay loop per beurt

1. **Dobbelstenen en event**
   - 1 productiedobbelsteen (1–6)
   - 1 eventkaart uit event deck
2. **Productie**
   - Regio’s met het juiste nummer produceren
   - Opslaglimiet per regio: 0–3 grondstoffen
   - Modifiers via gebouwen/kaarten (bv. Marketplace)
3. **Actiefase (onbeperkt combinaties)**
   - Bouwen: weg, nederzetting, stad, regio
   - Kaarten spelen: gebouwen, units, actiekaarten
   - Handelen: 3:1 trade, goud→resource, trade kaarten
   - Interactie: events en effecten op tegenstander
4. **Hand management**
   - Aanvullen tot handlimiet of afleggen
5. **Optionele kaartwissel**
   - Random swap met stack
   - Gerichte swap (met kost)

## Kaartsysteem

**Types:**

- Gebouwen (progress, commerce, VP)
- Units (ridders, schepen, helden)
- Actiekaarten

**Voorbeeldkaarten voor MVP:**

- Abbey
- Marketplace
- Parish Hall
- Pirate Ship
- Merchant Caravan
- Brigitta

Deckstructuur:

- 4 draw stacks
- 1 discard pile

## Bordstructuur

Per speler:

- 6 startregio’s
- Uitbreiding via nieuwe regio’s
- Settlement → stad upgrades
- Building-site limieten afhankelijk van settlements/steden

## Events (voorbeeldset)

- Year of Plenty
- Invention
- Feud
- Traveling Merchant
- Trade Ships Race
- Yule

## AI systeem

1. **Easy:** random gedrag, geen lange-termijnstrategie
2. **Medium:** prioriteiten (stad > nederzetting > kaarten)
3. **Hard:** optimalisatie op VP/progress, trade om blokkades te vermijden

Toekomst: multi-turn planning + counterplay.

## Technische richting

- **Taal:** Python
- **Engine/UI nu:** Streamlit prototype voor ontwerpvalidatie
- **Doel-engine:** Pygame voor volledige spelervaring
- **Architectuur:** modulaire game logic (Game, Player, Cards, Events, AI)

## MVP scope

### Must-have

- Volledige basisregels
- Alle basiskaarten correct geïmplementeerd
- Stabiele AI (3 levels)
- Duidelijke desktop/tablet UI

### Nice-to-have

- Animaties
- Drag & drop
- Tutorial mode
- Undo-knop

## Post-MVP roadmap

- Online multiplayer
- Expansions (Age of Gold, Age of Turmoil, ...)
- Mobile (iOS/Android)
- Matchmaking + ranking

## Kritische aandachtspunten

- Veel edge cases door kaartcomplexiteit
- Kaartinteracties moeten uitbreidbaar en consistent zijn
- UI moet informatief blijven zonder overload

## Lokaal draaien

1. Installeer dependencies:

```bash
pip install -r requirements.txt
```

2. Start de app:

```bash
streamlit run streamlit_app.py
```
