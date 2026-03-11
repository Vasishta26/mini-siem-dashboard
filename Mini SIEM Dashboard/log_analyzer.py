import pandas as pd

def analyze_logs():
    df= pd.read_csv("logs.csv")
    failed = df[df['event'] == "failed_login"]
    ip_counts =failed["ip"].value_counts()
    suspicious = ip_counts[ip_counts>=5]
    return {
        "total_failed": len(failed),
        "top_ip": ip_counts.idxmax(),
        "top_attempts": ip_counts.max(),
        "suspicious_ips": suspicious.to_dict()
    }
