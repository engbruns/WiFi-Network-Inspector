# Development notes / Заметки для будущего SDK

The plugin is plain Python with `.dolphyplugin` suffix. Dolphy supplies `BasePlugin`, the `ui` builder and the host `api` object. The source is standalone; no dependencies beyond host APIs and the Python standard library. This is an empirical reference, not a complete or official Dolphy SDK.

## Architecture

- Metadata and pure functions (scan parsing, channel conversion, security labels, HTTP interpretation, channel aggregation, SVG).
- Host adapter: `_ctx`, `_services`, `_read_scan`, `_permissions`, `_open_setting`.
- Observation: `_wait_connection`, `_link_snapshot`, `_wifi_network`, `_diagnose`.
- Monitoring: `_monitor`, `_begin_monitor`, `_stop_monitor`.
- History: `_new_attempt`, `_archive_attempt`, `_export_history`.
- UI: `screen_main`, native UI with optional `ui.webview` for local SVG. No external JS or CDN.

Native Android ScanResult reading is supported by earlier field tests. Host UI uses the tested forms of `ui.button`, `ui.text`, `ui.card`, `ui.row`, `ui.divider`, `ui.lazy_column`, `ui.scaffold`. `ui.webview(html=..., height=..., fill_max_size=False)` is an experimental integration; text fallback remains visible. Worker threads run long operations; use bounded loops and `_alive` to stop on unload. Exact host threading behavior still requires device tests.

## Evidence rules

Distinguish a visible AP from successful association, IP provisioning, configured routes/DNS, and actual connectivity. `COMPLETED` is a supplicant observation, not proof of internet access. Link-local IPv6 is not proof of DHCP or routable IP. Absence of a DHCP server property is not proof of a server fault. Cache must not be relabeled as fresh radio measurements. Channel AP counts must not be reported as channel airtime percentages.

## Development method

1. Write a small feature and isolate platform-independent logic.
2. Compile and run local tests using host mocks; avoid inventing host APIs.
3. Import on a physical device; record exact version and scenario.
4. Capture expected/observed results, API exception details, and regression cases.
5. Update the changelog and SDK notes; redact all identifiers before public sharing.

Android references: [Wi-Fi scanning](https://developer.android.com/develop/connectivity/wifi/wifi-scan), [WifiInfo](https://developer.android.com/reference/android/net/wifi/WifiInfo), [LinkProperties](https://developer.android.com/reference/android/net/LinkProperties).
