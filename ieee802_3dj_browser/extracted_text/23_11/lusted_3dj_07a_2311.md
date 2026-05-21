# Update on Consensus for 500m and 2km Optical Objectives

## Page 1

Update on Consensus for 500m
  and 2km Optical Objectives


                               Kent Lusted, Intel
                                  Brian Welch, Cisco
                        Dave Ofelt, Juniper Networks
                           Guangcan Mi, Huawei
                               Peter Stassar, Huawei
                              Gary Nicholl, Cisco
                        Vasu Parthasarathy, Broadcom
                           Mike Dudek, Marvell
                            John Johnson, Broadcom
                            Roberto Rodes, Coherent


                                                                                                                           1

## Page 2

Proposal

• Adopt RS(544,514,10) as the only FEC encoding for 200GBASE-DR1, 400G-BASE-DR2,
  800GBASE-DR4 and 1.6TBASE-DR8
• Adopt PMD baselines as shown in welch_3dj_04_2311 pages 5,7-8,10-12 identified as
  “200GBASE-DR1 400GBASE-DR2 800GBASE-DR4 1.6TBASE-DR8 ” for 200GBASE-DR1,
  400GBASE-DR2, 800GBASE-DR4 and 1.6TBASE-DR8 based on FECo
• Adopt PMD baselines as shown in welch_3dj_04_2311 slides 6-8,10-12 identified as
  “200GBASE-FR1 400GBASE-DR2-2 800GBASE-DR4-2 1.6TBASE-DR8-2” for 200GBASE-FR1,
  400GBASE-DR2-2, 800GBASE-DR4-2 and 1.6TBASE-DR8-2 based on FECi
• Adopt PMD baselines as shown in welch_3dj_04_2311 slides 6-8,14-16 identified as
  “800GBASE-FR4” for 800GBASE-FR4 based on FECi
• Adopt a new objective:
      • Define a physical layer specification that supports 800 Gb/s operation:
             •  over 4 wavelengths over a single SMF in each direction with lengths up to at least 500 m





                                                                                                                                     2

## Page 3

802.3dj Objective/Baseline Summary
(Jointly Adopt All Items in the Table)

               FEC=TBD              FECo                    FECi
                                  200GBASE-DR1           200GBASE-FR1
                                  400GBASE-DR2          400GBASE-DR2-2
     1λ                            800GBASE-DR4          800GBASE-DR4-2
                                     1.6TBASE-DR8            1.6TBASE-DR8-2
                                             (adopt baselines)              (adopt baselines)

             800GBASE-FR4-500                                                          800GBASE-FR4     4λ         (add new objective                                                                            (adopt baseline)                          only)

Reach (loss)       500m              500m (3dB)             2km (4dB)





                                                                                                                                     3
