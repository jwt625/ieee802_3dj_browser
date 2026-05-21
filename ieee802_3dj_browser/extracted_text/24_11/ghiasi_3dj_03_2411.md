# Addressing FECi TBDs

## Page 1

Addressing FECi TBDs
Addressing comments: 298, 304, 306, 307





      Ali Ghiasi - Ghiasi Quantum/Marvell




           IEEE 802.3dj Plenary Meeting
               Vancouver, Canada


             November 12, 2024

## Page 2

List of Supporters


Michael He – Innolight
Rangchen Yu – Innolight.





A. Ghiasi                                                               IEEE 802.3dJ Task Froce                                                            2

## Page 3

Overview


Background
   – CD penalties
   – FECi SER
Addressing FECi related TBDs
   – Comment 298 TDECQ/TECQ for 183.7.1
   – Comment 304 OMA outer CL183.7.2
   – Comment 306 TDECQ/TECQ for 182.7.1
   – Comment 307 OMA outer CL183.7.2
Summary.





A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            3

## Page 4

Penalties for FR4 and LR4


Associated CD penalty and
  TDECQ for FR4 and LR4
   based on
   johnson_3df_01a_221011      LR4
   – LR4 CD range -22.2 to 14.3
      ps/nm result in CD penalty
       of 1.5 dB and TDECQ of 3.9
       dB, the current 800GBASE-
      LR4 has TDECQ of 3.9 dB
   – CWDM CD range of -21.5 to
       12.8 ps/nm result in CD
                      CWDM4       penalty of 1.2 dB and
      TDECQ of 3.9 dB, it is
       reasonable to propose
      TDECQ of 3.4 dB for
      800GBASE-FR4.



         A. Ghiasi                                                               IEEE 802.3dJ Task Froce                                                            4

## Page 5

FECi SER
FECi BER input OMA is close to linear in the region of interest and follows FECo response with addition
   of 1.5 dBo gain as shown in parthasarathy_3dj_01_2303
johnson_3dj_optx_01_241031 raises concern about compression of TDECQ with higher SER, but this in
    line with expectation as was reported by lecheminant_3dj_01b_2309
Based on what we know today the adopted SER 9.6E-3 is technically sound and we should not adjust
   SER for FECo or FECi till we have a solid proposal how to account for transmitter block errors.

                parthasarathy_3dj_01_2303
                                                               johnson_3dj_optx_01_241031





       A. Ghiasi                                                               IEEE 802.3dJ Task Froce                                                            5

## Page 6

Comment 298


johnson_3df_01a_221011 show TDECQ of 3.9
  dB for LR4 given slightly higher CD penalty and
   the same presentation show TDECQ of 3.4 dB
   for FR4
    –  Propose to adopt the following parameters for FR4
               • TDECQ of 3.4 dB for FR4
               •  TECQ=3.0 dB
               •  |TDECQ-TECQ|max=2.5 dB
    –  Adopting propose value are reasonable and inline
        with johnson_3df_01a_221011
    –  This allow us to make progress and during working                              3.4 dB
       group both FECo and FECi parameters will require
         further confirmation.



                                                                                                                         3.4 dB
                                                                                                                     3.0 dB
                                                                                                                     2.5 dB

    A. Ghiasi                                                               IEEE 802.3dJ Task Froce                                                            6

## Page 7

Comment 306


johnson_3df_01a_221011 show TDECQ of 3.9
  dB for LR4 and the difference between LR4 and
   DR-2 is the CD for DR-2 is ~1/5 of LR4
    –  Propose to adopt the following parameters for FR4
               • TDECQ of 3.4 dB for FR4
               •  TECQ=3.0 dB
               •  |TDECQ-TECQ|max=2.5 dB
    –  Adopting propose value are reasonable and inline
        with johnson_3df_01a_221011
    –  This allow us to make progress and during working
       group both FECo and FECi parameters will require
                                                                                                                          3.4 dB         further confirmation.
                                                                                                                           3.0 dB
                                                                                                                           2.5 dB





    A. Ghiasi                                                               IEEE 802.3dJ Task Froce                                                            7

## Page 8

Comment 304



With the |TDECQ-TECQ|max=2.5 dB and
  TDECQ 3.4 dB then following parameters are
   arrived:
    –  Stress receiver sensitivity=-3.7 + 2.5 = -1.2 dBm
    –  Stress eye closure for PAM4 (SECQ)=3.4 dB.





                                                                                                                                          -1.2 dB



                                                                                                                            3.4 dB



      A. Ghiasi                                                               IEEE 802.3dJ Task Froce                                                            8

## Page 9

Comment 307

DRx-2 loss budget need to be +0.75
  dB higher comaprd to DRx
   application to support 2000 m.
The illustrative link budget for DRx-2
   then becomes:
                                                                                                                             7.8 dB
    – Power budget for max TDECQ= 7.8
    –  Allocation for penalties=3.8 dB
               •  TDECQ=3.4 dB
               •  MPI/DGD=0.4 dB.
                                                                                                                               3.8 dB





      A. Ghiasi                                                               IEEE 802.3dJ Task Froce                                                            9

## Page 10

Summary


Draft D1.2 already include SER, TDECQ, SECQ, and stress receiver sensitivity for
  800GBase-LR4
By leveraging 800GBASE-LR4 specifications and johnson_3df_01a_221011
   following TBDs for DR-X-2 and FR4 can be be addressed
   – TDECQ, TECQ, |TDECQ-TECQ|max, SECQ, power budget, allocation for penalties, and stress
       receiver sensitivity
By adopting the proposed parameters for the TBDs in Cause 182 and 183 we will make
   progress
   – Proposed FECi TDECQ/TECQ values are just a starting point and encouraging additional data
   –  There is ample opportunity during D2.x and D3.x to refine any parameter in the draft!





A. Ghiasi                                                               IEEE 802.3dJ Task Froce                                                           10
