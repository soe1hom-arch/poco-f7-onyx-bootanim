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