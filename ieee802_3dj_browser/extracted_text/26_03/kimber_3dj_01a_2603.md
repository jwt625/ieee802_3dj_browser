# TDECQ Limit and DFE Tap Weight Limit

## Page 1

TDECQ Limit and
      DFE Tap Weight Limit
                         Vancouver, March 2026





Vancouver, March 2026                             kimber_3dj_01_2603               1

## Page 2

Supporters

• Adee Ran (Cisco)
• Norman Swenson (Nokia, Point2)





Vancouver, March 2026                             kimber_3dj_01_2603               2

## Page 3

Overview

• IEEE802.3dj agreed to introduce a DFE tap into the Reference
  Receiver for TP2
• This has many implications that need addressing and were not
  considered or addressed in the proposal to add a DFE tap
• This presentation reviews some of the system implications of
  adding a DFE tap





Vancouver, March 2026                             kimber_3dj_01_2603               3

## Page 4

Simulation Setup 1





                            TP2

                                                                •  Simulation to investigate Tx bandwidth impact on    Host Tx
                                      TDECQ with a DFE tap in the Reference Receiver
                                                                • MZM modulator sets Tx BW
                                                                •  Represents the combined effects of
                                                                      • DSP Tx BW  No FIR     MZM Modulator
                                                                      •  TxFIR equalization  1 Vppd        Bessel Filter – BW set to give Tx BW
   106.25 GBd   ER_outer ~ 4 dB                                     •  Driver BW
                  Vpi = 6 V                                                                      •  Modulator BW
                 Zero chirp
                                                                      •  Interconnect BW               RIN = -150 dB/Hz





Vancouver, March 2026                             kimber_3dj_01_2603               4

## Page 5

Consequence of DFE tap weight

•  The DFE tap weight allows very low
   bandwidth transmitters to be passed
•  As the DFE tap weight increases, the lowest
   bandwidth Tx decreases
          •   Lower bandwidth Tx’s suffer a larger noise
           penalty and the DFE reduces the noise
           penalty
•  As the DFE reduces the noise penalty, the
   Ceq aspect of TDECQ is reduced
          •  Low Ceq Tx’s (high bandwidth Tx’s) do not
            benefit from the addition of a DFE

          DFE        Tx BW    TDECQ w/
                              DFE
               0.0               -                 -

               0.1       61 GHz       1.2 dB

               0.2       41 GHZ       2.0 dB

               0.3       31.5 GHz      2.8 dB
Vancouver, March 2026                             kimber_3dj_01_2603               5

## Page 6

System  Simulation Setup 2                                                                              PRBS15Q
                                                                               BER – 50 frames PRBS15Q                       TP2 Reference Rx
                                                                                                             (1.638 M symbols)                    TDECQ - 15 taps FFE
                    TDECQ + DFE – 15 taps FFE +1 tap DFE
                                         TP2                                                    TP4PMD  TP4a                                                                                            TP3EL                                     TP5


  Host Tx                                                                                                              Host Rx
                                        0 m
                                                                                                    TIA       Driver
                                      E/O                                         O/E


                                                 MZM BW     Nett Tx BW
1 Vppd                 Modulator                             60 GHz       42.4 GHz        PD + TIA               DSP Rx
60 GHz Bessel BW        Bessel Filter to set Tx Bandwidth       55 GHz       40.5 GHz           Responsivity = 0.7 A/W       FFE - 30 taps (4 pre)
106.25 GBd              ER_outer ~4 dB                                            60 GHz Bessel filter         DFE – 1 tap                                                                   50 GHz       38.4 GHz
No TxFIR                 Vpi = 6 V                                                            Tz = 3 kohms max         No MLSE
                                                                    45 GHz       36.0 GHz                        Zero chirp                                                   Noise = 15 pA/rtHz
                      RIN = -150 dB/Hz                       40 GHz       33.3 GHz          Rx Xtalk ~ -40 dB
                             Electrical Xtalk added                  35 GHz       30.2 GHz             Electrical Xtalk added
                                                                    30 GHz       26.8 GHz
•  Simulation to investigate the effect of nett Tx bandwidth on TDECQ (measured with and without DFE) and system BER
   performance
•  Note that this simulation setup has a more complex Tx configuration so results show minor differences to the prior simulations
       Vancouver, March 2026                             kimber_3dj_01_2603               6

## Page 7

60 GHz DSP and 60 GHz MZM





Vancouver, March 2026                             kimber_3dj_01_2603               7

## Page 8

60 GHz DSP and 55 GHz MZM





Vancouver, March 2026                             kimber_3dj_01_2603               8

## Page 9

60 GHz DSP and 50 GHz MZM





Vancouver, March 2026                             kimber_3dj_01_2603               9

## Page 10

60 GHz DSP and 45 GHz MZM





Vancouver, March 2026                             kimber_3dj_01_2603               10

## Page 11

60 GHz DSP and 40 GHz MZM





Vancouver, March 2026                             kimber_3dj_01_2603               11

## Page 12

60 GHz DSP and 35 GHz MZM





Vancouver, March 2026                             kimber_3dj_01_2603               12

## Page 13

60 GHz DSP and 30 GHz MZM





Vancouver, March 2026                             kimber_3dj_01_2603               13

## Page 14

BER





                                                                                                          BER(Q) @                                                                                              Tx BW (GHz)                                                                                                         0 dBm

                                                                                                        42.4            8E-15

                                                                                                        40.5            3.4E-14

                                                                                                        38.4           1.23E-13

                                                                                                        36.0            5.9E-13

                                                                                                        33.3           3.85E-12

                                                                                                        30.2           7.81E-11

                                                                                                        26.8           3.09E-09





Vancouver, March 2026                             kimber_3dj_01_2603               14

## Page 15

BER





                                                                                      BER





                                                                                            BERQ



               BERQ underestimates the BER floor by ~ 1-2 decades due to ISI
Vancouver, March 2026                             kimber_3dj_01_2603               15

## Page 16

BER based on Q showing error floor impact





                     BER floor will be worse when ISI is accounted for
Vancouver, March 2026                             kimber_3dj_01_2603               16

## Page 17

Effect of Transmitter Bandwidth on TDECQ and
 BER





                                                                          Sensitivity penalty is relative to 42 GHz Tx
Recommend limiting Tx BW to 35 GHz (min)
•  Sensitivity penalty ~0.5 dB compared to high BW Transmitters


   Vancouver, March 2026                             kimber_3dj_01_2603               17

## Page 18

Consequence of DFE tap weight

•  The DFE tap weight allows very low
   bandwidth transmitters to be passed
•  As the DFE tap weight increases, the lowest
   bandwidth Tx decreases
          •   Lower bandwidth Tx’s suffer a larger noise
           penalty and the DFE reduces the noise
           penalty
•  As the DFE reduces the noise penalty, the
   Ceq aspect of TDECQ is reduced
          •  Low Ceq Tx’s (high bandwidth Tx’s) do not
            benefit from the addition of a DFE

          DFE        Tx BW    TDECQ w/
                              DFE
               0.0               -                 -

               0.1       61 GHz       1.2 dB
               0.2       41 GHZ       2.0 dB          TDECQ with DFE ≤ 2.5 dB           DFE ≤ 0.25
               0.3       31.5 GHz      2.8 dB
Vancouver, March 2026                             kimber_3dj_01_2603               18

## Page 19

Does TDECQ – 10 log(Ceq) add benefit





• TDECQ – 10*log(Ceq) is very insensitive to the bandwidth impairment
     • BW impairments are largely Ceq related in these simulations
•  Small change is hard to measure
• TDECQ is more sensitive and more useable


Vancouver, March 2026                             kimber_3dj_01_2603               19

## Page 20

Comparison of TDECQ versus Sensitivity Penalty





                     •  Sensitivity penalty is relative to 42 GHz Tx
                     •  DFE addition gives 1:1 correlation between TDECQ and Sensitivity Penalty

Vancouver, March 2026                             kimber_3dj_01_2603               20

## Page 21

Ceq Measurement

• With a DFE in place then Ceq has
  no meaning and is always set 1
  (0dB)
• Could measure after the FFE
  (before the DFE)
      • Not sure of the benefit of this as
      Ceq variation is small compared
     TDECQ with FFE only





Vancouver, March 2026                             kimber_3dj_01_2603               21

## Page 22

Summary

• Simulation shows that the use of TDECQ with a DFE tap allows low
  bandwidth transmitters unless
       • DFE tap weight is constrained
       • TDECQ limit is reduced
• Low bandwidth transmitters impact on receiver sensitivity and BER
   floor
       •  Even when the Rx has a DFE tap
• The current TDECQ (FFE only) limit (3.4 dB) allows for about 1 dB
   sensitivity penalty due to Tx bandwidth
• To maintain the same sensitivity penalty when screening transmitters
  using TDECQ + DFE (compared to FFE only) then need to
       •  Limit TDECQ to 2.5 dB
       •  Limit DFE tap weight to 0.25

Vancouver, March 2026                             kimber_3dj_01_2603               22

## Page 23

Recommendations

• Set DFE tap weight limit to 0.25
    • Set lower limit on Tx bandwidth
    • Avoid Tx taking too much margin from Rx and creating high noise floors
• Set TDECQ (max) limit to 3.0 dB
    • Gives additional 0.5 dB to the Tx for non-bandwidth impairments
    compared to the situation before the DFE was added
• Give 0.4 dB to the Rx sensitivity in the link budget
• Apply to Clauses 180 (DR), 181 (FR4-500) and 182 (DR-2)
• Clause 183 (FR4 and LR4) needs further work to understand
 impact of dispersion but would also in general benefit from higher
 bandwidth transmitters

Vancouver, March 2026                             kimber_3dj_01_2603               23

## Page 24

Thank you





Vancouver, March 2026                             kimber_3dj_01_2603               24
