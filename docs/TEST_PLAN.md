# Physical-device acceptance checklist (0.7.0)

- [ ] Import replaces prior plugin with same ID; start and scan with permissions granted.
- [ ] Permission-denied scenario offers settings; no crash.
- [ ] Compare channel counts with AP list, including multiple BSSIDs on same SSID and same channel.
- [ ] Channel analysis refresh; back returns to original screen.
- [ ] On connected own/authorized network: run RSSI monitor; move within coverage, stop; check time axis, min/max and actual AP.
- [ ] On visible but unconnected AP: run scan RSSI mode; repeated cached samples are not counted; observe throttling.
- [ ] Disconnect during connected monitoring; check gaps and no fabricated zero RSSI.
- [ ] Verify WebView graph and native fallback; check scroll and action sizes.
- [ ] Perform two connection observations then a failed optional Shizuku request; verify all three separate archived attempts and event details.
- [ ] Copy JSON and HTML; inspect manually, redact SSID/BSSID/IP before sharing.
- [ ] Verify ordinary captive portal login with a functioning authorized network.

No Android device execution was performed for 0.7.0 during packaging. Local tests are not a substitute for this checklist.
