"""
Bestellmanager Backend (FastAPI)

Dieses Modul definiert ein minimales Backend für die Verwaltung von Bestellungen
und Materialbedarf. Es stellt API‑Endpunkte zur Verfügung, über die die
Auftragsübersicht abgerufen, der Status einzelner Aufträge aktualisiert und
Materialbedarf gemeldet werden kann. Die Anbindung an Etsy und WooCommerce
erfolgt hier noch nicht automatisch, ist aber als Platzhalter vorgesehen
(siehe `fetch_orders_from_etsy` und `fetch_orders_from_woocommerce`).

To run this service locally:

```
pip install -r requirements.txt
uvicorn main:app --reload
```

The service will then be available at http://localhost:8000

"""

from typing import Dict, List, Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


class Auftrag(BaseModel):
    """Repräsentiert einen Auftrag in der Bestellübersicht."""

    id: int
    produkt_name: str
    masse: str
    geolt: bool
    bemerkung: Optional[str] = None
    kunde_name: str
    adresse: str
    plattform: str
    bestelldatum: str
    frist: Optional[str] = None
    schreiner: Optional[str] = None
    status: str = "offen"  # offen | in arbeit | versendet
    materialbedarf: Optional[bool] = None
    rechnung: Optional[bool] = None


class MaterialbedarfMeldung(BaseModel):
    """Repräsentiert eine Materialbedarfsanfrage eines Schreiners."""

    auftrag_id: int
    material: str
    menge: int
    bemerkung: Optional[str] = None


app = FastAPI(title="Bestellmanager Backend")

# In‑Memory‑Speicher für die Aufträge. In einer echten Anwendung würde hier eine
# persistente Datenbank (z. B. PostgreSQL) verwendet.
auftraege: Dict[int, Auftrag] = {}

# In‑Memory‑Liste zur Speicherung von Materialbedarfsanfragen
materialbedarfe: List[MaterialbedarfMeldung] = []


def fetch_orders_from_etsy() -> List[Auftrag]:
    """Platzhalter zum Abrufen von Bestellungen von Etsy via API.

    Diese Funktion soll später die Etsy‑API nutzen, um Bestelldaten
    automatisiert zu importieren. Aktuell wird eine leere Liste zurückgegeben.
    """
    # TODO: Implementiere den Abruf der Bestellungen von Etsy.
    return []


def fetch_orders_from_woocommerce() -> List[Auftrag]:
    """Platzhalter zum Abrufen von Bestellungen aus WooCommerce.

    Diese Funktion soll später die WooCommerce‑REST‑API nutzen, um
    Bestelldaten automatisiert zu importieren. Aktuell wird eine leere Liste
    zurückgegeben.
    """
    # TODO: Implementiere den Abruf der Bestellungen von WooCommerce.
    return []


@app.get("/api/auftraege", response_model=List[Auftrag])
def list_auftraege() -> List[Auftrag]:
    """Liefert eine Liste aller vorhandenen Aufträge.

    In einer produktiven Umgebung sollten hier Filtermöglichkeiten (nach
    Plattform, Zeitraum, Schreiner etc.) angeboten werden.
    """
    return list(auftraege.values())


@app.post("/api/auftrag/{auftrag_id}/status")
def update_status(auftrag_id: int, status: str) -> Dict[str, str]:
    """Aktualisiert den Status eines Auftrags.

    Args:
        auftrag_id: Die ID des zu aktualisierenden Auftrags.
        status: Der neue Status (z. B. "in arbeit", "versendet").

    Raises:
        HTTPException: Wenn der Auftrag nicht gefunden wird.
    """
    if auftrag_id not in auftraege:
        raise HTTPException(status_code=404, detail="Auftrag nicht gefunden")
    # Aktualisiere nur das Feld "status" des Auftrags
    existing = auftraege[auftrag_id]
    updated = existing.copy(update={"status": status})
    auftraege[auftrag_id] = updated
    return {"message": f"Status für Auftrag {auftrag_id} aktualisiert"}


@app.post("/api/materialbedarf")
def materialbedarf_melden(meldung: MaterialbedarfMeldung) -> Dict[str, str]:
    """Erfasst eine Materialbedarfsanfrage eines Schreiners.

    Args:
        meldung: Die Meldung, die den Auftrag, das benötigte Material und die
            Menge beschreibt.

    Returns:
        Eine Bestätigungsmeldung.
    """
    materialbedarfe.append(meldung)
    return {
        "message": (
            f"Materialbedarf für Auftrag {meldung.auftrag_id} gemeldet: "
            f"{meldung.menge}× {meldung.material}"
        )
    }


@app.post("/api/auftraege/import")
def import_auftraege() -> Dict[str, int]:
    """Importiert neue Aufträge von Etsy und WooCommerce.

    Diese Route ruft die Platzhalterfunktionen auf, um Bestelldaten von den
    externen Plattformen abzurufen, und fügt sie dem In‑Memory‑Speicher
    hinzu. Bereits vorhandene Aufträge werden anhand der ID übersprungen.
    """
    neue_auftraege = 0
    for order in fetch_orders_from_etsy() + fetch_orders_from_woocommerce():
        if order.id not in auftraege:
            auftraege[order.id] = order
            neue_auftraege += 1
    return {"importierte_auftraege": neue_auftraege}