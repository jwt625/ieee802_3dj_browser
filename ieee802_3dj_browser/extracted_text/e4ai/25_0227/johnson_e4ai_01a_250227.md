# 400 Gbps Optical Transmission Simulations

## Page 1

400Gbps optical
 transmission simulations

 John Johnson, Broadcom

 Feb. 27, 2025

 IEEE 802.3 NEA Ethernet Interconnect for AI Assessment,
02/27/25
 johnson_E4AI_01a_250227

## Page 2

Introduction

• Electrical and optical modulation formats for 400G/lane Ethernet are being
 extensively discussed in the industry.
 • There is benefit to having the same modulation format for electrical and optical sub-links,
 including enabling un-retimed interfaces, at least for low loss (CPO/NPO).
 • Despite reduced SNR, lower baud PAM-6 is better matched with the high loss of electrical
 links, but additional noise sources make optical PAM-6 less attractive than PAM-4 for optics.
 • The lower baud rate of PAM-6 reduces sensitivity to polarization mode and chromatic
 dispersion in the optical fiber (PMD and CD), which may be beneficial.
• Optical transmission simulations were performed for 226 Gb/s (for reference) and
 452 Gb/s signals with PAM-4 and PAM-6 modulation over a range of CD to:
 • Compare RX sensitivity and BER performance over chromatic dispersion
 • Determine the usable wavelength range for WDM PMDs
• Additional simulations without dispersion were done to explore the sensitivity of
 400G performance to transmitter bandwidth, RIN and jitter.

 IEEE 802.3 NEA Ethernet Interconnect for AI Assessment,
02/27/25 2
 johnson_E4AI_01a_250227

## Page 3

Simulation setup defaults

 An Inner FEC similar to 802.3dj is
 assumed for the 400G PMDs.
 • PAM-4: 226 GBaud
 • PAM-6: 174.8 GBaud
 • “Pre-FEC” BER = 4.8e-3 TECQ/TDECQ (PAM-4 only)
 B/2 BT4 with 15 tap FFE
 Target SER = 9.6e-3

 215 PAM-M symbols
PAM-M coder: 16 samples/symbol
PRBS23
Rise time = 0.1 UI CW Laser:
Current noise = 10pA/Hz Linewidth = 10MHz SM Fiber:
TX_Jrms = variable TX_RIN = variable Dispersion = variable

 PIN Receiver: FFE: Linear RX:
 TX Lowpass Filter: EA Modulator:
 Thermal noise = 25pA/Hz Taps = 15 (5 pre) Chi^2 estimation
 4th order Bessel Polynomial fit to
 BT4 lowpass filter
 TX_BW = variable measured extinction data
 RX_BW = variable
 Chirp = 0.5
 Ideal clock recovery

 IEEE 802.3 NEA Ethernet Interconnect for AI Assessment,
 02/27/25 3
 johnson_E4AI_01a_250227

## Page 4

TX_BW = 65 GHz 113 GBaud PAM-4 TX_RIN = -150 dB/Hz
 TX_Jrms = 0.035 UI
 RX_BW = 65 GHz
 Post-FFE eyes

 0
 ps/nm

 -22
ps/nm At 3.59 dBm

 +8
ps/nm
 CD (ps/nm) at +1dB RS at 1e-6 floor
 Min -23.1 -22.1
 BER “floor” Max 7.7 12.0

 IEEE 802.3 NEA Ethernet Interconnect for AI Assessment,
 02/27/25 4
 johnson_E4AI_01a_250227

## Page 5

TX_BW = 65 GHz 87.4 GBaud PAM-6 TX_RIN = -150 dB/Hz
 TX_Jrms = 0.035 UI
 RX_BW = 65 GHz
 Post-FFE eyes

 0
 ps/nm

 At 3.59 dBm

 -26
ps/nm

 +10
ps/nm
 CD (ps/nm) at +1dB RS at 1e-6 floor
 Min -26.5 -12.6
 Max 9.8 6.9

 IEEE 802.3 NEA Ethernet Interconnect for AI Assessment,
 02/27/25 5
 johnson_E4AI_01a_250227

## Page 6

TX_BW = 110 GHz 226 GBaud PAM-4 TX_RIN = -150 dB/Hz
 TX_Jrms = 0.035 UI
 RX_BW = 110 GHz
 Post-FFE eyes

 0
 ps/nm

 -5.5
ps/nm At 3.59 dBm

 +1.5
ps/nm
 CD (ps/nm) at +1dB RS at 1e-6 floor
 Min -5.6 -5.4
 Max 2.0 2.8

 IEEE 802.3 NEA Ethernet Interconnect for AI Assessment,
 02/27/25 6
 johnson_E4AI_01a_250227

## Page 7

TX_BW = 90 GHz 174.8 GBaud PAM-6 TX_RIN = -150 dB/Hz
 TX_Jrms = 0.035 UI
 RX_BW = 90 GHz
 Post-FFE eyes

 0
 ps/nm

 At 3.59 dBm

 -26
ps/nm

 +10
ps/nm
 CD (ps/nm) at +1dB RS at 1e-6 floor
 Min -8.3 -2.4
 Max 2.7 0.3

 IEEE 802.3 NEA Ethernet Interconnect for AI Assessment,
 02/27/25 7
 johnson_E4AI_01a_250227

## Page 8

CD tolerance comparison

 • 400G sensitivity is degraded ~2 dB relative to 200G.
 • PAM-6 sensitivity is degraded ~2 dB relative to PAM-4.
 • PAM-6 CD tolerance at 1dB penalty is slightly wider than PAM-4
 • 200G PAM-6 has narrower CD range for BER floor < 1e-6 than 200G
 PAM-4 but has similar BER at low dispersion.
 • 400G PAM-6 BER floor is degraded ~3 orders relative to 400G PAM-4
 at low dispersion but has wider CD tolerance at 1e-4.

 IEEE 802.3 NEA Ethernet Interconnect for AI Assessment,
02/27/25 8
 johnson_E4AI_01a_250227

## Page 9

CD-limited WDM wavelength range

 Usable 4-lane WDM range

 Fiber Required wavelength range 87.4G 113G 174.8G 226G
 length
 PAM-6 PAM-4 PAM-6 PAM-4 Grid spacing 4x Grid (km) Grid
 (nm) spacing (nm) 0.5 90.0 90.0 90.0 90.0
 20 nm 20 73 1 90.0 90.0 73.4 54.8
 2 90.0 90.0 37.2 17.7 10 nm 10 40
 3 80.7 72.2 18.2 5.1
 800 GHZ 4.58 18.32
 4 70.9 59.9 8.5 -1.5
 400 GHz 2.29 9.16 5 55.9 44.3 2.7 -5.4
 200 GHz 1.14 4.58 6 43.4 33.7 -1.2 -8.0

 • 500 m supports 400G on CWDM 20 nm grid wavelengths
 • 2 km supports 400G on 800GHz grid for PAM-6 and 400GHz grid for PAM-4
 • Tighter fiber specs could enable 400G PAM-4 on 800 GHz grid
 • These wavelength plans are almost entirely within the zero-dispersion
 wavelength range, so four-wave mixing impairment is possible.
 • At 4 km for PAM-4 and 6 km for PAM-6, there is no wavelength that
 supports even single channel 400G. LR PMDs will be coherent.
ITU-T G.652 Appendix-I CD model: M=1, Q=99.99%
 IEEE 802.3 NEA Ethernet Interconnect for AI Assessment,
 02/27/25 9
 johnson_E4AI_01a_250227

## Page 10

226 GBaud PAM-4 B2B TX sensitivity

RX BW = 110 GHz RX BW = 110 GHz RX BW = 110 GHz RX BW = 110 GHz
TX BW = 110 GHz TX BW = 110 GHz RIN = -155 dB/Hz Jrms = 0.03 UI

 • 226 GBaud PAM-4 BER floor is ~ 1e-12 with reasonable RIN = -155 dB/Hz and Jrms = 0.03 UI
 • BER floor is sensitive to Jrms, but ultra-low jitter will be difficult to achieve at 400G.
 • RX sensitivity is moderately improved by higher TX BW, lower RIN and lower Jrms

 IEEE 802.3 NEA Ethernet Interconnect for AI Assessment,
 02/27/25 10
 johnson_E4AI_01a_250227

## Page 11

174.8 GBaud PAM-6 B2B TX sensitivity

RX BW = 90 GHz RX BW = 90 GHz RX BW = 90 GHz RX BW = 90 GHz
TX BW = 90 GHz TX BW = 90 GHz RIN = -155 dB/Hz Jrms = 0.03 UI

 • At nominal conditions of RIN = -155 dB/Hz and Jrms = 0.03 UI, BER floor is 4 orders higher than PAM-4
 • BER floor is sensitive to Jrms, but ultra-low jitter will be difficult to achieve at 400G.
 • RX sensitivity is moderately improved by higher TX BW, lower RIN and lower Jrms

 IEEE 802.3 NEA Ethernet Interconnect for AI Assessment,
 02/27/25 11
 johnson_E4AI_01a_250227

## Page 12

Discussion

• Despite the lower baud rate, the 400G PAM-6 CD tolerance and usable WDM wavelength
 range is only slightly better than 400G PAM-4
 • Both modulation formats support 20 nm CWDM wavelengths over 500 m
 • PAM-6 supports four 800 GHz LAN-WDM wavelengths over 2 km
 • PAM-4 could support 800 GHz LAN-WDM wavelengths over 2 km with tighter fiber specifications
 • 400G per lane IM-DD is not practical even for single wavelength beyond ~ 4 km
• Optical transmission simulations of 400G PAM-4 and PAM-6 signals largely replicate the
 differences expected based on first principles.
 • PAM-6 RX sensitivity is ~2 dB higher than PAM-4
 • PAM-6 BER floor performance is 3-4 orders worse at similar RIN and TX jitter
 • DFE or MLSD may improve PAM-6 RX performance, but error bursts need to be studied
 • TX bandwidth has a relatively small impact on performance in either case
 • Jitter will be a major challenge for either modulation format
• Overall, the slightly better CD tolerance of lower PAM-6 baud rate doesn’t outweigh the
 more serious consequences of reduced SNR resulting in higher RX sensitivity and BER.

 IEEE 802.3 NEA Ethernet Interconnect for AI Assessment,
02/27/25 12
 johnson_E4AI_01a_250227

## Page 13

Thank you

 IEEE 802.3 NEA Ethernet Interconnect for AI Assessment,
02/27/25 13
 johnson_E4AI_01a_250227
