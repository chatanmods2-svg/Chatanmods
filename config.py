import os
from dotenv import load_dotenv

load_dotenv()

# Bot Configuration - Direct values (dotenv ki zarurat nahi)
BOT_TOKEN = "8154007916:AAFYtUWExPGpcioWLOsynqAM1FxhfDIIdIY"
ADMIN_ID = 6592003397

# Payment Configuration
UPI_ID = "8016366866@superyes"
UPI_NAME = "REKHA BARMAN ROY"

# Channel Info
CHANNEL_USERNAME = "@ELEVITOR_FUCK"

# Plans
USER_PLANS = {
    "1": {"price": 75, "days": 1},
    "5": {"price": 200, "days": 3}, 
    "7": {"price": 300, "days": 7},
    "30": {"price": 800, "days": 30}
}

RESELLER_PLANS = {
    "2000": {"balance": 5000},
    "3000": {"balance": 7000},
    "4000": {"balance": 10000},
    "5000": {"balance": 15000}
}