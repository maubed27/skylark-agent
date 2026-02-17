from app.sheets_client import open_sheet

# Your Pilot_Roster sheet ID
PILOT_SHEET_ID = "15XpyWtXLTSldxc31oqHzJmZIXIec2UH0bg5-KVvVeZc"


def read_pilot_sheet():
    sheet = open_sheet(PILOT_SHEET_ID)
    data = sheet.get_all_records()
    return data


def update_pilot_status(pilot_id, new_status):
    sheet = open_sheet(PILOT_SHEET_ID)
    rows = sheet.get_all_records()

    for i, row in enumerate(rows, start=2):  # Row 1 header
        if str(row.get("pilot_id")) == str(pilot_id):
            sheet.update_cell(i, 6, new_status)  # Column 6 = status
            return True

    return False
