"""Take one snapshot of live departure boards and save it as a CSV file.

Each run calls the Irish Rail API once per station and writes every train
row it sees, plus the time we asked. Run it every 15 minutes and the files
build up into a history of how late each train was at each station.
"""

from __future__ import annotations

import sys
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

from ingest.stations import STATIONS

API = "http://api.irishrail.ie/realtime/realtime.asmx/getStationDataByCodeXML"
NS = {"ir": "http://api.irishrail.ie/realtime/"}

# The API field names, in the order we keep them.
FIELDS = [
    "Traincode", "Stationcode", "Traindate", "Origin", "Destination",
    "Origintime", "Destinationtime", "Status", "Lastlocation", "Duein",
    "Late", "Exparrival", "Expdepart", "Scharrival", "Schdepart",
    "Direction", "Traintype", "Locationtype",
]

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"


def parse_station_xml(xml_text: str) -> list[dict]:
    """Turn the API's XML into a list of plain dicts, one per train."""
    root = ET.fromstring(xml_text)
    rows = []
    for item in root.findall("ir:objStationData", NS):
        row = {}
        for field in FIELDS:
            node = item.find(f"ir:{field}", NS)
            row[field] = node.text.strip() if node is not None and node.text else None
        rows.append(row)
    return rows


def fetch_station(code: str, session: requests.Session, retries: int = 3) -> list[dict]:
    """Get one station's board. Retries a few times because the API is slow at peak."""
    for attempt in range(1, retries + 1):
        try:
            resp = session.get(API, params={"StationCode": code}, timeout=20)
            resp.raise_for_status()
            return parse_station_xml(resp.text)
        except (requests.RequestException, ET.ParseError) as err:
            if attempt == retries:
                print(f"[skip] {code}: {err}", file=sys.stderr)
                return []
            time.sleep(2 * attempt)
    return []


def collect(now: datetime | None = None) -> pd.DataFrame:
    """Snapshot every station and return one table."""
    now = now or datetime.now(timezone.utc)
    rows = []
    with requests.Session() as session:
        for code in STATIONS:
            for row in fetch_station(code, session):
                row["snapshot_utc"] = now.isoformat(timespec="seconds")
                rows.append(row)
    return pd.DataFrame(rows, columns=["snapshot_utc", *FIELDS])


def save(df: pd.DataFrame, now: datetime) -> Path:
    """Write the snapshot to data/raw/YYYY-MM-DD/HHMM.csv (UTC)."""
    folder = RAW_DIR / now.strftime("%Y-%m-%d")
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{now.strftime('%H%M')}.csv"
    df.to_csv(path, index=False)
    return path


def snapshot_once() -> bool:
    now = datetime.now(timezone.utc)
    df = collect(now)
    if df.empty:
        print("No data returned from any station.", file=sys.stderr)
        return False
    path = save(df, now)
    print(f"Saved {len(df)} rows from {df['Stationcode'].nunique()} stations to {path}")
    return True


def main(argv: list[str] | None = None) -> int:
    """Take one snapshot, or several spaced out: `collect.py 4 15` = 4 snapshots, 15 min apart."""
    argv = sys.argv[1:] if argv is None else argv
    count = int(argv[0]) if argv else 1
    gap_min = float(argv[1]) if len(argv) > 1 else 15
    saved = 0
    for i in range(count):
        if i:
            time.sleep(gap_min * 60)
        saved += snapshot_once()
    return 0 if saved else 1


if __name__ == "__main__":
    sys.exit(main())
