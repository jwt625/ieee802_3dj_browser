# Enabling ILT Presets for Optical PMDs

## Page 1

Enabling ILT Presets for Optical PMDs
                  (Addressing comments 377)




                     Ali Ghiasi - Ghiasi Quantum/Marvell





                          IEEE 802.3dj Plenary Meeting
                              Madrid, Spain


                                     July 28, 2025

## Page 2

Supporter


Marco Mazzini – Cisco
Roberto Rodes – Coherent
Ahmad El-Chayeb – Keysight Technologies





Presets/A. Ghiasi                                                       IEEE 802.3dJ Task Force                                                            2

## Page 3

Overview


Benefit of enabling ILT Presets for optics
Overshoot is crude and doesn’t result in optimum BER
Pro and cons of method to mitigate block BER
Current clause 178B ILT
Propose clause 178B ILT enabling Presets for optics
Summary.





Presets/A. Ghiasi                                                       IEEE 802.3dJ Task Force                                                            3

## Page 4

Benefit of Enabling Presets for Optics

Sometime transmitter with TX FIR settings resulting in TDECQ>3.4 dB produces better block BER
   – With increasing overshoot waveform non-linearity increases and TDECQ not incorporating effects of
      compression and ENOB will not show actual penalty is increasing
           •  Also enabling 1 TDFE will mitigate the need for higher overshoot
           • Adding a separate linearity test by using linear pulse fit is another option
Optionally enable OLT Presets ghiasi_3dj_01_2311 O1 and allow TDECQ for non-default presets
   to have + 1 dB excursion
   – Receiver starts with default setting “Preset1” then cycle through Preset2 to Preset6
           • Preset1 is compliant to TDECQ≤3.4 dB and Functional Receiver or just compliant to Block TDECQ
           •  Preset 2-6 only only need to pass with Functional Receiver
   –  ILT receiver picks the best Preset or goes back to default Preset1.





     Presets/A. Ghiasi                                                        IEEE 802.3dj Task Force                                                            4

## Page 5

TDECQ Decreases with Increasing Overshoot

But increasing overshoot and non-linearity may also introduce block errors
    – rodes_3cu_adhoc_030520_v2 show effect of overshoot and TDECQ
    –  It is not unusual to see some transmitter with >3.4 dB TDECQ with less overshoot to perform better with
      200G DSP receiver that have DFE and optional MLSE
    –  Presets allow to have non-default setting with less overshoot and more linear waveform than may result in
        better block BER
    –  Preset can also be used for different optimization for short/long links with higher CD.





Presets/A. Ghiasi                                                        IEEE 802.3dj Task Force                                                            5

## Page 6

Pro and Cons of Various Method to Mitigate Block Errors

Some may have given up on TDECQ because some compliant transmitters may fail block BER
  and in some cases transmitters with higher TDECQ may have better block BER
   – TDECQ is doing what it should do but can be enhanced and any other test will have it’s own limitation
             •  Mazzini OIF 2024.449.02 raised issue is due to bandlimited RJ that affect certain blocks unproportionally
             •  chayeb_3dj_01_2505 raised issue with weird tap settings affecting certain DSP Timing Recover (TR) but TDECQ doesn’t
             incorporate a TR
             • TDECQ doesn’t include any compression or ENOB effects and given overshoot drives TDECQ lower while making signal
          more non-linear may degrade BER of DSP receiver!

3 Key Issues Issues    J3U/JRMS  Phase noise       Linearity       Limiting     Adding DFE      Hardware     Block/Enhanced     Adding ILT
                            measurement   Test/Reduce   Weird Taps                    Functional RX       TDECQ           Presets
                                              Overshoot

Mazzini Raised Issue     No        No         No         No         No              Yes               Yes           No
Passing TDECQ but
failing Block BER

Chayeb Raised Issue     No        No         No            Yes         No          Maybe          No           No
Passing TDECQ fail
block BER

TDECQ>3.4 dB has      No        No             Yes         No        Maybe        Maybe          No               Yes
Better block BER

   Presets/A. Ghiasi                                                       IEEE 802.3dJ Task Force                                                            6

## Page 7

Current Clause 178B ILT

Current copper E1 and optics O1 ILT capabilities





Presets/A. Ghiasi                                                       IEEE 802.3dJ Task Froce                                                            7

## Page 8

Enabling Preset for Optical O1 PMDs

ILT already supports Presets and enabling optional Presets for O1 PMDs is straight forward as shown below:



         Table 178B-3 Control field O1 supporting optional Presets                                      Table 178B-5 Status field O1 supporting Presets

Bit(s)           Name                                      Description                                                                             Bit(s)           Name                                     Description

15:14               Reserved                                 Transmit as 0, ignore on receipt                                       15                   Receiver ready                         1 = Training is complete and the receiver is ready for data
                                                                                                                                                                              0 = Request for training to continue
13:11                     Initial condition request (new item to       13 12 11
                    support Preset)                        1 1  1 = Reserved                                                 14                     ILT                                       Transmit as 1
                                                       1  0 1 = Preset 6
                                                       1  1  0 = Preset 5                                                       13:12                 Training pattern status                  13 12
                                                       1  0  0 = Preset 4                                                                                                        1  1 = free-running PRBS31
                                                       0  1  1 = Preset 3                                                                                                        1  0 = Reserved
                                                       0  1  0 = Preset 2                                                                                                        0  1 = free-running PRBS13
                                                       0  0 1 = Preset 1                                                                                                        0  0 = synchronous PRBS13
                                                       0  0  0 = Reserved
                                                                                                                                    11:10               Modulation and precoding status          9 8
10                 Continue training                       1 = Continue training                                                                                                      1 1 = PAM4 with precoding
                                                       0 = Switch to data when training is completed                                                                                  1 0 = PAM4 without precoding
                                                                                                                                                                              0 1 = Reserved
9:8                 Modulation and precoding request         9 8                                                                                                                    0 0 = PAM2
                                                       1 1 = PAM4 with precoding
                                                       1 0 = PAM4 without precoding                                       9                    Receiver frame lock                     1 = Frame boundaries identified
                                                       0 1 = Reserved                                                                                                           0 = Frame boundaries not identified
                                                       0 0 = PAM2
                                                                                                                       8                           Initial condition status (new item to        1 = Updated
                                                                                                                                                         support Preset)                        0 = Not updated7                    Preset Supported (needed only if support    0 = Preset not supported
                      of Preset is Optional)                    1 = Preset supported                                                                                                                       7                      Parity                                 Even parity bit

6:5                   Training pattern request                 6 5                                                                                                                                              6:0                 Reserved                                 Transmit as 0, ignore on receipt
                                                       1 1 = free-running PRBS31
                                                       1 0 = Reserved
                                                       0 1 = free-running PRBS13
                                                       0 0 = synchronous PRBS13

4:0                 Reserved                                 Transmit as 0, ignore on receipt





       Presets/A. Ghiasi
                                                                               IEEE 802.3dj Task Force                                                            8

## Page 9

Summary


Current TDECQ reference receiver doesn’t incorporate effects such as compression and
  ADC ENOB, and there is no penalty for degradation due to non-linearities
   – With TDECQ improving with increasing overshoot often drives link to lower TDECQ which may not
        result optimum block BER
Enabling ILT O1 PMDs Presets is straight forward and control field 7 is used to advertise
   optional Presets
   – With Presets enabled for O1 Preset1 is compliant to TDECQ≤3.4 dB and Functional Receiver or
        just compliant to Block TDECQ
           •  Preset 2-6 only need to pass with Functional Receiver
           •  ILT receiver picks the best Preset or goes back to default Preset1
   –  It is up to manufacture how to program Preset 2-6 and for what effects
           •  Presets for DR optics may include different pre-emphasis settings, inner/outer eye adjustment , etc.
           •  Preset for FR4/LR optics may may include different pre-emphasis settings, +/- chirp adjustment, etc.


                                                                       IEEE 802.3dJ Task ForcePresets/A. Ghiasi                                                                                                                              9

## Page 10

Thank you





Presets/A. Ghiasi                                                       IEEE 802.3dJ Task Force                                                           10
