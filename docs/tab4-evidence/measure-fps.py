import argparse
import re
import shlex
import statistics
import subprocess
import time

parser = argparse.ArgumentParser()
parser.add_argument("layer")
parser.add_argument("--seconds", type=int, default=30)
args = parser.parse_args()

def presented_frames():
    command = "dumpsys SurfaceFlinger --latency " + shlex.quote(args.layer)
    output = subprocess.check_output(["adb", "shell", command], text=True, timeout=5)
    send_times = set()
    for line in output.splitlines():
        fields = line.split()
        if len(fields) == 3 and all(re.fullmatch(r"\d+", field) for field in fields):
            timestamp = int(fields[1])
            if 0 < timestamp < 9223372036854775807:
                send_times.add(timestamp)
    return send_times

baseline = presented_frames()
samples = set()
started = time.monotonic()
while time.monotonic() - started < args.seconds:
    time.sleep(1.5)
    samples.update(presented_frames() - baseline)

if not samples:
    raise SystemExit("No valid presentation timestamps. Check that this is the active video layer.")

timestamps = sorted(samples)
anchor = timestamps[0]
duration = (timestamps[-1] - anchor) / 1e9
complete_seconds = int(duration)
if complete_seconds < 2:
    raise SystemExit(f"Only {duration:.2f}s of presented frames were captured.")

rates = [0] * complete_seconds
for timestamp in timestamps:
    second = (timestamp - anchor) // 1_000_000_000
    if second < complete_seconds:
        rates[second] += 1

print(f"Observed span: {duration:.2f}s")
print(f"Mean presented FPS: {statistics.mean(rates):.2f}")
print(f"Min/max per full second: {min(rates)} / {max(rates)}")
print(f"Full seconds at or above 30 FPS: {sum(v >= 30 for v in rates)} / {len(rates)}")
print("Per-second frames:", ", ".join(map(str, rates)))
print(f"Full seconds at least 40 FPS: {sum(v >= 40 for v in rates)} / {len(rates)}")
print(f"Full seconds at least 45 FPS: {sum(v >= 45 for v in rates)} / {len(rates)}")
frame_intervals_ms = [(b - a) / 1e6 for a, b in zip(timestamps, timestamps[1:])]
print(f"Median presented frame interval: {statistics.median(frame_intervals_ms):.1f} ms")
print(f"95th-percentile interval: {statistics.quantiles(frame_intervals_ms, n=20)[-1]:.1f} ms")
