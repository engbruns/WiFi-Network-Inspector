# Wi-Fi Network Inspector

An independent Python plugin for Dolphy on Android. Inspect visible Wi-Fi access points, monitor RSSI and troubleshoot ordinary Wi-Fi connections and captive portals. No root required for normal diagnostics; Shizuku is optional for an explicitly requested connection to an open network.

**Status: v0.7.0 experimental.** Earlier builds were tested on a physical Android device; this build has local Python tests only. Dolphy itself is a separate project and is not included.

## Install / Установка

Download `WiFi_Network_Inspector_0.7.0.dolphyplugin`, import it using Dolphy's plugin interface, and allow precise location and nearby devices where required by Android. Enable Wi-Fi and location services. The existing plugin ID is retained for upgrades from Wi-Fi Portal Inspector.

## Features / Возможности

- Network list grouped by SSID; detailed BSSID, RSSI, frequency, channel, channel width and advertised security when available.
- Channel analysis: number of visible BSSIDs per primary channel, strongest RSSI and number of strong APs (≥ −65 dBm). **Not actual airtime utilization**, traffic measurement or wide-channel overlap analysis.
- RSSI monitor: 120-second sessions, stoppable. Connected mode polls WifiInfo every second; scan mode tracks one BSSID and requests new scans at 35-second intervals. Only timestamped fresh results are accepted. OS throttling, caching and driver reporting limit actual sampling. Missing connected samples are not treated as zero signal.
- Connection observation: supplicant state, network episodes, IP provisioning, IPv4/IPv6/link-local addresses, DNS/gateway configuration, DHCP server if exposed, and HTTP captive-portal indication.
- Up to 30 independent connection attempts in RAM per plugin session; JSON/HTML via clipboard. No durable storage yet. HTML is a simple escaped JSON report.

## Privacy / Конфиденциальность

Scan results and reports remain local unless the user explicitly shares or copies them. The diagnostic HTTP probe contacts `connectivitycheck.gstatic.com` over the selected Wi-Fi Network; the browser authorization button opens a fixed HTTP URL. Do not publish unredacted logs: they may contain SSIDs, BSSIDs, IP addresses and timestamps. No password collection or authentication bypass. Only diagnose networks you may use. No third-party plugins or real diagnostic logs are included in this repository.

## Development

Run `python -m unittest discover -s tests -v`. Host mocks do not reproduce the Android/Java bridge. See [development notes](docs/DEVELOPMENT.md) and [device test plan](docs/TEST_PLAN.md).

Author: Leonid Sergeevich Bruns. MIT license; retain the copyright and license in redistributed copies.
