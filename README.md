# Autoxel

Autoxel is a Python automation platform for CSC Centers that connects Google Forms and Google Sheets into a complete application management system.

It automatically syncs Google Form submissions, tracks applications, generates reports, updates dashboards, and logs activity in real time.

==================================================
#FEATURES
==================================================

- Google Forms automation
- Google Sheets integration
- Automatic application syncing
- Dashboard generation
- Reports generation
- Audit logging
- Background scheduler
- FastAPI backend
- Console-based setup
- No configuration files required
- Smart validation system
- Automatic sheet creation
- Error handling
- Real-time synchronization

==================================================
#TECH STACK
==================================================

- Python
- FastAPI
- Google Sheets API
- Google Drive API
- APScheduler
- Pandas
- GSpread

==================================================
#PROJECT STRUCTURE
==================================================

Autoxel/
├── .gitignore
├── README.md
├── requirements.txt
├── run.py
└── autoxel/
    ├── __init__.py
    ├── config.py
    ├── database.py
    ├── sheets.py
    ├── reports.py
    ├── scheduler.py
    └── main.py

==================================================
#INSTALLATION
==================================================

1. Clone Repository

git clone https://github.com/okbuo/Autoxel.git

cd Autoxel


2. Install Dependencies

pip install -r requirements.txt

==================================================
#GOOGLE CLOUD SETUP
==================================================

1. Open:

https://console.cloud.google.com/

2. Create a new project.

3. Enable:

- Google Sheets API
- Google Drive API

4. Go to:

APIs & Services -> Credentials

5. Create:

- Service Account

6. Create:

- JSON Key

7. Download the JSON file.

==================================================
#REQUIRED VALUES
==================================================

Copy these values from the downloaded JSON:

- project_id
- private_key_id
- private_key
- client_email
- client_id

Autoxel will ask for them directly in the console.

No JSON file is required inside the project.

==================================================
#GOOGLE SHEETS SETUP
==================================================

Create a Google Spreadsheet.

Copy the Spreadsheet ID from the URL:

https://docs.google.com/spreadsheets/d/SPREADSHEET_ID/edit

Example:

1BxiMVs0XRA5nFMdKvBdBZjgmUUqptlbs74OgvE2upms

==================================================
#SHARE SPREADSHEET
==================================================

Share the spreadsheet with the service account email.

Example:

bot@project.iam.gserviceaccount.com

Give it Editor access.

==================================================
#RUNNING THE PROJECT
==================================================

python run.py

Autoxel will ask for:

- Spreadsheet ID
- Project ID
- Private Key ID
- Private Key
- Client Email
- Client ID

Everything is configured directly in the console.

==================================================
#API ENDPOINTS
==================================================

GET /

Response:

{
  "name": "Autoxel",
  "status": "running"
}


POST /sync

Response:

{
  "success": true,
  "message": "Synchronization completed"
}

==================================================
#AUTOMATIC SHEETS
==================================================

Autoxel automatically creates:

- Applications
- Dashboard
- Reports
- Audit Log

inside the spreadsheet.

==================================================
#DASHBOARD METRICS
==================================================

The dashboard tracks:

- Total Applications
- Received Applications
- Last Updated Time

==================================================
#REPORTS
==================================================

Autoxel automatically generates:

- Service Reports
- Application Summaries

==================================================
#ERROR HANDLING
==================================================

Autoxel validates:

- Spreadsheet IDs
- Emails
- Private Keys
- Client IDs
- Credentials

and displays detailed error messages.

==================================================
#EXAMPLE CONSOLE SETUP
==================================================

Enter Google Spreadsheet ID:
1BxiMVs0XRA5nFMdKvBdBZjgmUUqptlbs74OgvE2upms

Project ID:
my-project

Private Key ID:
123456789abcdef

Paste PRIVATE KEY below.
Type END on a new line when finished.

-----BEGIN PRIVATE KEY-----
YOUR_KEY_HERE
-----END PRIVATE KEY-----
END

Client Email:
bot@project.iam.gserviceaccount.com

Client ID:
123456789123456789

==================================================
#REQUIREMENTS
==================================================

- Python 3.10+
- Internet Connection
- Google Cloud Project
- Google APIs Enabled
==================================================
#License
==================================================
## Non-Commercial License

This project is provided for personal, educational, and non-commercial use only.

You are NOT allowed to:

- Sell this software
- Use this software in commercial products
- Monetize content generated directly with this software
- Redistribute modified versions for commercial purposes

Commercial use requires explicit written permission from the author.

---
==================================================
# Disclaimer
==================================================
This software is provided "as is", without warranty of any kind.
The author is not responsible for any damages or misuse resulting from the use of this software.


==================================================
#GITHUB
==================================================

https://github.com/okbuo/Autoxel
