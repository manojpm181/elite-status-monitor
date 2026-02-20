
from prometheus_client import Counter, start_http_server

checks_total = Counter("status_checks_total", "Total provider checks")
incidents_detected = Counter("incidents_detected_total", "Incidents detected")

def start_metrics_server(port=8000):
    start_http_server(port)