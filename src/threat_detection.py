import json 
import pandas as pd 

def load_threat_indicators(path="data/threat_intel.json"):
    with open(path, "r", encoding="utf-8") as file:
        threat_data = json.load(file)

    indicators = set()

    for item in threat_data: 
        indicator = item.get("indicator")

        if indicator:
            indicators.add(indicator)
    return indicators

def detect_threats(
        traffic_path = "data/processed_features.csv",
        threat_path = "data/threat_intel.json",
        output_path = "data/detected_threats.csv"
):
    df = pd.read_csv(traffic_path)
    threat_indicators = load_threat_indicators(threat_path)

    if "ip.src" not in df.columns or "ip.dst" not in df.columns:
        raise ValueError("Your csv must contain ip.src and ip.dst columns")
    
    df["src_ip_flagged"] = df["ip.src"].astype(str).isin(threat_indicators)
    df["dst_ip_flagged"] = df["ip.dst"].astype(str).isin(threat_indicators)

    df["threat_detected"] = df["src_ip_flagged"] | df["dst_ip_flagged"]

    threats = df[df["threat_detected"] == True]

    threats.to_csv(output_path, index=False)

    print(f"Threat detection complete")
    print(f"Threats found: {len(threats)}")
    print(f"Saved to: {output_path}")

    return threats

if __name__ == "__main__":
    detect_threats()