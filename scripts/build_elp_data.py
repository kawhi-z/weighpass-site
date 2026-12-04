#!/usr/bin/env python3
"""Extract WeighPass SQLite corridors, roadside stops, MUTCD signs, and Air Brakes PSI data into static JS."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

DB_PATH = Path("/Volumes/Samsung/Projects/DOT/Apps/WeighPass/Resources/US_WeighStations_MUTCD.sqlite")
OUT_JS = Path(__file__).resolve().parent.parent / "elp-check" / "data" / "weighpass-elp-data.js"
OUT_JSON = Path(__file__).resolve().parent.parent / "elp-check" / "data" / "weighpass-elp-data.json"


def load_table(conn: sqlite3.Connection, sql: str) -> list[dict]:
    cur = conn.execute(sql)
    cols = [d[0] for d in cur.description]
    rows = []
    for raw in cur.fetchall():
        row = dict(zip(cols, raw))
        for k, v in list(row.items()):
            if k.endswith("_json") and isinstance(v, str):
                try:
                    row[k[:-5]] = json.loads(v)
                except json.JSONDecodeError:
                    row[k[:-5]] = {}
                del row[k]
        rows.append(row)
    return rows


def main() -> None:
    if not DB_PATH.exists():
        raise SystemExit(f"SQLite DB not found: {DB_PATH}")

    conn = sqlite3.connect(str(DB_PATH))
    try:
        stations = load_table(conn, "SELECT * FROM weigh_stations ORDER BY state_code, name")
        binders = load_table(conn, "SELECT * FROM trip_binders")
        signs = load_table(conn, "SELECT * FROM highway_signs")
        zones = load_table(
            conn,
            "SELECT * FROM pretrip_zones ORDER BY is_air_brake_lab DESC, zone_number ASC",
        )
    finally:
        conn.close()

    # Curate a crisp 5-stage 60-second roadside ELP self-check backed directly by the SQLite records
    reefer = next((b for b in binders if "laredo" in b["id"]), binders[0])
    hazmat = next((b for b in binders if "hazmat" in b["id"]), binders[min(1, len(binders) - 1)])
    wind_sign = next((s for s in signs if "wind" in s["id"].lower() or "crosswind" in s["top_line"].lower()), signs[0])
    air_brake_zone = next((z for z in zones if z["is_air_brake_lab"] == 1), zones[0])

    questions = [
        {
            "id": "q1_trooper_bol",
            "stage": "Stage 1/5 · Weigh Station Pull-In",
            "station": "Laredo North I-35 Inspection (TX · MP 27)",
            "badge": "49 CFR § 391.11(b)(2) · NO TRANSLATORS",
            "prompt": reefer["opening_prompt"],
            "cardType": "bol",
            "cardData": {
                "bol": reefer["bol_number"],
                "origin": reefer["origin_city"],
                "destination": reefer["destination_city"],
                "commodity": f"{reefer['commodity']} ({reefer['gross_weight_lbs']:,} lbs)",
                "hazmat": "NO (Non-Hazmat)",
                "eldDrive": f"{reefer['eld_driving_left']} hrs left",
                "eldWindow": f"{reefer['eld_window_left']} hrs left",
            },
            "options": [
                {
                    "id": "a",
                    "text": "Officer, I picked up Fresh Avocados in Laredo, Texas, heading to Chicago, Illinois, 41,800 pounds non-hazmat, with 6.5 driving hours left on my ELD.",
                    "correct": True,
                },
                {
                    "id": "b",
                    "text": "Hold on officer, let me open Google Translate on my phone so you can read my Bill of Lading.",
                    "correct": False,
                },
                {
                    "id": "c",
                    "text": "I'm driving a truck from Mexico to Illinois with fruit and I think my ELD says 14 hours.",
                    "correct": False,
                },
            ],
            "coaching": reefer["native_coaching"],
        },
        {
            "id": "q2_eld_clock",
            "stage": "Stage 2/5 · Hours-of-Service & ELD Check",
            "station": "Kingman Port of Entry I-40 EB (AZ · MP 48)",
            "badge": "49 CFR § 395.3 · HOS ORAL",
            "prompt": "Driver, show me your ELD screen. How many hours can you drive in a shift, what is your total on-duty window, and when is a 30-minute break required?",
            "cardType": "eld",
            "cardData": {
                "driveLeft": "6.5h / 11h Drive Limit",
                "windowLeft": "8.0h / 14h On-Duty Window",
                "cycleLeft": "42.0h / 70h 8-Day Cycle",
                "lastBreak": reefer["last_break_note"],
            },
            "options": [
                {
                    "id": "a",
                    "text": "Up to 11 hours driving inside a 14-hour consecutive window after 10 hours off duty, with a 30-minute break before 8 hours of cumulative driving.",
                    "correct": True,
                },
                {
                    "id": "b",
                    "text": "I can drive 14 hours straight every day as long as I stop for 15 minutes for fuel.",
                    "correct": False,
                },
                {
                    "id": "c",
                    "text": "There is no driving limit if my dispatch gives me an urgent produce delivery.",
                    "correct": False,
                },
            ],
            "coaching": {
                "en": "State the exact federal limits clearly: 11-hour driving limit inside a 14-hour window after 10 hours off duty, and a mandatory 30-minute break after 8 cumulative driving hours.",
                "es": "Diga los números exactos en inglés: máximo 11 horas de manejo dentro de una ventana de 14 horas (tras 10 horas libres) y pausa obligatoria de 30 minutos antes de las 8 horas de manejo.",
                "pa": "ਸਹੀ ਨੰਬਰ ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ ਦੱਸੋ: 10 ਘੰਟੇ ਆਰਾਮ ਤੋਂ ਬਾਅਦ 14 ਘੰਟੇ ਦੀ ਵਿੰਡੋ ਵਿੱਚ 11 ਘੰਟੇ ਡਰਾਈਵਿੰਗ, ਅਤੇ 8 ਘੰਟੇ ਡਰਾਈਵਿੰਗ ਤੋਂ ਪਹਿਲਾਂ 30 ਮਿੰਟ ਦਾ ਬ੍ਰੇਕ ਜ਼ਰੂਰੀ ਹੈ।",
                "ru": "Назовите точные лимиты: максимум 11 часов вождения в 14-часовом окне после 10 часов отдыха и обязательный 30-минутный перерыв через 8 часов езды.",
                "zh": "必须精准报出 ELD 联邦硬指标：连续休息 10 小时后，在 14 小时执勤窗口内最多驾驶 11 小时；累计驾驶满 8 小时前必须完成 30 分钟休息！",
            },
        },
        {
            "id": "q3_mutcd_vms",
            "stage": "Stage 3/5 · Glowing Highway VMS Sign",
            "station": "I-80 Donner Pass / I-10 Banning Corridor",
            "badge": f"MUTCD {wind_sign['mutcd_code']} · MEANING & ACTION",
            "prompt": "Tell me in plain English what this overhead LED highway board warns about and what you must do right now if your trailer is empty.",
            "cardType": "vms",
            "cardData": {
                "topLine": wind_sign["top_line"],
                "middleLine": wind_sign["middle_line"],
                "bottomLine": wind_sign["bottom_line"],
            },
            "options": [
                {
                    "id": "a",
                    "text": wind_sign["model_answer"],
                    "correct": True,
                },
                {
                    "id": "b",
                    "text": "It means trucks should turn on hazard flashers and speed up through the canyon.",
                    "correct": False,
                },
                {
                    "id": "c",
                    "text": "It only applies to passenger cars, not 53-foot semi-trailers.",
                    "correct": False,
                },
            ],
            "coaching": wind_sign["native_summary"],
        },
        {
            "id": "q4_air_brakes",
            "stage": "Stage 4/5 · CDL 4-Step Air Brakes PSI Lab",
            "station": "Banning Desert Hills I-10 WB (CA · MP 104)",
            "badge": "CDL AUTO-FAIL CRITICAL · 49 CFR § 393",
            "prompt": air_brake_zone["examiner_prompt"],
            "cardType": "gauge",
            "cardData": {
                "primaryPsi": 120,
                "secondaryPsi": 118,
                "steps": air_brake_zone["components"],
            },
            "options": [
                {
                    "id": "a",
                    "text": "Hold service brake 1 min (≤4 PSI loss combo); fan brakes until low-air buzzer/light activates at or above 60 PSI; keep fanning until both spring valves pop out between 20–45 PSI.",
                    "correct": True,
                },
                {
                    "id": "b",
                    "text": "Idle the engine up to 150 PSI, hold brake for 10 seconds (≤10 PSI loss), and stop before 60 PSI.",
                    "correct": False,
                },
                {
                    "id": "c",
                    "text": "Only check the yellow tractor parking knob — the trailer red valve pops out later around 5 PSI.",
                    "correct": False,
                },
            ],
            "coaching": air_brake_zone["native_tip"],
        },
        {
            "id": "q5_hazmat_papers",
            "stage": "Stage 5/5 · Shipping Papers & Rail Grade Stop",
            "station": "Houston – Atlanta Class 3 Corridor",
            "badge": "49 CFR § 177.817 · § 392.10",
            "prompt": hazmat["opening_prompt"],
            "cardType": "bol",
            "cardData": {
                "bol": hazmat["bol_number"],
                "origin": hazmat["origin_city"],
                "destination": hazmat["destination_city"],
                "commodity": f"{hazmat['commodity']} ({hazmat['gross_weight_lbs']:,} lbs)",
                "hazmat": "YES · CLASS 3 FLAMMABLE PLACARDS",
                "eldDrive": f"{hazmat['eld_driving_left']} hrs left",
                "eldWindow": f"{hazmat['eld_window_left']} hrs left",
            },
            "options": [
                {
                    "id": "a",
                    "text": "Hauling Class 3 Flammable Paint Solvent from Houston to Atlanta; shipping papers and ERG are within reach in the driver door pouch, and I always stop 15–50 ft before railroad tracks.",
                    "correct": True,
                },
                {
                    "id": "b",
                    "text": "My Hazmat shipping papers are locked inside the sleeper berth briefcase for safety.",
                    "correct": False,
                },
                {
                    "id": "c",
                    "text": "I only need to slow down at railroad crossings if I hear a train horn.",
                    "correct": False,
                },
            ],
            "coaching": hazmat["native_coaching"],
        },
    ]

    payload = {
        "version": "2026-12-04",
        "stationCount": len(stations),
        "stations": stations[:8],
        "questions": questions,
    }

    OUT_JS.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    OUT_JS.write_text(
        f"window.WEIGHPASS_ELP_DATA = {json.dumps(payload, ensure_ascii=False)};\n",
        encoding="utf-8",
    )
    print(f"Built WeighPass ELP data ({len(questions)} stages, {len(stations)} stations) -> {OUT_JS}")


if __name__ == "__main__":
    main()
