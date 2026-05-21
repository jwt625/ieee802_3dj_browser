# SM-PMA test vectors – fix for 800G

## Page 1

SM-PMA test vectors – fix for
           800G

                      Arnon Loewenthal– Alphawave Semi
                         Omri Levy – Alphawave Semi
                                     Zvi Rechtman – NVIDIA
                             Amir Rubin - NVIDIA





May 2024                                                          IEEE P802.3dj task force                                                        1

## Page 2

Supporters

• Kechao Huang, Huawei
• Xiang He, Huawei
• Adee Ran, Cisco
• Kapil Shrikhande, Marvell





May 2024                                                          IEEE P802.3dj task force                                                        2

## Page 3

Received feedback

• Lenin Patra, Marvell
• Hailan Zhu, Broadcom
• Eugene Opsasnick, Broadcom





May 2024                                                          IEEE P802.3dj task force                                                        3

## Page 4

This presentation

• Two issues where found in CL176 test vectors as presented in 2024
 May interim (loewenthal_3dj_01a_2405):
    • For 1.6T vp2 was part of the vector files although it should not exist.
    • For 800G vp1 and vp2 files had less bits than required (5120b instead of
     5440b).
• First issue is fixed by removing 1.6T vp2 files.
• Second issue root cause is that required number of bits don’t divide
 80 which is the line length that was used. Fix is to move to 40b lines
  for vp1 and vp2.
• Comment #298 was submitted by the author to include CL176 test
  vectors in the draft.



May 2024                                                          IEEE P802.3dj task force                                                        4

## Page 5

Background

• Clause 176 PMA with RS-FEC symbol muxing was adopted for
 200GBASE-R, 400GBASE-R, 800GBASE-R and 1.6TBASE-R using
 200G/lane AUIs or PMDs
• RS-FEC symbol muxing (ran_3dj_01a_2303.pdf) was adopted (March
 2023 Plenary, Motion #4).
• 4x RS-FEC codewords interleaving for 200GE and 400GE using
 200G/lane AUIs or PMDs (he_3dj_02a_2307) was adopted (July 2023
  Interim, Motion #10 ).





May 2024                                                          IEEE P802.3dj task force                                                        5

## Page 6

Test vectors - general

• The PMA test vectors can be used during development to check for interoperability.
• Test vectors input
     • Valid PCS data with AM which enables checking for interoperability with PCS.
     • The PCS data is with zero skew between PCS lanes, which can result from a direct connection to a
      PCS. This is an assumption for vectors generation, in practice other cases are also possible.
• Test vectors address following sections of CL176 (based on draft 1.0):
     • 200GBASE-R 8:1 (CL 176.5.1)
     • 400GBASE-R 16:2 (CL 176.6.1)
     • 800GBASE-R 32:4 (CL 176.7.1)
     • 1.6TBASE-R 16:8 (CL 176.8.1)
• Acronym VP (Vector Point) is used for reference points for which vectors are available.





May 2024                                                          IEEE P802.3dj task force                                                        6

## Page 7

Vector points (200GE/400GE)
                                                         VP0• Test vectors are given for test points on the
  right.
     • VP1 and VP3 are required for interoperability.
     • VP0 and VP2 are given as a reference for debug.
• VP0 is identical to Annex 119A extended by 2       PCS
  additional CWs.                              PMA
• Assumptions are same as 802.3 Annex 119A:
     •  First CW has AM block.                                  VP1
     • Constant transmission of Idle control characters.
     • Scrambler AM padding PRBS9 generator seed:
      P<0:8> = 0x100.
     • AM block tx_am_sf<2:0> = {0, 0, 0}.
     • Scrambler seed S<0:57> = 0x24E6959D0FA5DBD

                                                            VP2• 8:1 symbol-pair mux for PMA lane ‘n’ is done
 between PCS lanes {n*8, n*8+1, .. , n*8+7}.
                                                            VP3

    May 2024                                                          IEEE P802.3dj task force                                                        7

## Page 8

c              D

                                               VP0  Vector points (800GE)
• Test vectors are given for test points on the right.
     • VP1 and VP3 are required for interoperability.
     • VP0 and VP2 are given as a reference for debug.
                                                           PCS• VP0 is identical to Annex 172A.
• VP0 assumptions are same as 802.3df Annex 172A:     PMA
     •  First CW has AM block.
     • Constant transmission of Idle control characters.                VP1
     • Scrambler AM padding PRBS9 generator seed: P<0:8> =
      0x100.
     • AM block tx_am_sf<2:0> = {0, 0, 0}.
     • Flow 0 scrambler seed S<0:57> = 0x24E6959D0FA5DBD
     • Flow 1 scrambler seed S<0:57> = 0x1FB58857D81624F
• 8:1 symbol-pair mux for PMA lane ‘n’ is done between                                                             VP2
  PCS lanes {n*4, n*4+16, n*4+1, n*4+16+1 .., , n*4+3,
  n*4+16+3}.

                                                             VP3


      May 2024                                                          IEEE P802.3dj task force                                                        8

## Page 9

Vector points (1.6TE)


• Test vectors are given for test points on the right.
     • VP1 and VP3 are required for interoperability.            PCS
     • VP1 relies on 802.3dj draft 1.0 Annex 175A.           PMA
     • VP2 is not required since there is no odd lanes delay for       VP1
       1.6T.
• 2:1 symbol-quartet mux for PMA lane ‘n’ is done
 between PCS lanes {n*2, n*2+1}.





                                                             VP3

      May 2024                                                          IEEE P802.3dj task force                                                        9

## Page 10

Test vector format
•  For all VPs except VP0 transmission order inside a line is from left to right top to bottom.
•  For VP0 bits ordering is same as in Annex119A. Inside a 10b symbol bits are transmitted from LSB to MSB, and 10b symbols are
   transmitted from left to right.
•  VP0:
        •  Same as defined in Annex 119A (hex stream with 320 bits / 80 hex per line)
        •  Separate files for codeword A and codeword B (2 codewords per file, 34 lines)

            1st symbol


•  VP1-2:      2nd symbol
        •   Text file per PMA output lane.
        •  Each line is 40 bits, binary form, belongs to each input PCS lane.
        •  X is used for don’t care, caused by adding delay on odd lanes.                                                                           Input lane 0
                                                                                                                                                 Input lane 1
                                                                                                                                                 Input lane 2





                                                                                                                                                 Input lane 7
                                                                                                                                                 Input lane 0




May 2024                                                          IEEE P802.3dj task force                                                       10

## Page 11

Test vector format

• VP3
       •  Text file per PMA lane
       •  Each line is 160 bits
       •  X is used for don’t care, caused by adding delay on odd lanes.





May 2024                                                          IEEE P802.3dj task force                                                       11

## Page 12

Test vectors folder content

The test vectors is divided into 4 folders, each contains files
as listed below.

      • 200GBASE-R 8:1          • 800GBASE-R 32:4
            • vp0_cws_[a..b].txt             • vp0_cws_[a..d].txt
            • vp1_lane0.txt                   • vp1_lane[0..3].txt
            • vp2_lane0.txt                   • vp2_lane[0..3].txt
            • vp3_lane0.txt                   • vp3_lane[0..3].txt
      • 400GBASE-R 16:2         • 1.6TBASE-R 16:8
            • vp0_cws_[a..b].txt             • vp1_lane[0..7].txt
            • vp1_lane[0..1].txt              • vp3_lane[0..7].txt
            • vp2_lane[0..1].txt
            • vp3_lane[0..1].txt

May 2024                                                          IEEE P802.3dj task force                                                       12

## Page 13

Summary

• 200G per lane PMA (CL176) interoperability test vectors are
 proposed.
• Fixes were applied to the two found issues.





May 2024                                                          IEEE P802.3dj task force                                                       13
