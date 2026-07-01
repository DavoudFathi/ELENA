
import pandas as pd

def classify(row):
    starter = str(row.get("STARTER TYPE", "")).upper()
    tag = str(row.get("TAG NUMBER", ""))

    if "DTX" in tag:
        return "transformer"
    if starter in ["DOL", "VSD"]:
        return "motor"
    return "load"


def process_ell(df):
    buses = []
    motors = []
    loads = []
    transformers = []

    # Create Bus list
    if "SUPPLY" in df.columns:
        for b in df["SUPPLY"].dropna().unique():
            buses.append({
                "Equipment ID": b,
                "Bus Voltage (kV)": 0.4,
                "In Service": "Yes",
                "Description": b
            })

    # Classify equipment
    for _, row in df.iterrows():
        eq = classify(row)

        base = {
            "Equipment ID": row.get("TAG NUMBER"),
            "Bus": row.get("SUPPLY"),
            "kV": (row.get("VOLTAGE (V)", 0) or 0)/1000,
            "kW": row.get("INSTALLED POWER (kW)", 0),
            "PF": row.get("POWER FACTOR", 0.85)
        }

        if eq == "motor":
            motors.append(base)
        elif eq == "transformer":
            transformers.append(base)
        else:
            loads.append(base)

    output = "ETAP_Output.xlsx"

    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        pd.DataFrame(buses).to_excel(writer, sheet_name="Bus", index=False)
        pd.DataFrame(motors).to_excel(writer, sheet_name="Induction Motor", index=False)
        pd.DataFrame(loads).to_excel(writer, sheet_name="Static Load", index=False)
        pd.DataFrame(transformers).to_excel(writer, sheet_name="Two-Winding Transformer", index=False)

    return output
