# Supporting information for D1.2 comments

## Page 1

Supporting information for
       D1.2 comments*


                         John Johnson, Broadcom




                   * Reference D1.2 comments #227, 230, 233, 236, and 228, 231, 234





11/11/24                                      P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01a_2411                                        1

## Page 2

Supporters

• Xiang Liu, Huawei                     • Support TPE proposals only:
                                                      • Mike Dudek, Marvell• Ali Ghiasi, Ghiasi Quantum
• Ryan Yu, InnoLight
• Earl Parsons, CommScope
• Frank Chang, Source Photonics
• Chris Cole, Coherent
• Guangcan Mi, Huawei
• Mark Kimber, Semtech
• Hai-Feng Liu, HG Genuine




11/11/24                                      P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01a_2411                                        2

## Page 3

Comments #227, 230, 233, 236
Transmitter power excursion (TPE)

• TPE =        –        –       Max(Pmax   Pavg, Pavg   Pmin).
• Since overshoot (OS) is typically larger than undershoot in optical
  signals, typically TPE = Pmax – Pavg = P3 + OS*OMA – Pavg
• Assuming ideal linearity, this simplifies to TPE = OMA*(OS + ½) for all
  values of ER.
• At a fixed value of TPE, the allowable maximum OS is reduced for high
 OMA, as shown previously in rodes_3cu_01a_110920.
• Analysis of 802.3cu TX specs shows that TPE was chosen to give OS at
 OMA(max) ~ 13.1% to 14.6%, down from OS(max) = 22% at low OMA.
• Comments #227, 230, 233 and 236 propose to apply these same
  relative spec limits to the P802.3dj IM-DD PMDs.




11/11/24                                      P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01a_2411                                        3

## Page 4

Proposed TPE(max) values





                                               Max OMA
                 OMA(max) Pavg(max)           TPE(max)           OS @
     PMD                           OS(max)        @
                     (dBm)    (dBm)             (dBm)          OMA(max)
                                                         OS(max)
                                                                                                               Proposed 800G-DR4:
802.3cu PMDs
                                                                                                                OS(max) = 22%
100G-FR1               4        4      22%       2        3.43     13.1%
                                                                                                                    TPE(max) = 2.3 dBm400G-FR4                 3.7        4.4     22%       1.8       3.23     14.6%
                                                                                                                                       gives OS = 14.6% at100G-LR1                 4.8        4.8     22%       2.8       4.23     13.1%
400G-LR4-6               4.4        5.1     22%       2.5       3.93     14.6%                                           OMA(max) = 4.2 dBm
P802.3dj draft D1.2
800G-DR4                 4.2       4      22%     TBD      TBD      TBD
800G-FR4-500             4.8        4.9     22%     TBD      TBD      TBD
800G-DR4-2               4.2       4      22%       2        3.43     10.3%
800G-FR4                 4.8        4.9     22%       2.9       4.33     14.6%
800G-LR4                 5.7        5.5     22%       3.1       4.53      5.0%
P802.3dj D1.2                                                                •  In P802.3dj D1.2, TPE(max) …
comments                                              o   is TBD for DRn and FR4-500 PMDs.
800G-DR4 (#227)          4.2       4      22%       2.3       3.73     14.6%      o  exists for DRn-2 and LR4 PMDs, but the values result in
800G-FR4-500 (#230)      4.8        4.9     22%       2.9       4.33     14.6%
                                                                              overly restrictive OS at OMA(max).800G-DR4-2 (#233)        4.2       4      22%       2.3       3.73     14.6%
800G-FR4                 4.8        4.9     22%       2.9       4.33     14.6%      o  gives OS at OMA(max) for FR4 similar to P802.3cu.
800G-LR4 (#236)          5.7        5.5     22%       3.8       5.23     14.6%      •  Propose that the TPE(max) values shown in red at left
                                                      be adopted for D1.3 DRn, FR4-500, DRn-2 and LR4.


        11/11/24                                      P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01a_2411                                        4

## Page 5

Comments #228, 231, 234
Aggressor lane OMA

• The value of Stressed receiver sensitivity(SRS)(max) is nominally given
 by the minimum TX OMA at TDECQ(max), minus the maximum
 channel insertion loss (IL) and MPI+DGD penalties.
    • SRS is tested without an actual fiber channel, using a synthetically stressed
     reference TX, and an optical attenuator to emulate the IL for the RX lane
     under test.
    • For multi-lane PMDs, aggressor lanes are additionally specified to emulate
     the optical and electrical crosstalk environment present in the worst case use
      condition.
• The relationship between the IL of the RX lane under test and the
 aggressor lanes depends on the PMD – there are three distinct types.
• Comments #228, 231 and 234 propose values of maximum aggressor
 lane OMS depending on the IL expected for each type of PMD.



11/11/24                                      P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01a_2411                                        5

## Page 6

Three aggressor lane cases

• WDM PMDs: The aggressor lanes (wavelengths) share the same fiber and
  connectors as the lane under test, so they experience the same channel IL.
     • The worst case aggressor OMA is the lesser of SRS(max) plus the max difference in RX OMA
     between lanes, or TX OMA(max), minus the maximum IL and MPI+DGD penalties.
• DRn PMDs without breakout: The aggressor lanes share the same multi-fiber
  cables and connectors as the lane under test.
     • Each fiber in the link may have slightly different IL, but they will be in a narrow range. A
      reasonable assumption is that the aggressor lanes have the same nominal IL as the RX lane
      under test.
     •  It’s highly unlikely that an aggressor lane could have zero IL when the RX lane under test has
     maximum IL.
     • The worst case aggressor OMA is TX OMA(max), minus the maximum IL and MPI+DGD
       penalties.
• DRn PMDs with breakout: The IL experienced by the aggressor lanes is unrelated
  to the IL of the lane under test since they come from different modules.
     • The worst case aggressor OMA is the TX OMA(max), i.e. insertion loss is zero.
     • Manufacturers may test all DRn modules this way if the end application is not known.



11/11/24                                      P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01a_2411                                        6

## Page 7

Proposed values for aggressor OMA

•  Based on the previous
                                                                                                                                                                     Alternate:
   explanations, new values                            TX      Channel  MPI+DGD    RX     RX Diff.      D1.2      Proposed   Aggressor RX
                                       PMD      OMA(max)   IL(max)   Penalties  SRS(max) OMA btw Aggressor RX Aggressor RX
   for aggressor OMA are                               (dBm)       (dB)       (dB)      (dBm)   Lanes (dB) OMA (dBm) OMA (dBm) OMA, IL only                                                                                                                                           (dBm)
   proposed as shown at right                                             800G-DR4 (#228)        4.2        3         0.1         -0.9      NA         2.9        0.9 1.1*        1.2 *
                                               800G-DR4-2 (#234)      4.2        4         0.4      TBD      NA       TBD         -0.2 **         0.2 **    in red.

                                                                                4.8         3.5        0.5         -0.7        4.1         1.9         3.4 0.8         1.3   o  Original comments for          800G-FR4-500                                                     (#231)
      DR4 and FR4-500 were         800G-FR4                4.8        4         0.4      TBD        4.1         0.8     no comment  no comment
        incorrect – the corrected       800G-LR4                5.7         6.3        1.1          -3         3.3         0.3     no comment  no comment
        values are shown at right.
                                    * To cover the case of breakout, add text to footnote (e), "If the device is being used to
   o  An alternate proposal
                                        breakout lower line rate PMDs as described in Annex 180A, OMAouter of each aggressor lane
       assumes aggressors have                                        should be equal to the value of Outer Optical Modulation Amplitude (OMAouter), each lane
        only IL(max), not                                       (max) given in Table 180-7."
      MPI+DGD.
                                    ** To cover the case of breakout, add text to footnote (e), "If the device is being used to•  Additional text is proposed
                                        breakout lower line rate PMDs as described in Annex 180A, OMAouter of each aggressor lane   to add to the footnotes to
                                        should be equal to the value of Outer Optical Modulation Amplitude (OMAouter), each lane
   cover the breakout cases                                       (max) given in Table 182-7.“
   for DRn and DRn-2 PMDs.

         11/11/24                                      P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01a_2411                                        7

## Page 8

Thank You





11/11/24                                      P802.3dj Task Force Sept. 2024 Interim, johnson_3dj_01a_2411                                        8
