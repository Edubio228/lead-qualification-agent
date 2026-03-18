#Saves each lead to leads.json so you have a running log.

import json
import os
from datetime import datetime

LEADS_FILE = "leads.json"

def save_lead(lead_data: dict):
    """Append a lead record to leads.json."""
    lead_data["timestamp"] = datetime.now().isoformat()

    # Load existing leads
    if os.path.exists(LEADS_FILE):
        with open(LEADS_FILE, "r") as f:
            leads = json.load(f)
    else:
        leads = []

    leads.append(lead_data)

    with open(LEADS_FILE, "w") as f:
        json.dump(leads, f, indent=2)

    print(f"\nLead saved to {LEADS_FILE}")