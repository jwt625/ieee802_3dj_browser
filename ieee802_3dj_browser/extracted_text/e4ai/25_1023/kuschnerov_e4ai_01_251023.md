# Feasibility study of 1.6T FR4 PAM4 transceivers

## Page 1

Feasibility study of 1.6T FR4 PAM4 transceivers
IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI Assessment

Maxim Kuschnerov, Tom Wettlin, Qirui Fang, Xiang Liu

Huawei Technologies

Oct 23 2025

## Page 2

448Gb/s PAM4 Rx sensitivity
1.6T FR4 needs an improvement of ~2dB

 Path to 448Gb/s per lane
 5
 • Rx sensitivity deteriorates by ~ 2dB vs. 224Gb/s
 4
 1.5dB theory, ~0.5dB implementation penalty 3
 Transmitter (min)
 [dBm] 2 1 Options to increase the link budget
 800G LR4 lane 0 • Higher laser power FWM analysis necessary /
 -1 800G FR4
 • Stronger FEC Latency, power trade-offs outer
 -2 800G FR4-500m
 • Higher Rx sensitivity Better PDs, Rx-SOA OMA -3

 -4
 Receiver (max)
 This contribution will analyze -5
 • CD tolerance, target grid, maximum distance -6
 0 1 2 3 4
 • FWM tolerance of higher laser power TDECQ / TECQ [dB]
 • Rx-SOA for higher sensitivity Published results of
 manufactured modules

 2

## Page 3

CD & wavelength grid

 3

## Page 4

448Gb/s PAM4 CD tolerance & grid
FR4 1km distance possible in a 10nm grid

 ITU-T G.652 specs
 4
 3
 2
 1 [ps/nm] 0
 1km -1 -2
 @
 -3
 CD -4
 -5
 -6 Useable 1260 1270 1280 1290 1300 1310 1320 1330 1340
 wavelength
 Wavelength [nm]
 10 range
 w/MLSE
 5
 1dB penalty [ps/nm] 0
 2km -5
 @
 LAN
 CD -10 10nm
 -15 CWDM4
 1260 1270 1280 1290 1300 1310 1320 1330 1340
 FFE+MLSE Wavelength [nm]

 Chirp4 management or optical dispersion compensation can extend the reach of the FR4

## Page 5

Tx: FWM tolerance

 5

## Page 6

SSMF’s ZDW Distribution
Modern (Bend-Insensitive) fiber allows more realistic modeling

 • Fiber characterization data (42K samples from single large vendor). The measured 𝜆0
 follows a near-Gaussian distribution centered at 1314.62 nm with a standard deviation of
 2.38 nm, estimated by maximum likelihood.
 • This ZDW6 distribution helps reduce the probability of getting the worst FWM effects.

## Page 7

1.6T FR4: FWM tolerance
FWM is limiting under worst case assumptions

• Maximum optical launch power per lane for 800G FR4
 with 226G/lane: 4.9dBm
 1.6Tb/s FR4 – 1km transmission
• Assessment of +1dBm / +2dBm increase per lane AOP Wavelength FWM penalty
• Baseline case: XXXX polarization alignment, DGD = 0ps [dBm] Lane @ 1% [dB]
 L0 0
 L1 0.19
 4.9
 L2 0.85
 𝜆0 from fiber data L3 0.22
 L0 0.01
 L1 0.32
 5.9
 L2 1.71
 L3 0.35
 L0 0.01
 L1 0.52
 6.9
 L2 3.89
 L3 0.59

 7

## Page 8

FWM mitigation via XYYX polarization alignment
Higher laser power becomes uncritical

 “XXXX” Polarization “XYYX” Polarization

 𝜆0 = 1311nm 𝜆0 = 1311nm

 •Under moderate polarization-mode dispersion (PMD), the “XYYX” polarization arrangement
 reduces the FWM penalty by ~10 times as compared to the worse case of “XXXX”

 8

## Page 9

Rx sensitivity: SOA

 9

## Page 10

Rx-SOA feasibility for 1.6T FR4
SOA could address FR4-10nm targeting OCS 8dB loss use case

 Shared SOA for 4

Receiver semiconductor optical amplifier (SOA)
• Acceptable noise figure (NF) ~ 6dB
 Rx
 DSP SOA• Limited gain of ~ 10dB (relaxes saturation power requirement to DEMUX
 operate in linear regime)
• Wider gain range for 10nm spacing FR4 receiver
• Ability to regulate gain to avoid Rx overload and compensate PDG
• Sufficiently low polarization dependent gain (PDG) of <3dB (see
 penalty curve on the right)

 o 35-40nm gain bandwidth for lower PDG are feasible (10nm grid)

 o >70nm for uncooled CWDM4 are possible for single polarization amplification and
 would require a polarization diversity amplifier at the Rx, which is not desired
Cost
• We believe that a Rx-SOA with the above specifications for a FR4-
 10nm use case can be a high yield component, evidenced by
 fabricated devices

 Constant output power SOA mode

 10

## Page 11

Rx sensitivity with SOA
Cost effective alternative for 1600CL for the 8dB OCS use case

 >5dB gain

 PD responsivity: 0.5A/W
 SOA NF = 6dB

 • >5dB SOA gain @ 0.5A/W PD sensitivity
 • A higher PD sensitivity improves the absolute sensitivity w/SOA at a lower relative SOA gain

 11

## Page 12

Conclusions
1.6T FR4 can address inside data center connectivity

 Reduced distance can still address all
Grid & Distance inside data hall fiber links w/OCS
• 1.6Tb/s FR4 PAM4 standard should support a wider range of material
 platforms (SOI, InP, TFLN, exotics) and designs (MZM, EAM, MRR)
• 1km transmission in a 10nm grid provides sufficient implementation
 margins with respect to CD
• 2km distance requires additional engineering (limited chirp range,
 optical CD compensation, etc.)
FWM
• Increasing the laser power by 2dB shouldn’t lead to noticeable FWM
 assuming polarization interleaving
OCS IMDD Coherent
• 8dB OCS use case could be addressed by improved sensitivity using
 a Rx-SOA or improved PDs
• Required Rx-SOA specifications should allow for a cost effective
 implementation (1 SOA shared over 4)

 welch_3dj_02a_2309.pdf
 12

## Page 13

Thank you

13
