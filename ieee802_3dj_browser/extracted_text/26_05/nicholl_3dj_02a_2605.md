# Test Vectors for 800GBASE-ER1 FEC and PMA

## Page 1

Test Vectors for 800GBASE-ER1 FEC and PMA
           (Comment I-316)


              Gary Nicholl, Mike Sluyski – Cisco





                802.3dj Plenary Meeting, Munich, May 2026
                                                                                                                  1

## Page 2

Supporters


       • Tom Williams, Cisco                                     •  Viet Tran, Keysight
       • Tom Huber, Nokia                                        • Jean-Michel Caia, CICT
       • Eugene Opsasnick, Broadcom                        •  Kapil Shrikhande, Upscaleai
       • Marco Mascitto, Nokia                                  •  Jeffery Maki, HPE
       • Paul Brooks, VIAVI
       • Leon Bruckman, Nvidia
       • Jose V. Galán, MaxLinear
       • Xiang Hi, Huawei
       •  Atul Srivastava, NEL
       • Scott Irwin, Adtran





                                                                                                                                             2




-

## Page 3

Background

       •  In response to Comment #44 against D2.3, sluyski_3dj_01_2601 proposed a set of test vectors for the
      800GBASE-ER1/ER1-20 FEC and PMA sublayer.
       •  During the January Interim meeting in Austin, it was agreed to to wait and resubmit the test vectors
       against D3.0, and to relabel the test vector reference points as VPn rather than TPn.
       •  This presentation is in response to Comment I-316 against D3.0, resubmits the test vectors from
       sluyski_3dj_01_2601 , renames TPn to VPn and provides proposed text for Annex 186A to describe
       the test vectors.
       • The updated test vector files are posted here:
       https://www.ieee802.org/3/dj/public/26_05/nicholl_3dj_03_2605.7z
       • These test vectors have been verified by several individuals





                                                                                                                                             3




-

## Page 4

Background



     Comment #44 against D2.3                               Comment I-316 against D3.0





                                                                                    Note: Comment I-316 incorrectly referenced comment #44 as
                                                                                 being against D2.2 rather than D2.3





                                                                                                                                             4




-

## Page 5

Proposed Text for Annex 186A

      Annex 186A

         (informative)

      800GBASE-ER1 FEC and PMA test vectors

         This annex provides test vectors of the 800GBASE-ER1 FEC transmit function, including data encoding, mapping, and FEC encoding
         defined in 186.2.3, and 800GBASE-ER1 PMA transmit function defined in 186.3.3.

          Files containing the test vectors are available at https://standards.ieee.org/downloads/802.3/.


         Editor’s note (to be removed prior to publication): The test vectors are given as plain-text files, which can be found at the following link:
         https://www.ieee802.org/3/dj/public/26_05/nicholl_3dj_03_2605.7z. This file will be placed in the 802.3 downloads folder referenced
        above when this amendment is published.

         Test vectors are provided at test vector points VP1,VP2 and VP3 for the 800GBASE-ER1 FEC sublayer as shown Figure 186A–1. Test
         vectors are provided at test vector point VP4 for the 800GBASE-ER1 PMA sublayer as shown in Figure186A–2.

       The test vectors at VP1 are at the input to the GMP mapper function defined in 186.2.3.3.

       The test vectors at VP2 are at the output of 800GBASE-ER1 tributary frame overhead insertion function defined in 186.2.3.5.

       The test vectors are VP3 are at the output of the 128-bit interleaving function defined in 186.2.3.6.

       The test vectors are VP4 are at the output of the 800GBASE-ER1 PMA sublayer defined in 186.3.
                                                                                                                                             5




-

## Page 6

Proposed Text for Annex 186A (cntd)

       The test pattern is based on Ethernet packets encoded and transcoded per IEEE 802.3 Clauses 172.2.4.1 to 172.2.4.4 for the
       800GBASE-R PCS. Idles have been added between packets to generate average IPG=12 and to diversify the cases for the 256B/257B
         transcoder.

        These test vectors do not support the optional alignment marker location feature. Users of these vectors should assume that FEC status
          variable: FEC_alignment_marker_location_ability, and/or FEC control variable: FEC_alignment_marker_location_enable are configured
          to zero. Under these conditions, the value of the AML overhead is set to all-zeros





                                                                                                                                             6




-

## Page 7

Proposed Text for Annex 186A (cntd)





                                                                                 VP4





             VP1


                                                                                                                                Figure 186A-2 Test vector points for 800GBASE-ER1 PMA
             VP2

             VP3





                                Figure 186A-1 Test vector points for 800GBASE-ER1 FEC
                                                                                                                                             7




-

## Page 8

Thanks !





                                                                                                                                             8




-
