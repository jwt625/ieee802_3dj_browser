# Addressing the Proposed Overshoot Modification

## Page 1

Addressing the Proposed Overshoot Modification
                 - Comments #248, #249, #250 and #251

                              Roberto Rodes, Coherent
                                  Liyou Zhang, Coherent

                                     802.3dj interim
                         May 2026 Munich Germany





                                                                 IEEE 802.3dj                                                         1

## Page 2

Supporters


     • Michael He, Terahop
     • Guangcan Mi, Huawei
     • Mike Dudek, Marvell
     • Chris Cole, Coherent
     • John Johnson, Broadcom
     • Frank Chang, SourcePhotonics
     • Yuxin Zhou, Lumentum
     • Pavel Zivny, Multilane
     •  Ali Ghiasi, Marvell





                                                                       IEEE 802.3dj                                                         2

## Page 3

Related comment and supporting presentation

                                                                        ghiasi_3dj_01a_2603





               Ali’s Proposal: Reduce hit ratio from 1e-2 to 1e-4 and spec value change from 22% to 18%


                                                                          IEEE 802.3dj                                                         3

## Page 4

Test Description – Overshoot/Undershoot Measurement
                                                                      EML eyediagrams
                                                                                                             Reference Receiver Output     Reference Equalizer Output
   ▪  200G/lane OSFP modules
   ▪  16 lanes: 8 EML and 8 SiPho
   ▪  Hit ratios: 1e-2 and 1e-4
   ▪  Standard TDECQ and Ceq
   ▪  TDECQ and Ceq with FFE only for indirect bandwidth estimation
   ▪  Clean Tx: ~0.5 dB Ceq (FFE only) and <2 dB TDECQ




                                                                                      SiPho eyediagrams





                                                                      IEEE 802.3dj                                                         4

## Page 5

Overshoot/Undershoot Results



▪The proposed tightening by Ali represents roughly a 55%
   reduction from the current overshoot specification. Such a                                                                      Current spec
   reduction would significantly impact existing Tx
   implementations. Therefore, to make such change this late in                                                                                                      More reasonable tightening
   the project, strong technical justification and evidence should
  be provided.

▪While changing the hit ratio from 1e-2 to 1e-4 may improve the
                                                                                                       I-248 proposal   robustness of the specification, it should be paired with a
   corresponding adjustment to the allowable spec limit.

▪This presentation proposal:
    Adopt a hit ratio of 1e-4 with a spec limit of 27%

▪A hit ratio of 1e-4 with a spec limit of 27% would address
  concerns about potential 50% overshoot claims noted in
   ghiasi_3dj_01a_2603, while remain achievable for current
   designs
                                                                        IEEE 802.3dj                                                         5

## Page 6

Conclusion



▪I-248 proposes an aggressive change that could impact current implementations without
  sufficient data to demonstrate that it is technically necessary.


▪A more balanced approach would be to set the overshoot limit to 27% at a 1e-4 hit ratio.


▪Alternatively, the current specification should be maintained until a more comprehensive
  analysis is completed to justify the change.





                                                                     IEEE 802.3dj                                                         6
