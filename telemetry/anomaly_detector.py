from telemetry_validator import load_sample


def detect_anomaly(packet: dict) -> dict:
    payload = packet.get("payload", {})
    risk_score = packet.get("risk_score", 0)
    indicators = []

    if payload.get("temperature_anomaly", 0) >= 2:
        indicators.append("temperature_anomaly")
    if payload.get("rainfall_deficit", 0) >= 0.4:
        indicators.append("rainfall_deficit")
    if payload.get("logistics_pressure", 0) >= 0.6:
        indicators.append("logistics_pressure")

    return {
        "satellite_id": packet.get("satellite_id"),
        "region": packet.get("region"),
        "risk_score": risk_score,
        "anomaly": risk_score >= 70 or len(indicators) >= 2,
        "indicators": indicators,
    }


if __name__ == "__main__":
    print(detect_anomaly(load_sample()))
