import requests

DECODE_HOST = "https://vpic.nhtsa." + "dot.gov"
DECODE_PATH = "/api/vehicles/DecodeVinValuesExtended/"
RECALL_HOST = "https://api." + "nhtsa.gov"
RECALL_PATH = "/recalls/recallsByVehicle"


def decode_vin(vin: str) -> dict:
    url = f"{DECODE_HOST}{DECODE_PATH}{vin.strip()}?format=json"
    resp = requests.get(url, timeout=15)
    resp.raise_for_status()
    r = resp.json().get("Results", [{}])[0]
    return {
        "vin": vin.upper(),
        "year": r.get("ModelYear"),
        "make": r.get("Make"),
        "model": r.get("Model"),
        "trim": r.get("Trim"),
        "engine": f"{r.get('DisplacementL')}L {r.get('EngineCylinders')}-cyl {r.get('FuelTypePrimary')}",
        "drive_type": r.get("DriveType"),
    }


def get_recalls(year: str, make: str, model: str) -> list[dict]:
    url = f"{RECALL_HOST}{RECALL_PATH}"
    resp = requests.get(url, params={"make": make, "model": model, "modelYear": year}, timeout=15)
    resp.raise_for_status()
    return [
        {
            "campaign": item.get("NHTSACampaignNumber"),
            "component": item.get("Component"),
            "summary": item.get("Summary"),
            "consequence": item.get("Consequence"),
            "remedy": item.get("Remedy"),
        }
        for item in resp.json().get("results", [])
    ]
