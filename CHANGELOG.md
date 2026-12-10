# Changelog

## 0.7.0 (experimental)
- Rename to Wi-Fi Network Inspector; retain plugin ID.
- Channel counts by band and primary channel, strongest RSSI and strong AP count.
- Live RSSI observation using WifiInfo or timestamped scan results; SVG chart plus text fallback.
- Independent session attempt IDs, event snapshots, BSSID and Network episode details, JSON/HTML clipboard export.
- Prior failed Shizuku requests no longer erase archived attempts.

## 0.6.0
- Extended LinkProperties snapshots, separate IPv4/IPv6/link-local, DHCP server where available, AP and Network episode logging.
- 60-second observation. Field test confirmed two Network episodes with link-local only, then disconnect; DHCP cause not proven.

## 0.5.0
- Optional Shizuku connection request for open SSID; preserve stage history; 500 ms polling, Supplicant state. Device test confirmed retained history; direct connection not validated (permission unavailable).

## 0.4.0
- Connection progress display, full-width actions, remove numbered labels. Field test exposed loss of transient stage history.

## 0.3.0
- Permission checks and settings shortcuts, native scan fallback, detailed API exceptions. Physical device scan verified.

## 0.2.0
- Three screens: scan, public AP data, connection diagnostics. Device reported TypeError in scan.

## 0.1.0
- Initial prototype for captive-portal troubleshooting.
