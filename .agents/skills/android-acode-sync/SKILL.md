---
name: android-acode-sync
description: Mirror this bioinformatics repo to the user's TCP/IP-connected Android device for offline study in Acode and Termux, and update Acode in-place via F-Droid.
---

# Android / Acode / Termux Sync

## Mirroring the Repo to Android
1. Create a clean local clone (excludes untracked/personal files like `.learn/`, `.emacs`, `bsc.biology_review_plan.csv`):
   ```powershell
   git clone c:\Users\asamoah\bioinformatics <scratch>\bioinformatics-tools
   git -C <scratch>\bioinformatics-tools remote set-url origin https://github.com/karefined-eng/bioinformatics-tools.git
   adb push <scratch>\bioinformatics-tools /sdcard/documents/bioinformatics-tools
   ```
2. In Termux on the phone, register `safe.directory` with **capital `D`** in `Documents`:
   ```bash
   git config --global --add safe.directory /storage/emulated/0/Documents/bioinformatics-tools
   ```

## Sending Commands to Termux
- `adb shell "cmd clipboard ..."` is not implemented on this device. Instead, write a `.sh` file locally and `adb push` it to `/sdcard/Download/`, then run `sh ~/storage/downloads/<script>.sh` in Termux.

## Updating Acode In-Place
- Acode (`com.foxdebug.acode`) is signed with **F-Droid's key** (`org.fdroid.fdroid`).
- Query `https://f-droid.org/api/v1/packages/com.foxdebug.acode` for `suggestedVersionCode`, download `https://f-droid.org/repo/com.foxdebug.acode_<versionCode>.apk`, and run `adb install -r <apk>`. Do not install GitHub APKs over it (signature mismatch).

## Running Code in Acode
- Acode (with Python `v1.2.0`) only runs `.py` files; `.ipynb` files open as raw JSON. Convert notebooks to `.py` if they need to be executed in Acode.
