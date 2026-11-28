"""Tests for the collector. They use a saved XML sample, so they never call the live API."""

from datetime import datetime, timezone

from ingest.collect import FIELDS, parse_station_xml, save

SAMPLE = """<?xml version="1.0" encoding="utf-8"?>
<ArrayOfObjStationData xmlns="http://api.irishrail.ie/realtime/">
  <objStationData>
    <Traincode>E961 </Traincode>
    <Stationcode>CNLLY</Stationcode>
    <Traindate>28 Nov 2026</Traindate>
    <Origin>Grand Canal Dock</Origin>
    <Destination>Howth</Destination>
    <Status>En Route</Status>
    <Late>-2</Late>
    <Scharrival>12:45</Scharrival>
    <Schdepart>12:46</Schdepart>
    <Traintype>DART</Traintype>
    <Locationtype>S</Locationtype>
  </objStationData>
  <objStationData>
    <Traincode>D914</Traincode>
    <Stationcode>CNLLY</Stationcode>
    <Late>5</Late>
    <Lastlocation></Lastlocation>
  </objStationData>
</ArrayOfObjStationData>"""


def test_parses_every_train():
    rows = parse_station_xml(SAMPLE)
    assert len(rows) == 2


def test_strips_padding_from_train_codes():
    rows = parse_station_xml(SAMPLE)
    assert rows[0]["Traincode"] == "E961"


def test_keeps_all_fields_and_fills_missing_with_none():
    rows = parse_station_xml(SAMPLE)
    assert set(rows[1]) == set(FIELDS)
    assert rows[1]["Origin"] is None
    assert rows[1]["Lastlocation"] is None


def test_empty_board_gives_no_rows():
    empty = '<ArrayOfObjStationData xmlns="http://api.irishrail.ie/realtime/"/>'
    assert parse_station_xml(empty) == []


def test_save_writes_dated_file(tmp_path, monkeypatch):
    import ingest.collect as collect
    import pandas as pd

    monkeypatch.setattr(collect, "RAW_DIR", tmp_path)
    now = datetime(2026, 11, 28, 12, 42, tzinfo=timezone.utc)
    path = save(pd.DataFrame([{"Traincode": "E961"}]), now)
    assert path == tmp_path / "2026-11-28" / "1242.csv"
    assert path.exists()
