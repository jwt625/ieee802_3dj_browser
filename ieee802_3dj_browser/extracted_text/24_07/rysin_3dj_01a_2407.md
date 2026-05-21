# Transmitter Jitter specifications for CL178

## Page 1

Transmitter Jitter Specifications
            for CL179

        Alexander Rysin and Piers Dawe
                  NVIDIA





                                                                                                                   1

## Page 2

Supporters
• Karl Muth, Broadcom
• Pavel Zivny, Tektronix
• Karl Bois, Nvidia
• Bill Simms, Nvidia





                                                                                                                                   2

## Page 3

Introduction
• It was previously demonstrated (rysin_3ck_01b_0122) that J3u/Jrms measurements
  at TP2 are highly dependent on the loss between TP0d and TP2 and the transmitted
  signal amplitude via effects of slew rate and noise and do not reflect actual
  uncorrelated jitter.
• Several possible methods to mitigate this were proposed – accounting only for
  faster edges, lower order PRBS pattern, TX FIR.
• Initial numbers for 802.3dj transmitter specification were also proposed
  (ran_3dj_03a_2405).
• This contribution presents measured jitter data for TP0v and TP2 using an industry
  grade pattern generator.
• Relates to comments 513, 514, 515, 204




                                                                                                                                   3

## Page 4

Test setups
                    TP0v Setup




                                            CRU frequency: 4 MHz                                    Signal amplitude
                               swept between
                              800 - 1,600 mV                                            40 cm cables
                                                    IL=1.72 dB@ 53.125 GHz

                    TP2 Setup




                               PCB trace + OSFP connector + HCB
                                                         CRU frequency: 4 MHz      Signal amplitude
     swept between                         Total insertion loss – 18 and 24 dB
     800 - 1,600 mV
                                                                                                                                   4

## Page 5

Reference measurements – “TP0v”





         PRBSQ13                                  PRBSQ9

                                                                                                                              5

## Page 6

TP2 – Nom loss host (18 dB)





       PRBSQ13                                                   PRBSQ9
                                                                                                                              6

## Page 7

TP2 – High loss host (24 dB)





            PRBSQ13                                   PRBSQ9
* Test equipment was not able to lock on the pattern edges at 800 mV, hence measurement is not available                                                                                                                                    7

## Page 8

TP2 – Nom loss host (18 dB) with TX FIR





           PRBSQ13                                                      PRBSQ9

* Test equipment was not able to lock on the pattern edges at 800 mV with TX FIR, hence measurement is not available       8

## Page 9

TP2 – High loss host (24 dB) with TX FIR





                                                      PRBSQ9             PRBSQ13

* Test equipment was not able to lock on the pattern edges at 800 mV, hence measurement is not available                                                                                                                                    9

## Page 10

J3u at Vp-p of 1000 mV vs. test point





       PRBSQ13                                          PRBSQ9
                                                                                                                              10

## Page 11

Summary and conclusions

• J3u/Jrms measurements do not represent actual uncorrelated jitter, as
 they are highly dependent on the loss between TP0d and TP2 and the
 transmitted signal amplitude via effects of slew rate and noise.
• Currently proposed jitter numbers at TP2 cannot be met even with test
 equipment PPG.
• Lower order PRBS pattern and optimized TX FIR somewhat mitigate the
 issues, but not resolve them.
• Measuring jitter only for faster edges does not help and sometimes not
  feasible.
• Other metric of uncorrelated jitter should be considered.



                                                                                                                             11

## Page 12

Backup Slides





                                                                                                                             12

## Page 13

Test channels Loss
     0

     -5

   -10

   -15
[dB]
   -20
Loss   -25

   -30

   -35

   -40
     000E+0        10E+9        20E+9        30E+9        40E+9        50E+9        60E+9        70E+9        80E+9
                                            Frequency [Hz]

            SDD11 (Nom Loss)     SDD21 (Nom Loss)     SDD11 (High Loss)     SDD21 (High Loss)

                                                                                                                                  13
