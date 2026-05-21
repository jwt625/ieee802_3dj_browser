# SNDR REF Evaluation and Data

## Page 1

SNDR REF Evaluation and Data


Richard Mellitz, Samtec



IEEE P802.3dj Task Force Plenary May 2025, New Orleans, LA





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 2

Supporters

❑John Calvin, Keysight
❑Mike Dudek, Marvel





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      2

## Page 3

Purpose

❑Provided and evaluate SNDR(ref) computation results for a collection
  of test fixture configurations





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      3

## Page 4

Agenda

❑Definition: dSNDR
❑Simplified Interpretation of SNDR(ref)
❑SNDRf(ref) Example Setup
❑Results
❑Summary





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      4

## Page 5

dSNDR is Specified For Transmitters

❑dSNDR applies to host and device transmitter
                          (𝑚𝑒𝑎𝑠)
     • 𝑑𝑆𝑁𝐷𝑅𝑖=                                                                                                       , equation (179-6)               𝑆𝑁𝐷𝑅𝑖    −𝑆𝑁𝐷𝑅𝑟𝑒𝑓𝑐𝑖
     • For “i”transmitter presets                                      (ci)
                                        (𝑚𝑒𝑎𝑠)
 ❑Both host and device measure 𝑆𝑁𝐷𝑅𝑖     with a test fixture
                      is computed for pulse responses computed from ❑𝑆𝑁𝐷𝑅𝑟𝑒𝑓(𝑐𝑖)
   cascading the test fixture s-parameters and specified package
   and/or added traces





 IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      5

## Page 6

Simplified Interpretation of SNDR(ref)

                                    2                               Preset (1) [0       0        0     1     0]
                                    𝜎𝑡𝑠                              Preset (2) [0       0        0     0.5   0]                        ൗ 2 )                     Preset (3) [0       0      -0.075  0.75  0]❑𝑆𝑁𝐷𝑅𝑟𝑒𝑓𝑐𝑖= 10𝑙𝑜𝑔10(                                    𝜎𝑡𝑛                       Preset (4) [0       0.05   -0.20   0.75  0]
                                                                                      Preset (5) [-0.025  0.075  -0.25   0.65  0]  …eq.179-10                                                             Preset (6) [0       0        0     0.75  0]
                                                                                       Table 179-8              sample filtered unequaled pulse (PRsampled)

                                          𝜎𝑡𝑠2 reduces to the power sum of sample filtered unequaled pulse
                                     response for all samples (see eq. 179-13)



                  (PRsampled)⊗TxFFE(ci)     2
                                      𝜎𝑡𝑛 reduces to the power sum of sample Tx FFE equalized pulse response
                                                        ൗ                                            𝑆𝑁𝑅𝑇𝑋10                                      times 10         for sample between –Dp to Np-Dp-1
                                 Power computed in time domain instead of theta domain (eq 179-15)





  IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      6

## Page 7

SNDR(ref) Example Setup



              COM reference                                         ComputeCOM reference                           0 mm,250mm,     Mated Test
                  package B: 30 mm and                                                     SNDR(ref)  transmitter                             400 mm PCB          Fixture
                   45 mm package                                                here


❑The experiment computed SNDR(ref) for a variety of reference hosts
  conditions cascaded with each of 64 posted MTF models
  (sekel_3dj_02_250)
    • Inclusive of required package and reference hosts
❑The die-to-die insertion loss ranged between 13.8 dB to 20 dB
❑COM was modified to compute and report SNDR(ref)


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      7

## Page 8

Preset (1) [0      0        0    1    0]
                                                                                          Preset (2) [0      0        0    0.5  0]
                                                                                          Preset (3) [0      0      -0.075 0.75 0]
                                                                                          Preset (4) [0      0.05   -0.20  0.75 0]Results                               The separation for preset(5) is               Preset (5) [-0.025 0.075  -0.25  0.65 0]
                                     correlated to package length                Preset (6) [0      0       0     0.75 0]





                                                                                                                      median    max-min
                                                                                                                    SNR_ref (1) dB       33.50        0.01
                                                                                                                    SNR_ref (2) dB       27.48        0.01
                                                                                                                    SNR_ref (3) dB       30.39        0.07
                                                                                                                    SNR_ref (4) dB       29.60        0.18
                                                                                                                    SNR_ref (5) dB       27.76        0.32
                                                                                                                    SNR_ref (6) dB       31.00        0.01





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      8

## Page 9

Summary

❑Implementation reflects what is in D1.5
❑Reference SNDR(ref) computed for a variety of setups and the
  specified presets
❑Variability bases on channel length and package is very small
Potential options
❑Option A: Can SNDR(ref) be replaced by a table of values?
❑Option B: Can we just use SNDR(meas) with passing values for each
  preset?





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      9

## Page 10

Thank You!





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force
