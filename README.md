# Poco F7 (`onyx`) AMOLED Dark Purple Bootanimation

A systemless **SukiSU** bootanimation module for **Poco F7 (`onyx`)** featuring an **AMOLED Black (`#000000`) & Dark Purple** theme h an **ONYX** label at **1280×2772** resolution.

## Details
- **Device:** Poco F7 (`onyx`)
- **Resolution & FPS:** `1280x2772` @ `60` fps (`desc.txt`)
- **Mount Path:** `/product/media/bootanimation.zip` (via `system/product/media/bootanimation.zip`)
- **Root Framework:** SukiSU

## Build from Source (Termux)
1. Generate PNG frames (`part0` and `part1`):
   ```sh
   python src/gen_bootanim_frames.py

2. Pack bootanimation.zip uncompressed (-0 / Store mode):
cd src && zip -0qry ../module/system/product/media/bootanimation.zip desc.txt part0 part1

3. Package the SukiSU module:
cd module && zip -r9 ../PocoF7_DarkPurple_Boot.zip .


## Installation
Download PocoF7_DarkPurple_Boot.zip from Releases.
Flash it in SukiSU Manager, then reboot.



## Template & Reference Notice

This repository is provided as a **template and structural reference** for anyone who wants to build a systemless `bootanimation` module for **SukiSU / KernelSU / Magisk**. You can follow the folder layout here and replace the assets, resolution, and module metadata for your own device.

- **WebUI Preview (`module/webroot/index.html`):** Only a `<canvas>`-based template simulation, not a player for the actual `bootanimation.zip` frames.
- **`bootanimation.zip` Format:** Must be packed in **`STORE` (`-0`)** mode so the system can read it reliably.
- **When Forking or Adapting:** Change `id`, `name`, `author`, and `updateJson` in `module/module.prop`, adjust `src/desc.txt` and the `part0`/`part1` frames to match your target display (default reference: **Poco F7 / `onyx`**, `1280×2772`), and upload tested builds to **Releases**.
