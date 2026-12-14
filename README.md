# USBCD for older Android tablets

A community derivative of [USBCD](https://github.com/samuelgoestomars2607/USBCD) by **Samuel E. Ramirez and upstream contributors**, based on [v0.6.28](https://github.com/samuelgoestomars2607/USBCD/tree/v0.6.28). The upstream project provides the Windows host, virtual-display integration, ADB transport, video pipeline, and Android client. This repository carries a narrow downstream compatibility and usability patch. See the [upstream README](README.upstream.md) and [GPL-3.0 license](LICENSE).

## What changed

- On the Samsung Galaxy Tab 4 **SM-T530NU**, skip the legacy Qualcomm decoder's unsupported low-latency options so H.264 hardware decoding can start.
- Request up to **60 FPS** on that model. The real delivered frame rate depends on the captured desktop and tablet.
- Start streaming when you open the Android app. USB insertion alone leaves encoding idle on the Tab 4. Press **Home** to end the session. A static picture can remain visible indefinitely while the app is open.
- Scope the compatibility changes to the tested model. Other tablets and phones are potential test targets. Their compatibility and performance are unverified.

## Hardware and data path

```text
Windows 11 virtual extended desktop (1280 × 800)
  → RTX 3050 Laptop GPU (H.264 NVENC, 20 Mb/s in the tests)
  → ADB over Micro-USB
  → Android 13 / LineageOS 20 on 32-bit ARMv7
  → Qualcomm OMX.qcom.video.decoder.avc → tablet screen
```

The host was an HP Victus 15-fa2197TX with a Core i5-13420H and RTX 3050 6 GB Laptop GPU. The tablet was the SM-T530NU (matissewifi). Windows exposed the tablet as a separate monitor and the test window appeared on it.

## Measured results

| Build or check | Result |
| --- | --- |
| Upstream Android client on this ROM | Qualcomm rejected low-latency configuration. The unstable software fallback averaged about 4 presented FPS in a 15-second sample. |
| Patched client, 40 FPS target | 32.9 presented FPS on average, with 29–36 FPS per second over 17 complete seconds. |
| Patched client, 60 FPS target | 42.7 presented FPS on average, with 38–46 FPS per second over 17 complete seconds using the same motion test. |
| Final foreground-only client, build 38 | Verified 1280 × 800 H.264/NVENC at the 60 FPS target. It stayed open past the former 45-second cutoff. No separate FPS benchmark was recorded for build 38. |

[Evidence and reproduction notes](docs/tab4-evidence.md) describe what the measurements do and do not establish.

## Download, build, and use

[Download the signed Tab 4 pre-release APK](https://github.com/harii4/usbcd-low-end/releases/tag/tab4-v0.1.0). This APK was hardware-tested only on the SM-T530NU.

Use the upstream Windows 11 host and its bundled driver. Build the Android client from `android/` with JDK 17 and Android SDK 35 using `gradlew.bat :app:assembleDebug`. For a local test APK, use your own signing key. Android requires a matching certificate for an in-place update. Back up anything you need before replacing an existing package signed with a different key.

Install the APK over ADB, authorize USB debugging, and open USBCD on the tablet. On the tested build, pressing Home ends the session and releases the encoder. On Windows, the tablet can be arranged in **Settings → System → Display**.

Earlier benchmarks were recorded with locally patched APKs. The public release was built from Kotlin source with Gradle in [GitHub Actions](https://github.com/harii4/usbcd-low-end/actions/runs/49279700842), passed the Android unit tests, and averaged **45.2 presented FPS** over 18 complete seconds in a separate live Tab 4 test (40–49 FPS per second).
