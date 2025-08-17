# Bestellmanager Backend

Dieses Repository enthält ein einfaches **FastAPI**‑Backend für deinen
Bestellmanager. Es stellt grundlegende API‑Endpunkte zur Verfügung, mit
denen Aufträge abgerufen, der Status aktualisiert und Materialbedarf gemeldet
werden kann. Eine spätere Erweiterung für den automatischen Import von
Bestellungen aus **Etsy** und **WooCommerce** ist vorbereitet.

## Ordnerstruktur

```
bestellmanager_backend/
├── main.py            # FastAPI‑Anwendung mit den API‑Endpunkten
├── requirements.txt   # Abhängigkeiten für die Installation mit pip
└── README.md          # Diese Datei
```

## Installation & Start

1. Wechsle in das Verzeichnis `bestellmanager_backend`:

   ```bash
   cd bestellmanager_backend
   ```

2. Installiere die Abhängigkeiten in einer virtuellen Umgebung:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. Starte den Entwicklungsserver:

   ```bash
   uvicorn main:app --reload
   ```

   Der Server läuft nun unter <http://localhost:8000>. Die OpenAPI‑Dokumentation
   ist unter <http://localhost:8000/docs> erreichbar.

## API‑Endpunkte

### GET `/api/auftraege`

Gibt eine Liste aller bekannten Aufträge zurück. In dieser einfachen Version
werden die Aufträge im Arbeitsspeicher gehalten.

### POST `/api/auftrag/{auftrag_id}/status`

Aktualisiert den Status eines Auftrags. Als Parameter wird die neue
Status‑Zeichenkette übergeben (z. B. `"in arbeit"` oder `"versendet"`).

Beispielanfrage (JSON‑Body):

```json
{
  "status": "versendet"
}
```

### POST `/api/materialbedarf`

Erfasst eine Materialbedarfsanfrage eines Schreiners. Die Anfrage enthält
`auftrag_id`, `material`, `menge` und optional `bemerkung`. Die Meldungen
werden lediglich in einer Liste gespeichert. In einer zukünftigen Version
könnten sie per E‑Mail oder Benachrichtigung an dich weitergeleitet werden.

### POST `/api/auftraege/import`

Platzhalter zum Importieren neuer Aufträge. Die Funktionen `fetch_orders_from_etsy`
und `fetch_orders_from_woocommerce` sind derzeit **leer**, können aber später
implementiert werden, um Daten von den jeweiligen Plattformen abzurufen.

## Deployment auf Railway

Um diese Anwendung auf Railway zu deployen, kannst du sie in ein GitHub‑Repo
einchecken und dann über die Railway‑UI den Dienst aus dem Repository
deployen. Füge eine **`Procfile`** hinzu, damit Railway weiß, wie der
Dienst zu starten ist:

```Procfile
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

**Hinweis:** Für die Anbindung an Etsy und WooCommerce benötigst du API‑Schlüssel.
Diese sollten in Railway als *Environment Variables* hinterlegt werden. Die
Funktionen `fetch_orders_from_etsy` und `fetch_orders_from_woocommerce`
sollten so erweitert werden, dass sie diese Schlüssel verwenden und die
Plattformen periodisch abfragen.

## Weiterentwicklung

* Integration einer Datenbank (z. B. PostgreSQL) zur dauerhaften Speicherung
  der Aufträge und Materialbedarfe.
* Automatischer Import von Bestellungen über die Etsy‑ und WooCommerce‑API.
* Benutzer‑ und Rollenverwaltung (Admin, Schreiner) mit Authentifizierung.
* Frontend‑Anbindung zur Anzeige und Bearbeitung der Daten.

Viel Erfolg beim Ausbau deiner automatisierten Bestellverwaltung!