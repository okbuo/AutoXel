import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_APPLICATION_CREDENTIALS = os.getenv(
    "GOOGLE_APPLICATION_CREDENTIALS",
    "service_account.json"
)

FORM_RESPONSES_SHEET = os.getenv(
    "FORM_RESPONSES_SHEET",
    "Form Responses 1"
)

APPLICATIONS_SHEET = os.getenv(
    "APPLICATIONS_SHEET",
    "Applications"
)

REPORTS_SHEET = os.getenv(
    "REPORTS_SHEET",
    "Reports"
)

DASHBOARD_SHEET = os.getenv(
    "DASHBOARD_SHEET",
    "Dashboard"
)

AUDIT_LOG_SHEET = os.getenv(
    "AUDIT_LOG_SHEET",
    "Audit Log"
)

SYNC_INTERVAL = int(os.getenv("SYNC_INTERVAL", "300"))
