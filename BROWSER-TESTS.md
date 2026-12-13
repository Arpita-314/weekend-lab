# Browser test report

Chromium, local HTML injected into a browser page (network navigation blocked by environment).
All 10 experiments passed on desktop 1440x900, iPhone 13 emulation, Pixel 7 emulation and 320x568 mobile emulation.
Checked navigation, slider minimum/maximum, output labels, finite results, CSV downloads and column counts, copy status or fallback, reset, horizontal overflow and uncaught JS errors. No overflow or uncaught JS errors observed.
Native Safari/WebKit, physical phones, actual clipboard permission on deployed HTTPS, and public hosting not verified.
Run: python browser_test.py (requires playwright and /usr/bin/chromium).