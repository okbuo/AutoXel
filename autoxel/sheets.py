import json
import re
from datetime import datetime

import gspread
import pandas as pd
from google.oauth2.service_account import Credentials

from autoxel.config import *
from autoxel.database import *


spreadsheet = None
gc = None

responses_sheet = None
applications_sheet = None
reports_sheet = None
dashboard_sheet = None
audit_sheet = None


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def ask_credentials():
    print("\n=== GOOGLE SERVICE ACCOUNT SETUP ===\n")

    while True:
        project_id = input("Project ID: ").strip()

        if len(project_id) < 3:
            print("\n[ERROR] Invalid Project ID.\n")
            continue

        break

    while True:
        private_key_id = input("Private Key ID: ").strip()

        if len(private_key_id) < 10:
            print("\n[ERROR] Invalid Private Key ID.\n")
            continue

        break

    print("\nPaste PRIVATE KEY below.")
    print("Type END on a new line when finished.\n")

    key_lines = []

    while True:
        line = input()

        if line.strip() == "END":
            break

        key_lines.append(line)

    private_key = "\n".join(key_lines).strip()

    if not private_key.startswith("-----BEGIN PRIVATE KEY-----"):
        raise ValueError(
            "\n[ERROR] Invalid private key start.\n"
            "Private key must start with:\n"
            "-----BEGIN PRIVATE KEY-----"
        )

    if not private_key.endswith("-----END PRIVATE KEY-----"):
        raise ValueError(
            "\n[ERROR] Invalid private key ending.\n"
            "Private key must end with:\n"
            "-----END PRIVATE KEY-----"
        )

    while True:
        client_email = input("\nClient Email: ").strip()

        email_pattern = r"^[^@]+@[^@]+\.[^@]+$"

        if not re.match(email_pattern, client_email):
            print("\n[ERROR] Invalid email format.\n")
            continue

        if "gserviceaccount.com" not in client_email:
            print(
                "\n[ERROR] This is not a Google Service Account email.\n"
            )
            continue

        break

    while True:
        client_id = input("Client ID: ").strip()

        if not client_id.isdigit():
            print("\n[ERROR] Client ID must be numeric.\n")
            continue

        if len(client_id) < 6:
            print("\n[ERROR] Invalid Client ID.\n")
            continue

        break

    credentials_data = {
        "type": "service_account",
        "project_id": project_id,
        "private_key_id": private_key_id,
        "private_key": private_key,
        "client_email": client_email,
        "client_id": client_id,
        "auth_uri": "https://accounts.google.com/o/oauth2/auth",
        "token_uri": "https://oauth2.googleapis.com/token",
        "auth_provider_x509_cert_url":
            "https://www.googleapis.com/oauth2/v1/certs",
        "client_x509_cert_url":
            f"https://www.googleapis.com/robot/v1/metadata/x509/{client_email}"
    }

    print("\n[OK] Credentials validated.\n")

    return credentials_data


def connect_to_google_sheet():
    global gc
    global spreadsheet

    global responses_sheet
    global applications_sheet
    global reports_sheet
    global dashboard_sheet
    global audit_sheet

    while True:
        spreadsheet_id = input(
            "\nEnter Google Spreadsheet ID: "
        ).strip()

        if len(spreadsheet_id) < 20:
            print(
                "\n[ERROR] Invalid Spreadsheet ID.\n"
            )
            continue

        break

    credentials_data = ask_credentials()

    scopes = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    ]

    try:
        credentials = Credentials.from_service_account_info(
            credentials_data,
            scopes=scopes
        )

    except Exception as e:
        raise ValueError(
            f"\n[ERROR] Failed to load credentials.\n\n{e}\n"
        )

    try:
        gc = gspread.authorize(credentials)

    except Exception as e:
        raise ValueError(
            f"\n[ERROR] Failed to authorize Google client.\n\n{e}\n"
        )

    try:
        spreadsheet = gc.open_by_key(spreadsheet_id)

    except Exception:
        raise ValueError(
            "\n[ERROR] Could not open spreadsheet.\n"
            "Possible reasons:\n"
            "- Spreadsheet ID is incorrect\n"
            "- Spreadsheet is not shared with the service account\n"
            "- Google APIs are not enabled\n"
        )

    responses_sheet = get_sheet(
        FORM_RESPONSES_SHEET
    )

    applications_sheet = get_sheet(
        APPLICATIONS_SHEET
    )

    reports_sheet = get_sheet(
        REPORTS_SHEET
    )

    dashboard_sheet = get_sheet(
        DASHBOARD_SHEET
    )

    audit_sheet = get_sheet(
        AUDIT_LOG_SHEET
    )

    print("\n[OK] Connected to Google Sheets successfully.\n")


def get_sheet(name):
    try:
        return spreadsheet.worksheet(name)

    except Exception:
        return spreadsheet.add_worksheet(
            title=name,
            rows=1000,
            cols=26
        )


def initialize():
    connect_to_google_sheet()

    if not applications_sheet.get_all_values():
        applications_sheet.append_row(
            APPLICATION_HEADERS
        )

    if not dashboard_sheet.get_all_values():
        dashboard_sheet.append_row(
            DASHBOARD_HEADERS
        )

    if not audit_sheet.get_all_values():
        audit_sheet.append_row(
            AUDIT_HEADERS
        )


def log(event, details):
    audit_sheet.append_row([
        now(),
        event,
        details
    ])


def generate_application_id(index):
    return (
        f"CSC-{datetime.now().strftime('%Y%m%d')}-{index:04d}"
    )


def fetch_form_data():
    values = responses_sheet.get_all_values()

    if len(values) <= 1:
        return []

    headers = values[0]
    rows = values[1:]

    data = []

    for i, row in enumerate(rows, start=1):
        item = dict(zip(headers, row))

        data.append({
            "Application ID":
                generate_application_id(i),

            "Timestamp":
                item.get("Timestamp", ""),

            "Applicant Name":
                item.get("Applicant Name", ""),

            "Phone":
                item.get("Phone", ""),

            "Email":
                item.get("Email", ""),

            "Service":
                item.get("Service", ""),

            "Reference Number":
                item.get("Reference Number", ""),

            "Address":
                item.get("Address", ""),

            "Status":
                "Received",

            "Priority":
                "Normal",

            "Notes":
                json.dumps(item),
        })

    return data


def sync_applications():
    data = fetch_form_data()

    applications_sheet.clear()

    applications_sheet.append_row(
        APPLICATION_HEADERS
    )

    for row in data:
        applications_sheet.append_row([
            row["Application ID"],
            row["Timestamp"],
            row["Applicant Name"],
            row["Phone"],
            row["Email"],
            row["Service"],
            row["Reference Number"],
            row["Address"],
            row["Status"],
            row["Priority"],
            row["Notes"],
        ])

    log(
        "SYNC",
        f"{len(data)} applications synced"
    )

    print(
        f"\n[OK] Synced {len(data)} applications.\n"
    )

    return len(data)


def dashboard():
    values = applications_sheet.get_all_records()

    df = pd.DataFrame(values)

    total = len(df)

    received = (
        len(df[df["Status"] == "Received"])
        if not df.empty
        else 0
    )

    dashboard_sheet.clear()

    dashboard_sheet.append_row([
        "Metric",
        "Value"
    ])

    dashboard_sheet.append_row([
        "Total Applications",
        total
    ])

    dashboard_sheet.append_row([
        "Received",
        received
    ])

    dashboard_sheet.append_row([
        "Last Updated",
        now()
    ])

    log(
        "DASHBOARD",
        "Dashboard updated"
    )

    print(
        "\n[OK] Dashboard updated.\n"
    )


def reports():
    values = applications_sheet.get_all_records()

    df = pd.DataFrame(values)

    reports_sheet.clear()

    if df.empty:
        reports_sheet.append_row([
            "No data"
        ])

        return

    service_report = (
        df.groupby("Service")
        .size()
        .reset_index(name="Count")
    )

    reports_sheet.append_row([
        "Service",
        "Count"
    ])

    for row in service_report.values.tolist():
        reports_sheet.append_row(row)

    log(
        "REPORTS",
        "Reports generated"
    )

    print(
        "\n[OK] Reports generated.\n"
    )
