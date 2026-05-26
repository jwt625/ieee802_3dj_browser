# High performance OSFP interconnect channel study with advanced equalization at NEA data-rates

## Page 1

IEEE 802.3 NEA - Ethernet for AI Assessment:
High performance OSFP interconnect channel study with advanced
equalization at NEA data-rates

Version 1.0a: May 29, 2025

Author: John Calvin [Keysight Technologies]

Co-Authors: Hadrien Louchet, Luis Boluna

Abstract: The progression to NEA AI data-rates is pushing the limits of existing P802.3dj channel capabilities. This
study examines an exitance proof around an “exceptional” 1.6Tbps OSFP MTF unit and proposes new CDF based
compensation/equalization methods to move past the bandwidth restrictions.

 IEEE 802.3 NEA Channels 1

## Page 2

Reference material:

Wilder Technologies 06-Mar-2025 : Suggested MTF ILdd fitted reference line, limit lines and associated equations
for Annex 179B
File: OSFP1p6T_Mated_File_HCB-WT29563_MCB-WT29796_RX5.s4p

Samtec 23-April-2025 : Measured 400 Gb/s per lane channel files:
File: 1001_L2_80mm_IL_J6-1_J5-1_J6-2_J5-2.s4p

 IEEE 802.3 NEA Channels 2

## Page 3

X O

IEEE 802.3 NEA Channels 3

## Page 4

425Gb/ Electrical – Equalizer Investigation

 Matlab post processing

 • PR-MLSD
 • SER

 PR-MSLD
 Important note Two Gain stage CTLE 1-Tap DFE • 15-Tapadditionpre-shapingto 22-Tap FFE)filter (in
 • No input referred • 1-transistion memory
 noise (eta_0=0) • Trellis length: 10 symbols 22-Tap FFE
 • SNR does not
 degrade after the
 channel

 FFE & DFE are co-optimized (pulse Response & MMSE)

 IEEE 802.3 NEA Channels 4

## Page 5

425Gb/ Electrical - Investigation

 • PAM4 results

 425Gb/s PAM4 SER - 212.5Gbd PAM4
 1.E-05 1.E-04 1.E-03 1.E-02 1.E-01 • CTLE+FFE not capable of equalizing the
 signal
 • CTLE+PR-MLSD has slightly better
 80mm20cmChannelcable performance than CTLE+FFE+DFE
 • Operation below KP4 FEC Threshold is
 possible but no margin
 KP4
 • Operation below 1E-5 BER not possible
 1mm OSFP MTF
 → We hit a fundamental limitation for
 PAM4 (BTB SER < 1e-6)

 FFE DFE PR-MLSD

 IEEE 802.3 NEA Channels 5

## Page 6

425Gb/ Electrical - Investigation

 • PAM6 results

 SER - 170Gbd PAM6 425Gb/s PAM6
 1.E-05 1.E-04 1.E-03 1.E-02 1.E-01 • No significant improvement using DFE/MLSE
 vs FFE → why?
 • Operation below KP4 FEC Threshold is 80mm20cmChannelcable
 possible only for one channel
 • Operation below 1E-5 BER not possible
 KP4

 1mm OSFP MTF
 → In PAM6 Channel Capacity is limited
 by SNR (BTB SER = 3e-5)
 FFE DFE PR-MLSD

 IEEE 802.3 NEA Channels 6

## Page 7

425Gb/ Electrical - Investigation

 • Improvements on the equalizer side are possible

 SER - 212.5Gbd PAM4 Current setting far from optimal
 1.E-05 1.E-04 1.E-03 1.E-02 1.E-01 • CTLE/FFE/DFE and sampling time probably
 not optimum
 Further improvement 80mm20cmChannelcable
 • Combining CTLE/FFE/DFE followed by
 PR-MLSD enables almost one order of SER SER KP4
 magnitude in BER (is MLSD mitigating 2E-5 3E-5 DFE burst behavior, tbd) 1mm OSFP MTF
 → Good chances that improvements to
 capacity are possible given a static sub-
 Nyquist channel given advanced CDF PR-MLSD DFE+MLSD
 domain and partial response-based
 equalization.

 IEEE 802.3 NEA Channels 7

## Page 8

Conclusions

• The utility of symbol wise EQ methods such a FFE does not work well in Sub-
 Nyquist applications and ends up amplifying a lot of exactly what you don’t’
 want which is noise
• A PR-MLSD system that is a “sequence wise” equalizer rather than a “symbol
 wise” as previously illustrated with the FFE. We can just exceed the KP4
 theoretical SER limit but without much margin.
• MLSD evaluates entire symbol sequences using metrics like Euclidean
 distance or likelihood ratios, effectively resolving ISI patterns that span multiple
 symbols. This is critical when bandwidth limitations create long-tail impulse
 responses that FFE/DFE cannot equalize
• Partial-response based CDF Equalization
 • (1+αD) MLSD: minimal energy beyond fNyquist
 • (1+D) MLSD: no energy beyond fNyquist

 IEEE 802.3 NEA Channels 8

## Page 9

Thank you

 IEEE 802.3 NEA Channels 9

## Page 10

Backup

 With FDI Mux (Tx is clean, 130GHz TX BW)
 FFE DFE MLSD DFE+MLSD
 Wilder 2.00E-01 5.00E-04 9.00E-03 1.00E-04
 Samtec 7.00E-02 2.00E-04 1.00E-04 <5e-5
 Kocsis 7.00E-02 1.00E-04 1.00E-04 <5e-5

 With Balun (Tx is strongly bandwidth limited (85GHz) )
 FFE DFE MLSD DFE+MLSD
 Wilder 2.00E-01 4.00E-02 1.50E-01 5.00E-04
 Samtec 1.00E-01 2.50E-02 9.00E-02 2.00E-03
 Kocsis 1.00E-01 2.00E-02 7.00E-02 7.00E-04

 IEEE 802.3 NEA Channels 10
