import pandas as pd
from datetime import datetime


def generate_report(
    traffic_path="data/processed_features.csv",
    threats_path="data/detected_threats.csv",
    report_path="data/detection_report.txt"
):
    traffic_df = pd.read_csv(traffic_path)

    try:
        threats_df = pd.read_csv(threats_path)
    except FileNotFoundError:
        threats_df = pd.DataFrame()

    total_packets = len(traffic_df)
    total_threats = len(threats_df)

    report_lines = []

    report_lines.append("AI Network Analyzer Threat Report")
    report_lines.append("=" * 40)
    report_lines.append(f"Generated: {datetime.now()}")
    report_lines.append(f"Total packets analyzed: {total_packets}")
    report_lines.append(f"Threat matches found: {total_threats}")
    report_lines.append("")

    if total_threats > 0:
        report_lines.append("Flagged destination IPs:")
        if "ip.dst" in threats_df.columns:
            top_dst_ips = threats_df["ip.dst"].value_counts().head(10)

            for ip, count in top_dst_ips.items():
                report_lines.append(f"- {ip}: {count} packets")

        report_lines.append("")
        report_lines.append("Flagged source IPs:")
        if "ip.src" in threats_df.columns:
            top_src_ips = threats_df["ip.src"].value_counts().head(10)

            for ip, count in top_src_ips.items():
                report_lines.append(f"- {ip}: {count} packets")

        report_lines.append("")
        report_lines.append("Recommendation:")
        report_lines.append(
            "Review flagged IPs, check affected hosts, and compare results with your Keras model predictions."
        )
    else:
        report_lines.append("No threat-intelligence matches were found.")

    report_text = "\n".join(report_lines)

    with open(report_path, "w", encoding="utf-8") as file:
        file.write(report_text)

    print(report_text)
    print(f"\nReport saved to: {report_path}")


if __name__ == "__main__":
    generate_report()