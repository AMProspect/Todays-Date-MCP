from pydantic import BaseModel
import json
from dotenv import load_dotenv
from datetime import date

load_dotenv(override=True)

def getDate():

    today = date.today()

    return today.strftime("%m/%d/%Y")

