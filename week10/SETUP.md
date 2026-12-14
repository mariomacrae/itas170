# SETUP.md — Browser speed across four devices (ITAS 170 final project)

Read this first. It says where the work stands; `PLAN.md` is the to-do list.
Full project brief: https://claude.ai/artifact/Ddw3Fjcx7d3edjeuLm8Rue
Never put a secret (network name, WiFi password, IP address, home address,
any login) in this file or anywhere in the repo.

## What it is

I use several browsers on devices with very different amounts of RAM, and
speed varies a lot. This project measures which of three browsers (the
device's default, Firefox, Chrome) loads pages fastest and uses the least RAM
on each of four devices, and builds a spreadsheet model that predicts load
time before each measurement.

| Device | RAM | Default browser |
| --- | --- | --- |
| Dell Inspiron 3520 (Windows) | 32 GB | Edge |
| iPhone 12 Pro (iOS) | 6 GB | Safari |
| iPad 6, 2018 (iPadOS) | 2 GB | Safari |
| Huawei MediaPad T3 (Android/EMUI) | 3 GB| Huawei Browser |

Sites, same pages every run: a Wikipedia article (light), a news home page
such as CBC News (medium), a YouTube video page (heavy).

## How to set it up, run it and test it


```
git clone 
cd MARIO-PROJECT
# open the model: <path to spreadsheet>
```

Before every measuring session (from the brief):

1. Restart the device, close all other apps, keep it plugged in, check no
   updates are running.
2. Place it at the fixed spot, 2 m from the router, nothing in between.
3. Run a WiFi speed test on that device; record download and upload.
   Crop out IP address and provider before saving any screenshot.
4. Disable browser extensions; record each browser's version number.
5. For each browser (rotating the order) and each site: clear the cache, load
   the page, time it; repeat 5 times and record the median.
6. Read RAM 10 s after load (Dell: Shift+Esc in Chrome/Edge,
   `about:processes` in Firefox; MediaPad: Developer options → Running
   services; iPhone/iPad: not available).
7. Run Speedometer 3 (browserbench.org) once per browser, and give each page
   a 1–5 scroll-lag rating.

"Testing" the model means: record its prediction for a device *before*
measuring that device, then compare.

## Where things live

TODO: fill in from the repo. Expected pieces:

- `SETUP.md` — this file
- `PLAN.md` — to-do list
- `LOG.md` — dated decisions
- `CLAUDE.md` / `AGENTS.md` — says "Read SETUP.md first."
- the model spreadsheet — <path>
- raw measurements — <path>
- cropped screenshots — <path>

## What is done

- Project brief written and refined (Ask, Measure, Model, Calibrate/Check,
  Decide, privacy, risks). PR: TODO
- Devices, browsers, sites and measurement methods chosen. PR: TODO
- No measurements taken yet. Model not built yet.

## Decided, and why

Dates are when each was settled; add the matching `LOG.md` entry for each.

- **Calibrate on the Dell, check on the other three devices** (2026-11-30).
  Mirrors the turbine project (tuned on one run, checked on another). The
  Dell's developer tools give exact load times and page sizes. LOG.md: TODO
- **Model: load time = page size ÷ WiFi speed + overhead(browser, device),
  with overhead scaled by device RAM** (2026-11-30). Splits network time
  from processing time so the model can predict untested devices. LOG.md: TODO
- **Distance fixed at 2 m, not tested** (2026-11-30). Distance is a control,
  not a variable. LOG.md: TODO
- **Cold loads only: clear cache before every load** (2026-11-30).
  Every result is a "first visit". LOG.md: TODO
- **Two responsiveness measures** (2026-11-30). Speedometer 3 scores the
  engine; the 1–5 lag rating scores the app. On iOS all browsers use
  Apple's WebKit engine, so Chrome's lag on the iPad should show in the lag
  rating, not in Speedometer. LOG.md: TODO
- **On iOS, total device RAM is the RAM variable** (2026-11-30). iOS does not
  let any app read another app's RAM use. LOG.md: TODO

## Open, and next

- **Half-done:** MediaPad T3 model and RAM need confirming on the device
  (brief says 3 GB). The brief's Calibrate section still calls both tablets
  "2 GB"; update it to match.
- **Next piece:** calibration runs on the Dell (3 browsers × 3 sites × 5
  loads), then have the agent build the spreadsheet model from them.
- **The thing that will bite:** per-browser RAM can only be measured on the
  Dell and the MediaPad. Don't build the model or the results table
  expecting a per-browser RAM column for the iPhone or iPad.
