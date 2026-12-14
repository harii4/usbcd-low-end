# Tab 4 validation

The figures below were observed during local tests. They describe one laptop, one tablet, and one Android ROM.

| Run | Target | Tablet presentation result |
| --- | --- | --- |
| Comparison A | 40 FPS | 32.88 FPS over 17 complete seconds. Per-second counts were 33, 29, 32, 33, 36, 34, 30, 36, 34, 33, 33, 34, 33, 32, 31, 33, 33. |
| Comparison B | 60 FPS | 42.71 FPS over 17 complete seconds. Per-second counts were 41, 41, 45, 38, 41, 45, 40, 46, 46, 43, 39, 43, 45, 42, 46, 42, 43. |
| Earlier 60 FPS run | 60 FPS | 43.68 FPS over 60 complete seconds, with 38–48 frames per second. |
| Final build 38 | 60 FPS | Separate Windows display and live 1280 × 800 H.264/NVENC confirmed. The Android app stayed in the foreground after the old idle cutoff. |

The comparison uses the same animated Windows test window on the tablet display and counts distinct actual-presentation timestamps from the Android SurfaceFlinger video layer. The host separately reported the codec, resolution, stream target, and encoder. Android reported that `OMX.qcom.video.decoder.avc` was the active decoder. The standalone Gallery control test presented a 40 FPS H.264 clip at 40.0 FPS for 13 measured seconds using the same Qualcomm decoder, which isolated the original failure to stream configuration.

The 40 FPS utility samples showed 8–13% NVENC use, and short 60 FPS samples showed 5–14% with the GPU near 50°C. These sampled ranges overlap and do not isolate USBCD’s share of overall GPU activity. After pressing Home during the 60 FPS on-demand test, NVIDIA reported zero encoder sessions and 0% encoder utilization.

## Captures

- [Animated window on the tablet](tab4-evidence/extended-display-motion.png)
- [Scrolling text on the tablet](tab4-evidence/scrolling-text.png)

These are crops or captures of synthetic test content. The numbers above are manual transcriptions of observed command output. Device serials, credentials, and private logs are excluded.

## Reproduce a motion measurement

1. Start the 1280 × 800 extended session and put scrolling text or a moving test window entirely on the tablet display.
2. Run `adb shell dumpsys SurfaceFlinger --list` and copy the full USBCD video `SurfaceView…(BLAST)#…` layer name.
3. Run `python docs/tab4-evidence/measure-fps.py "<layer name>" --seconds 60` while the motion continues. This uses the actual-presentation column and excludes the partial final second from its rate calculation.
4. Check the USBCD Windows log for the stream codec, encoder, size, and target rate. Check Android logcat for the decoder actually configured. Keep those observations separate from the tablet's measured presentation rate.
