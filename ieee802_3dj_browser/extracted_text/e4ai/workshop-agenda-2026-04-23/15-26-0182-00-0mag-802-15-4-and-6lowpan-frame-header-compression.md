# 802.15.4 and 6lowpan frame header compression

## Slide 1

Slide 
1
Phil Beecher (Wi-SUN Alliance)
Project: IEEE P802.15 Working Group for Wireless Personal Area Networks (WPANs)
Submission Title:
 [
802.15.4 and 6lowpan frame header compression 
] 
Date Submitted: 
[
16 April 2026 
] 
Source:
 [
Phil Beecher
] Company [
Beecher Communications Ltd / Wi-SUN Alliance
]
Address [
Hove, SE England
]
Voice:[], E-Mail:[
phil@beecher.co.uk
] 
Re:
 [
Liaison submission with 802.1, 802.3 
w.r.t.
 frame size reduction
]
 
Abstract:
 [
802.15.4 Frame header compression
]
Purpose:
 [Contribution under 802.15 
Liaison to 802.1, 802.3
]
Notice:
 This document has been prepared to assist the IEEE P802.15. It is offered as a basis for discussion and is not binding on the contributing individual(s) or organization(s). The material in this document is subject to change in form and content after further study. The contributor(s) reserve(s) the right to add, amend or withdraw material contained herein.
Release:
 The contributor acknowledges and accepts that this contribution becomes the property of IEEE and may be made publicly available by P802.15.

## Slide 2

IEEE 802.15.4g (SUN PHYs)· 6LoWPAN · Smart Utility / IoT Networking
Frame Header Size Reduction
with Short Addressing & 6LoWPAN
Extended analysis for 802.15.4g (
SUN PHYs) frames 
up to 2048 bytes
(MR-FSK · MR-OFDM · MR-O-QPSK PHY modes)
2047 B
SUN PHYs Max PSDU
12 B
MAC Hdr Saving
Yes ✓
IPv6 in 1 Frame
Slide 
2

## Slide 3

802.15.4g AMENDMENT: WHAT CHANGED
IEEE 802.15.4-2011 (Original)
Max PSDU
127 bytes
PHY layer
O-QPSK (2.4 GHz), BPSK (sub-GHz)
Data rate
250 kbps (2.4 GHz)
FCS
2 bytes (CRC-16)
PHY overhead
6 bytes (preamble+SFD+PHR)
MAC payload max
104 bytes (long addr)
IPv6 MTU fit?
NO — needs fragmentation
Target market
Personal area networks (PAN)
IEEE 802.15.4g-2012 Amendment
Max PSDU
2047 bytes
PHY layer
MR-FSK, MR-OFDM, MR-O-QPSK
Data rate
6.25 kbps – 800 kbps (MR-FSK)
FCS
4 bytes (CRC-32, default)
PHY overhead
~6–20 bytes (mode dependent)
MAC payload max
2016 bytes (long addr)
IPv6 MTU fit?
YES — 1280 B fits in one frame
Target market
Smart grid / Smart Utility Networks
Slide 
3

## Slide 4

802.15.4g FRAME STRUCTURE & OVERHEAD BREAKDOWN
PHY Layer (MR-FSK example)
Preamble
2–8 B
SFD
2 B
PHR (length field)
2 B
Total PHY overhead
~6–12 B
PSDU (payload)
≤2047 B
MAC Header Fields
Field
Long
Short
Save
Frame Control
2 B
2 B
—
Sequence Number
1 B
1 B
—
Dest PAN ID
2 B
2 B
—
Dest Address
8 B
2 B
6 B
Src Address
8 B
2 B
6 B
FCS (CRC-32)
4 B
4 B
—
TOTAL
25 B
13 B
12 B
✦ 12-byte header saving
Short addressing saves 12 bytes of MAC header vs long EUI-64 mode — from 21 B down to 9 B (FCF+Seq+DPAN+2×2B addr).
✦ IPv6 MTU in one frame!
The full 1280-byte IPv6 minimum MTU fits comfortably in a single 4g frame with either addressing mode. No fragmentation needed.
✦ CRC-32 costs 2 extra bytes
802.15.4g defaults to 4-byte CRC-32 (vs 2-byte CRC-16 in original). This partially offsets the gain from the larger frame.
Slide 
4

## Slide 5

802.15.4g MAC FRAME HEADER STRUCTURE
Frame Control Field (16 bits — 2 bytes)
Frame
Type
3b
Sec
En
1b
Frm
Pend
1b
AR
1b
PAN ID
Comp
1b
Rsv'd
3b
Dest
Addr
Mode
2b
Frame
Ver
2b
Src
Addr
Mode
2b
Bits [15:13]
Bits [3:2] / [1:0]
Frame Type [2:0]: 
000=Beacon 001=Data 010=Ack 011=MAC Cmd 100=Multipurpose
Dest/Src Addr Mode: 
00=None 10=Short (16-bit) 11=Extended (EUI-64)
PAN ID Compression: 
1 = Src PAN ID omitted when same as Dest PAN
Frame Version [1:0]: 
00=802.15.4-2003 01=2006 10=2015 (4g uses 2015)
Complete 802.15.4g MAC Frame — Schematic (not to scale)
FCF
2 B
Seq
1 B
Dest
PAN
2 B
Dest Address
EUI-64 — 8 B
Src Address
EUI-64 — 8 B
Aux Sec
Hdr (opt)
Payload ← up to 2016 B
FCS
4 B
Long (EUI-64) — 25 B total overhead, 2016 B payload
FCF
2 B
Seq
1 B
Dest
PAN
2 B
Dest
16-bit
2 B
Src
16-bit
2 B
Aux Sec
Hdr (opt)
Payload ← up to 2028 B
FCS
4 B
Short (16-bit) — 13 B total overhead, 2028 B payload (+12 B freed vs long)
⚠ Header fields enlarged for readability — payload is ~99% of frame
MAC control (FCF, Seq)
PAN ID
Long address (EUI-64)
Short address (16-bit)
Payload
FCS (CRC-32)
Aux Security Header (optional)
Slide 
5

## Slide 6

SHORT ADDRESSING MODE: MAC HEADER COMPARISON
LONG MODE (EUI-64) — 802.15.4g
Frame Control Field
2 B
Sequence Number
1 B
Dest PAN ID
2 B
Dest Address (EUI-64)
8 B
Src Address (EUI-64)
8 B
FCS (CRC-32)
4 B
Total overhead
25 B
Leaves 2016 B for IP payload
SHORT MODE (16-bit) — 802.15.4g
Frame Control Field
2 B
Sequence Number
1 B
Dest PAN ID
2 B
Dest Addr (short)
2 B
Src Addr (short)
2 B
FCS (CRC-32)
4 B
Total overhead
13 B
Leaves 2028 B for IP payload
Short addressing saves 12 bytes of MAC header per frame
Note: With PAN ID compression enabled (Frame Control bit), Src PAN ID is suppressed — saving a further 2 bytes when src PAN = dest PAN.
Slide 
6

## Slide 7

6LoWPAN IPHC: IPv6 HEADER COMPRESSION IN A 4g CONTEXT
Why IPHC Still Matters at 4g Frame Sizes
Even with 2028-byte capacity, the 
48-byte IPv6+UDP overhead
 still consumes bandwidth that IPHC can reclaim. In large sensor networks transmitting frequent small telemetry, these bytes add up to significant channel time.
Game-Changer: No Fragmentation for IPv6 MTU
With 4g's 2047-byte PSDU, the full IPv6 minimum MTU of 
1280 bytes
 fits in a single frame — eliminating 6LoWPAN fragmentation entirely for typical application payloads. This removes reassembly state, timers, and the risk of datagram loss from a single missing fragment.
Mesh & Hop-by-Hop Savings
Each intermediate hop in a mesh still forwards full frames — IPHC savings per frame are multiplied by hop count.
Header Field
Raw
IPHC
Note
IPv6 Version (4 bits)
½ B
0 B
Constant, elided
Traffic Class + Flow Label
3½ B
0 B
Elided when=0
Payload Length
2 B
0 B
From MAC frame
Next Header
1 B
1 bit
Encoded in IPHC
Hop Limit
1 B
2 bits
3 common values
Source Address (128 bit)
16 B
0 B
Derived from MAC
Destination Address (128 bit)
16 B
0 B
Derived from MAC
UDP Source Port
2 B
4 bits
NHC compressed
UDP Dest Port
2 B
4 bits
NHC compressed
UDP Length
2 B
0 B
Elided
UDP Checksum
2 B
0 B
Elided (optional)
TOTAL (IPv6 + UDP)
48 B
~2–6 B
Best-case IPHC
Slide 
7

## Slide 8

USABLE PAYLOAD CAPACITY: FOUR CONFIGURATIONS COMPARED
BASELINE · 802.15.4 (127 B)
Long Addressing + Full IPv6/UDP
50
bytes payload
39.4% efficiency
PHY: 6 B MAC: 21 B
FCS: 2 B IP/UDP: 48 B
IMPROVED · 802.15.4 (127 B)
Short Addr + 6LoWPAN IPHC
104
bytes payload
81.9% efficiency
PHY: 6 B MAC: 9 B
FCS: 2 B IP/UDP: 6 B
4g STANDARD · 802.15.4g (2047 B)
Long Addressing + Full IPv6/UDP
1968
bytes payload
96.1% efficiency
PHY: 6 B MAC: 21 B
FCS: 4 B IP/UDP: 48 B
4g OPTIMISED · 802.15.4g (2047 B)
Short Addr + 6LoWPAN IPHC
2022
bytes payload
98.8% efficiency
PHY: 6 B MAC: 9 B
FCS: 4 B IP/UDP: 6 B
802.15.4g + Short Addr + IPHC yields 2022 B vs original 56 B baseline — a 36× increase in usable payload per frame
Slide 
8

## Slide 9

FRAGMENTATION ELIMINATED: FRAMES REQUIRED VS PAYLOAD SIZE
App Payload
Orig Long+IPv6
Orig Short+IPHC
4g Long+IPv6
4g Short+IPHC
Frame Saving
50 B
1
1
1
1
—
100 B
2
1
1
1
−1 (−50%)
256 B
5
3
1
1
−4 (−80%)
512 B
10
5
1
1
−9 (−90%)
1024 B
19
10
1
1
−18 (−95%)
1280 B
23
12
1
1
−22 (−96%)
1500 B
27
14
1
1
−26 (−96%)
2000 B
36
19
1
1
−35 (−97%)
Teal shading = 4g fits in 1 frame where original needed multiple · Frame saving = Orig Long vs 4g Short+IPHC
Slide 
9

## Slide 10

ON-AIR TIME & CHANNEL EFFICIENCY (MR-FSK 100 kbps)
On-Air Time to Deliver 1280-byte Application Payload (100 kbps MR-FSK)
234 ms
23 frames
Original 802.15.4
Long Addr + IPv6/UDP
122 ms
12 frames
Original 802.15.4
Short Addr + 6LoWPAN
164 ms
1 frame
802.15.4g
Long Addr + IPv6/UDP
164 ms
1 frame
802.15.4g
Short Addr + 6LoWPAN
Config comparison
Original 802.15.4 Long Addr + IPv6/UDP
23 frames · 234 ms · 2921 bytes on air
Original 802.15.4 Short Addr + 6LoWPAN
12 frames · 122 ms · 1524 bytes on air
802.15.4g Long Addr + IPv6/UDP
1 frame · 164 ms · 2047 bytes on air
802.15.4g Short Addr + 6LoWPAN
1 frame · 164 ms · 2047 bytes on air
⚡ Battery
MR-FSK 100 kbps: 4g short-mode uses 1 frame vs 23 original frames for 1280B → 23× less TX energy.
📡 Throughput
Channel utilisation drops dramatically: 1 frame of 2047B vs 23 frames of 127B clears the channel faster.
🔁 Retries
Fewer frames = fewer ACKs needed = lower probability of a retry storm under heavy load.
🕒 Latency
Single-frame delivery eliminates reassembly delay entirely — critical for real-time metering data.
Slide 
10

## Slide 11

802.15.4g PHY MODES: DATA RATES, FRAME SIZES & OVERHEAD
PHY Mode
Freq Band
Data Rates
Max PSDU
SHR+PHR
Net MAC cap (short+IPHC)
MR-FSK
Sub-GHz
(863–928 MHz)
6.25–400 kbps
2047 B
4–20 B
2022 B
MR-OFDM
Sub-GHz
(863–928 MHz)
50–800 kbps
2047 B
6–8 B
2020 B
MR-O-QPSK
Sub-GHz
2.4 GHz
12.5–1000 kbps
2047 B
4–6 B
2022 B
O-QPSK
2.4 GHz
250 kbps
127 B
6 B
110 B
(with IPHC)
BPSK
Sub-GHz
20/40 kbps
127 B
12–40 B
98 B
(with IPHC)
802.15.4g MR-PHY modes (teal rows) all support the same 2047-byte PSDU, enabling single-frame IPv6 1280-byte MTU delivery across sub-GHz smart utility bands. Net MAC capacity assumes short addressing + 6LoWPAN IPHC + 4-byte CRC-32.
Slide 
11

## Slide 12

IMPLEMENTATION CONSIDERATIONS FOR 802.15.4g + 6LoWPAN
Short Address Management
▸ 
PAN Coordinator assigns 16-bit addresses — max 65,534 nodes per PAN
▸ 
Must handle address reuse after node departure or battery-flat events
▸ 
PAN ID compression bit (Frame Control) eliminates Src PAN if same PAN
▸ 
In large SUN deployments, consider multiple PANs with a backbone router
6LoWPAN in 802.15.4g Context
▸ 
Fragmentation rarely needed: 2028-byte cap >> 1280-byte IPv6 MTU
▸ 
IPHC context tables still needed for address compression (RFC 6775 ND)
▸ 
Mesh Addressing Header adds 4–8 bytes: still negligible at 4g frame sizes
▸ 
6LoWPAN-ND preferred over standard NDP to limit multicast flooding
CRC-32 & PHY Overhead
▸ 
Default 4g FCS is 4 bytes (CRC-32) vs 2 bytes (CRC-16) in original 15.4
▸ 
CRC-16 option exists in 4g but rarely used — check interoperability
▸ 
PHY preamble length varies by MR-FSK mode (2–8 bytes SHR)
▸ 
Factor PHY overhead into payload calculations — mode-dependent
Stack & Protocol Checklist
▸ 
Enable MR-FSK/OFDM/O-QPSK PHY in radio driver for 4g operation
▸ 
Set MAC max frame size to 2047 in MLME-SET / PIB attribute
▸ 
Enable IPHC (RFC 6282) + ND context distribution (RFC 6775)
▸ 
Verify CoAP/DTLS/application layers handle larger MTU correctly
Slide 
12
Slide 
12

## Slide 13

SUMMARY & KEY TAKEAWAYS
802.15.4g + Short Addressing + 6LoWPAN
2047 B
Max 4g PSDU
(vs 127 B original)
12 B
MAC header saving
(short vs long addr)
36×
Payload increase
(baseline → 4g optimised)
802.15.4g extends the PSDU to 2047 bytes across MR-FSK, MR-OFDM and MR-O-QPSK PHY modes — designed for smart utility networks
Short 16-bit addressing saves 12 bytes per frame MAC header (EUI-64 removed: 16 B → 4 B addrs, offset by +2 B CRC-32 vs CRC-16)
6LoWPAN IPHC eliminates 42–46 bytes of IPv6+UDP overhead — still highly valuable even at 4g frame sizes for dense telemetry traffic
Critical: the full 1280-byte IPv6 MTU fits in a single 4g frame — fragmentation is eliminated for virtually all application payloads
For 1280-byte payload delivery: original 802.15.4 needed 23 frames; 4g short+IPHC delivers it in 1 frame — 23× fewer transmissions
IEEE 802.15.4-2011 · IEEE 802.15.4g-2012 · RFC 4944 · RFC 6282 · RFC 6775
Slide 
13
