# Supporting information for D1.1 comments on chromatic dispersion specifications

## Page 1

Supporting information for D1.1
     comments* on chromatic
      dispersion specifications


                         John Johnson, Broadcom




                               * Reference D1.1 comments #18-29.





9/16/24                                        P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01_2409                                         1

## Page 2

Supporters

• Peter Stassar, Huawei                • Brian Welch, Cisco
• Xiang Liu, Huawei                     • Mark Kimber, Semtech
• Ryan Yu, Innolight                    • Vince Ferretti, Corning
• Frank Effenberger, Futurewei        • Mabud Choudhury, OFS
• Yu Xu, Huawei
• Earl Parsons, CommScope
• Chris Cole, Coherent
• Roberto Rodes, Coherent
• Jose Castro, Panduit




9/16/24                                        P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01_2409                                         2

## Page 3

Introduction

• The specification methodology for chromatic dispersion specification was
  extensively discussed at the July Plenary.
     • ITU-T SG15 to IEEE 802.3: LS on revision of Recommendation G.652
     • Johnson_3dj_01a_2407: Baseline proposal for 800GBASE-FR4 chromatic dispersion
       specifications
     • Rodes_3dj_01a_2407: Baseline proposal for 800GBASE-LR4 chromatic dispersion
       specifications
• Strawpoll #O-1 was taken at the July meeting, showing strong support for
  adoption of the CD values documented in the Johnson and Rodes presentations
  for FR4 and LR4 PMDs (next slide).
• This presentation also proposes to apply the same CD methodology used for FR4,
  with suitable scaling, to the DRn, DRn-2 and FR4-500 PMDs.
• D1.1 Comments #18-29 are submitted to implement these changes in D1.2.
• This presentation provides detailed editorial input to support implementation of
  the comments.





9/16/24                                        P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01_2409                                         3

## Page 4

Task force support


                                                                                             •  The FR4 values are based on the
                                                                      G.652 data with M = 1 at Q =
                                                                    99.9% for the upper boundary at
                                                                         1337.5 nm, and Q = 99% for the
                                                                          lower boundary at 1264.5 nm.
                                                                                             •  The LR4 values are based on the
                                                                      G.652 data with M = 4 at Q =
                                                                    99.9% for the upper boundary at
                                                                        1310.19 nm and the lower
                                                                     boundary at 1294.53 nm.
                                                                                             •  These methodology details will be
                                                                              discussed in the new informative
                                                                         Annex, not in the PMD clauses.





9/16/24                                        P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01_2409                                         4

## Page 5

Clause 183: 800GBASE-FR4/LR4





9/16/24                                        P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01_2409                                         5

## Page 6

D1.1 comments #18, 19
Table 183–9—Optical channel characteristics

                                                                                        •  The positive and negative dispersion
                                                                                       limits per strawpoll #O-1 are added to
                                                                           Table 183-9.
                                                                                        •  The FR4 limits correspond to CD
                                                                           values from G.652 Table I.3 for M = 1
                                                                               at Q = 99.9% for the upper boundary
                                                      6.02                  2.8                      at 1337.5 nm, and Q = 99% for the
                                                       -11.26                -24.6                   lower boundary at 1264.5 nm.
                                                                                        •  The LR4 limits correspond to CD
                                                                           values from G.652 Table I.3 for M = 4
                                                                               at Q = 99.9% for the upper boundary
                                                                               at 1310.19 nm and the lower
                                                                 boundary at 1294.53 nm.
                                                                                        • New text is added to footnote (b),
                                                                            pointing readers to the new
The dispersion specifications are based on the statistical link design methodology               informative Annex for additional
documented in ITU-T REC G.652, Appendix I, and the optical channel characteristics
                                                                         information on the statistical CD
methodology described in Annex-TBD.
                                                                    methodology.

 9/16/24                                        P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01_2409                                         6

## Page 7

Fitting D(λ) for TX compliance channel specs


                                                                   The residual errors of the fits to the tabulated data points are•  Three possible empirical fitting methods for TX compliance were        •
                                                                  compared below.   performed using G.652 data with M=1, at Q=99% for the lower
    limit and Q=99.9% for the upper limit for FR4.                               •  The Sellmeier fit for CD(max) is poor due to irregular distributions for
                                        M = 1 with Q = 99.9%.
1.   Sellmeier function over entire wavelength range
                                                                                             •  The polynomial and linear fits both give low residual errors that are <         •  Well-known form used previously with worst case S0 and ZDW values                                                                          ±0.03 ps/nm across the band.
         •   Sellmeier coefficients are provided in G.652 for M≥4, but not for M=1
         due to irregular CD distributions, as previously proposed in                  •  Propose using linear fits per channel for FR4, and Sellmeier fits for LR4
         Rodes_3dj_01a_2407 for LR4
         •   Sellmeier fits for FR4 data using Excel Solver:
                   •   Min: 0.1792*WL*[1-(1323.14/WL)^4]
                   •   Max: 0.1780*WL*[1-(1302.45/WL)^4]

2.   Polynomial fit over entire wavelength range
         •  Most general fit, but the resulting coefficients are not intuitive
         •  A 3rd order polynomial is used to fit the data
                   •   Min: -247.0507 + 0.1867721*WL - 0.000226*(WL-1305.38)^2 +
                  1.5763e-7*(WL-1305.38)^3
                   •   Max: -232.1119 + 0.1781792*WL - 0.0001538*(WL-1305.38)^2 -
                  5.3872e-7*(WL-1305.38)^3

3.   Linear fits over individual channels, of the form: A(λ – λ0) + B
         •   Simple, robust fit with intuitive coefficients (next slide)
         •  Proposed in Johnson_3dj_01a_2407 for FR4 using Parsons data
         •   Fit over 3 points per channel (tabulated data is on 10nm grid).


9/16/24                                        P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01_2409                                         7

## Page 8

D1.1 comments #20, 21
  Table 183–14—Transmitter compliance
 channel specifications
                                                                                •  The FR4 equations are linear fits over the
                                                                   nearest 3 points from G.652 Table I.3 for M = 1,
                                                                        at Q = 99% for the minimum and Q = 99.9% for
                                                                 the maximum.
                                                                                •  The LR4 Sellmeier equations use the coefficients
                                                           from G.652 Table I.4 for M = 4 and Q = 99.9%, as
                                                                   given previously in rodes_3dj_01a_2407.
                                                                                •  Table 183-14 is modified including a new column
                                                                           for the lane number, as shown at left.
                                                   Dispersiona (ps/nm)  PMD type       Lane                                                           • New text should be added to footnote (a):
                             Minimum               Maximum
                 L0        0.203×(λ – 1271) – 9.96       0.187×(λ – 1271) – 5.81                                                                   The dispersion specifications are based on the
                 L1        0.194×(λ – 1291) – 5.99       0.183×(λ – 1291) – 2.12800GBASE-FR4                                                                                   statistical link design methodology documented in
                 L2        0.185×(λ – 1311) – 2.22       0.177×(λ – 1311) + 1.47                                                                              ITU-T REC G.652, Appendix I, and the optical channel
                 L3        0.176×(λ – 1331) + 1.38       0.169×(λ – 1331) + 4.92                                                                                       characteristics methodology described in Annex-TBD.
800GBASE-LR4      All      0.225×λ×[1 – (1321.1 / λ )4]    0.2175×λ×[1 – (1307 / λ )4]



     9/16/24                                        P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01_2409                                         8

## Page 9

Clauses 180/182: DRn and DRn-2





9/16/24                                        P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01_2409                                         9

## Page 10

D1.1 comments #22, 23
 Optical channel characteristics





                                                            0.65                                                                                       2.62
                                                               -0.85                                                                                           -3.41





The dispersion specifications are based on the statistical link                                                                              •  The same CD methodology as 800GBASE-FR4 lane L2 is used
design methodology documented in ITU-T REC G.652, Appendix I,             here, with the dispersion values scaled for 500m for DRn.
and the optical channel characteristics methodology described in            •   3rd order polynomial fitting is used to interpolate the G.652
Annex-TBD.
                                                                data at 1304.5 nm and 1317.5 nm as described on slide 7.
                                                                              •  The same new text is added to footnotes (b) as FR4.



                                                  P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01_2409
  9/16/24                                                                                                                             10

## Page 11

D1.1 comments #24, 25, 26, 27
  Transmitter compliance channel specifications


                    Table 180-TBD - Transmitter compliance channel specifications
                                                                                  •  Clause 180:
                                       Dispersiona (ps/nm)                             Optical
                                                                              Insertion        Max mean
   PMD type                                                                                    return                                                                                          lossb                                                           DGD (ps)              •  The TDECQ test method for DRn points to                      Minimum           Maximum                            lossc
                                                                                      121.8.5.2 for the TX compliance channel, so a
  200GBASE-DR1,
  400GBASE-DR2,                                                     new TX compliance sub-clause 180.9.5.1 will                                                                                           see Table  800GBASE-DR4,     0.0463(λ – 1311) – 0.55    0.0443(λ – 1311) + 0.37   Minimum                 0.5                                                                                    180-7                   need to be created, with editorial license.          or
  1.6TBASE-DR8                                                                                     •  The new TX compliance channel table is shown at
a The dispersion is measured for the wavelength of the device under test (λ in nm). The coefficient assumes 500 m for
all PMD types. The dispersion specifications are based on the statistical link design methodology documented in ITU-                    left, using the same methodology as described
T REC G.652, Appendix I, and the optical channel characteristics methodology described in Annex-TBD.                        for 800GBASE-FR4 channel L2, scaled for 500m.b There is no intent to stress the sensitivity of the O/E converter associated with the oscilloscope.
c The optical return loss is applied at TP2.                                                                     •  New text should be added to footnote (a) as in
                                                                               the FR4 case.
                                                                                  •  Clause 182:
                                                                                                   •  Table 182-16 already exists in clause 182.9.5.1.
                                                                                                   •  The new dispersion limits are the same as FR4 L2.
                                                                                                   •  ORL limit of 21.4dB is not applicable for DR1-2, so
                                                                                               see Table                 update the table with a pointer to Table 182-7.                       0.1850(λ – 1311) – 2.22       0.1770(λ – 1311) + 1.47                                                                                        182-7
                                                                                                   •  Update footnote (a) as above.
          Add text as above


       9/16/24                                        P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01_2409                                        11

## Page 12

Clause 181: 800GBASE-FR4-500





9/16/24                                        P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01_2409                                        12

## Page 13

D1.1 comment #28
Table 181–8—Optical channel characteristics


                                                                        •  The same CD methodology as
                                                    800GBASE-FR4 is used here, with
                                                          the dispersion values scaled for
                                                   500m.
                                                                  1.50
                                                                        •  The same new text is added to                                                                     -2.82
                                                            footnotes (b) as FR4.





  The dispersion specifications are based on the statistical link design methodology
  documented in ITU-T REC G.652, Appendix I, and the optical channel characteristics
  methodology described in Annex-TBD.





9/16/24                                        P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01_2409                                        13

## Page 14

D1.1 comment #29
  Table 181–14—Transmitter compliance
  channel specifications

                                                                           •  The same CD methodology is used
                                                               as for 800GBASE-FR4, with the
                                                                length scaled to 500m.
                                                                           • New text should be added to
                                                              footnote (a):

                                                              The dispersion specifications are
                                                                 based on the statistical link design
                                                   Dispersiona (ps/nm)                        methodology documented in ITU-T
  PMD type       Lane
                              Minimum               Maximum                 REC G.652, Appendix I, and the
                 L0        0.0508(λ – 1271) – 2.49       0.0468(λ – 1271) – 1.45                  optical channel characteristics
800GBASE-FR4-    L1        0.0485(λ – 1291) – 1.50       0.0458(λ – 1291) – 0.53                                                                methodology described in Annex-
      500          L2        0.0463(λ – 1311) – 0.55        0.0443(λ – 1311) + 0.37
                                                                   TBD.
                 L3        0.0440(λ – 1331) + 0.35       0.0423(λ – 1331) + 1.23




      9/16/24                                        P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01_2409                                        14

## Page 15

Thank You





9/16/24                                        P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01_2409                                        15
