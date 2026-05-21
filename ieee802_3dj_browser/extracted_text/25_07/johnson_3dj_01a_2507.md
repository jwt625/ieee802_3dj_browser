# Proposed changes to P802.3dj MPI and DGD penalty specifications

## Page 1

Proposed changes to P802.3dj
      MPI and DGD penalty
            specifications


                         John Johnson, Broadcom




             Implementation details for P802.3dj D2.0 comments #15-35, 286-288





July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507                                                  1

## Page 2

Supporters

• Ali Ghiasi, Ghiasi Quantum          • Roberto Rodes, Coherent
• Haifeng Liu, Genuine Opto           • Chris Cole, Coherent
• Guangcan Mi, Huawei                • Ryan Yu, TeraHop
• Peter Stassar, Huawei                • Mark Kimber, Semtech
• Karl Muth, Broadcom                • Mike Dudek, Marvell
• Michael He, TeraHop
• Frank Chang, Source Photonics
• Liming Wang, Google
• Amad El-Chayeb, Keysight




July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507                                                  2

## Page 3

Proposed MPI specification

• This contribution provides editorial details in support of proposed
 changes to P802.3dj D2.0 MPI penalties and related specifications.
    • CL 180 comments #15-20
    • CL 181 comments #21-27
    • CL 182 comments #28-35
    • CL 183 comments #286-288
• The proposed spec changes are identical to those presented in
 johnson_3dj_01a_2505, which had wide support in P802.3dj.
    • Details on the MPI calculation methodology are in the above presentation.
    • Proposed changes to MPI and DGD penalty allocation are in agreement with
     those presented in ghiasi_3dj_01_2505.





July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507                                                  3

## Page 4

CL 180.7.1 Transmitter optical specifications

•  Change the values in Table 180-7 as
  shown in red
•  Update footnote b:
      •  An average launch power of –3.1 dBm
        corresponds to an OMA of –0.1 dBm
        with an infinite extinction ratio.
•  Update Figure 180-3 to match the
   changes to OMAouter in Table 180-7.



                                                                                                                                   -3.1




                                                                                                                                  -0.1
                                                                                                           -1





 July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507         D2.0 comment(s) #16, 17                 4

## Page 5

CL 180.7.2 Receive optical specifications




•  Change the values in Table 180-8 as
  shown in red





                                                                                                                                        -6.1





 July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507         D2.0 comment(s) #18                     5

## Page 6

CL 180.7.3 Illustrative link power budget


•  Change the values in Table 180-9 as
  shown in red
•  Update footnote b:
     This channel insertion loss may be reduced by
    up to 0.5 dB depending on …                                                                                        6.7
•  Update footnote c:
     …includes an allocation of 0.1 dB for MPI
     penalty and 0.2 dB for DGD penalty. … the
      allocation for penalties should be “6.7 –                                                                             3.7
     channel insertion loss”.
•  Update Figure 180-5 to match the
   changes to TX OMAouter in Table 180-7.





     July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507         D2.0 comment(s) #15, 19                 6

## Page 7

CL 180.8.2 Optical fiber connection



•  Replace the maximum channel                      Table 180–12—Maximum channel insertion loss
   insertion loss values in Table 180-12                     versus number of discrete reflectances
   with the new values shown at right.
                                                         Maximum                                                                            Number of discrete reflectances > –55 dB and ≤ –45 dB
                                                                          channel
                                                                                 insertion loss                                                                                 0      1      2      3      4      5      6      7      8
                                                                                  (dB)

                                                                          0      3      3      3      3      3      3      2.9     2.9     2.9

                                                                      dB    1      3      3      3      2.9     2.9     2.9     2.9     2.8     2.8                                                                                                                                                                                                                                                                                                                                                                                                                   reflectances –35    2      2.9     2.9     2.9     2.8     2.8     2.8     2.7     2.7     2.7
                                   ≤
                                                                                                        and    3      2.8     2.8     2.7     2.7     2.7     2.6     2.6     2.6     2.6                                                                                                                                                                                                                                                                            discrete dB                                                                          4      2.7     2.6     2.6     2.6     2.5     2.5     2.5     2.5    —a
                                                                   of –45
                                                                                                                                                                                                         Number >    56      2.5—a     2.5—a     2.5—a    —a—a    —a—a    —a—a    —a—a    —a—a    —a—a

                                                                                                                                         a The indicated combination of reflectances does not provide a supported maximum channel insertion loss.




 July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507         D2.0 comment(s) #20                     7

## Page 8

CL 181.7.1 Transmitter optical specifications

•  Change the values in Table 181-5 as
  shown in red
•  Update footnote b:
      •   b An average launch power of –2.1
      dBm corresponds to an OMA of 0.9
      dBm with an infinite extinction ratio.
•  Update Figure 181-3 to match the
   changes to OMAouter in Table 181-5.




                                                                                                                                         -2.1


                                                                                                                               0.9
                                                                                            0





 July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507         D2.0 comment(s) #22, 23                 8

## Page 9

CL 181.7.2 Receive optical specifications




•  Change the values in Table 181-6 as
  shown in red





                                                                                                                                        -5.6





 July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507         D2.0 comment(s) #24                     9

## Page 10

CL 181.7.3 Illustrative link power budget


•  Change the values in Table 181-7 as
  shown in red.
•  Update footnotes b and c following the
   form of Table 180-9, with appropriate
                                                                                                                                    7.5
   changes shown in red.
•  Table 181-xx refers to the new table of                                                                                                                                                                              , b
  maximum channel insertion loss to be

                                                                                                         c  added to CL 181.8.2.                                                                                                               4
•  Update Figure 181-5 to match the
   changes to TX OMAouter each lane (min)
   versus max(TECQ, TDECQ) in Table 181-5.
                                                                                                  b The channel insertion loss of 3.5 dB shown in this illustrative link power budget is valid for a maximum MPI
                                                                               penalty of 0.4 dB, which depends on the number and value of discrete reflectances present in the link. This
                                                                           channel insertion loss may be reduced by up to 0.2 dB depending on the discrete reflectances in the link as
                                                                shown in Table 181–xx.
                                                                                                                          c Link penalties are used for link budget calculations. They are not requirements and are not meant to be
                                                                                    tested. In this illustrative link power budget, the value shown includes an allocation of 0.4 dB for MPI penalty
                                                                   and 0.2 dB for DGD penalty. For cases with a channel insertion loss less than 3.5 dB, as shown in Table 181–xx,
                                                                            the allocation for penalties should be “7.5 –channel insertion loss”




        July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507         D2.0 comment(s) #21, 25                10

## Page 11

CL 181.8.2 Optical fiber connection


                                                          Table 181-xx —Maximum channel insertion loss versus•  CL 181.8.2 is to be rewritten to mirror the sub-
                                                       number of discrete reflectances   clause structure and text in CL 180.8.2, with liberal
   use of editorial license.
•  Table 181-10, Maximum value of each discrete                                                             Maximum                                                                                 Number of discrete reflectances > –55 dB and ≤ –45 dB
   reflectance, is to be deleted.                                      channel
                                                                                      0      1      2      3      4      5      6      7      8•  A new Table 181-xx of Maximum channel insertion        insertion loss                                                                                        (dB)
   loss is to be added with the values shown at right.                0      3.5     3.5     3.5     3.5     3.5     3.5     3.5     3.5     3.5
•  Table 181-8 in CL 181.8 is modified as shown                dB    1      3.5     3.5     3.5     3.5     3.5     3.5     3.5     3.5     3.5
   below in red.                                                                                                                                                                                                                                                                                                                                                                                                                                                 reflectances –35    2      3.5     3.5     3.5     3.5     3.5     3.5     3.5     3.5     3.5
                                     ≤
                                                                                                                and    3      3.5     3.5     3.5     3.5     3.5     3.5     3.4     3.4     3.4                                                                                                                                                                                                                                                                                                discrete dB                                                                               4      3.5     3.5     3.4     3.4     3.4     3.3     3.3     3.3    —a
                                                                        of –45
                                                                                                                                                                                                                        Number >    56      3.3—a     3.3—a     3.3—a     3.3—a    —a—a    —a—a    —a—a    —a—a    —a—a
                                    See Table 181-xx
                                                                                                                                                   a The indicated combination of reflectances does not provide a supported maximum channel insertion loss.





       July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507         D2.0 comment(s) #26                    11

## Page 12

CL 182.7.1 Transmitter optical specifications

•  Change the values in Table 182-7 as
  shown in red
      •  Note that these are the same TX specs
        as CL 180 for component commonality
•  Update footnote b:
      •  An average launch power of –3.1 dBm
        corresponds to an OMA of -0.1 dBm
        with an infinite extinction ratio.
•  Update Figure 182-3 to match the
   changes to OMAouter in Table 182-7.
                                                                                                                                        -3.1





                                                                                                                                       -0.1
                                                                                                                -1





 July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507         D2.0 comment(s) #29, 30                12

## Page 13

CL 182.7.2 Receive optical specifications



•  Change the values in Table 182-8 as
  shown in red
•  Update Figure 182-4 to match the
   changes to Receiver sensitivity
   (OMAouter) in Table 182-8.



                                                                                                                                       -7.1




                                                                                                                                       -4.4
                                                                                                                       -5.3
                                                                                                                                       -1.9





 July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507         D2.0 comment(s) #31, 32                13

## Page 14

CL 182.7.3 Illustrative link power budget


•  Change the values in Table 182-9 as
  shown in red
•  Update footnotes b and c following the
   form of Table 180-9, with appropriate
                                                                                                                                   7.7   changes shown in red.
•  Table 182-xx refers to the new table of
                                                                                                                                                                            , b
  maximum channel insertion loss to be
  added to CL 182.8.2.                                                                  c
                                                                                                                                    3.7
•  Update Figure 182-5 to match the
   changes to OMAouter in Tables 182-7
  and 182-8.
                                                                                                 b The channel insertion loss of 4 dB shown in this illustrative link power budget is valid for a maximum MPI
                                                                              penalty of 0.1 dB, which depends on the number and value of discrete reflectances present in the link. This
                                                                          channel insertion loss may be reduced by up to 0.5 dB depending on the discrete reflectances in the link as
                                                               shown in Table 182–xx.
                                                                                                                        c Link penalties are used for link budget calculations. They are not requirements and are not meant to be
                                                                                   tested. In this illustrative link power budget, the value shown includes an allocation of 0.1 dB for MPI penalty
                                                                  and 0.2 dB for DGD penalty. For cases with a channel insertion loss less than 4 dB, as shown in Table 182–xx,
                                                                          the allocation for penalties should be “7.7 – channel insertion loss”




       July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507         D2.0 comment(s) #28, 33                14

## Page 15

CL 182.8.2 Optical fiber connection


                                                          Table 182-xx —Maximum channel insertion loss versus•  CL 182.8.2 is to be rewritten to mirror the sub-
                                                       number of discrete reflectances   clause structure and text in CL 180.8.2, with liberal
   use of editorial license.
•  Table 182-12, Maximum value of each discrete                                                             Maximum                                                                                 Number of discrete reflectances > –55 dB and ≤ –45 dB
   reflectance, is to be deleted.                                      channel
                                                                                      0      1      2      3      4      5      6      7      8•  A new Table 182-xx of Maximum channel insertion        insertion loss                                                                                        (dB)
   loss is to be added with the values shown at right.                0      4.0     4.0     4.0     4.0     4.0     4.0     4.0     4.0     4.0
•  Table 182-10 in CL 182.8 is modified as shown               dB    1      4.0     4.0     4.0     4.0     4.0     4.0     4.0     3.9     3.9
   below in red.                                                                                                                                                                                                                                                                                                                                                                                                                                                 reflectances –35    2      4.0     4.0     4.0     3.9     3.9     3.9     3.9     3.9     3.9
                                     ≤
                                                                                                                and    3      3.9     3.9     3.9     3.9     3.8     3.8     3.8     3.8     3.8                                                                                                                                                                                                                                                                                                discrete dB                                                                               4      3.8     3.8     3.8     3.8     3.8     3.7     3.7     3.7     3.7
                                                                        of –45
                                                                                                                                                                                                                        Number >    56      3.73.6     3.73.6     3.73.6     3.73.6     3.73.5     3.63.5     3.63.5     3.63.5     3.6—a
                                     See Table 182-xx
                                                                                                                                                 a The indicated combination of reflectances does not provide a supported maximum channel insertion loss.




       July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507         D2.0 comment(s) #34, 35                15

## Page 16

CL 183.7.3 Illustrative link power budget


•  Update footnotes following the form of
   Table 180-9, with appropriate changes
  shown in red.
•  Table 183-xx and 183-yy refer to the new
                                                                                                                     b                    c
   tables of maximum channel insertion loss
   to be added to CL 183.8.2.
•   If the proposed footnotes are too

                                                                                                   a The channel insertion loss is calculated using the maximum distance specified in Table 183–5 and fiber attenuation of   lengthy, they may be shortened or
   partially moved to the adjacent text of CL     0.5b  dB/km plus an allocation for connection and splice loss given in 183.8.2.                                                                The channel insertion loss of 4 dB shown in this illustrative link power budget is valid for a maximum MPI penalty of
   183.7.3, with editorial license.                       0.3 dB, which depends on the number and value of discrete reflectances present in the link. This channel insertion loss
                                                       may be reduced by up to 0.5 dB depending on the discrete reflectances in the link as shown in Table 183–xx.
                                                                                                                c The channel insertion loss of 6.3 dB shown in this illustrative link power budget is valid for a maximum MPI penalty of
•  Note that per johnson_3dj_01_2505,            0.4 dB, which depends on the number and value of discrete reflectances present in the link. This channel insertion loss                                                       may be reduced by up to 0.2 dB depending on the discrete reflectances in the link as shown in Table 183–yy.
                                                                                               e Link penalties are used for link budget calculations. They are not requirements and are not meant to be tested.   there are no changes to the optical
                                                                                                                                                            f In this illustrative link power budget the value shown includes an allocation of 0.3 dB for MPI penalty and 0.2 dB for
  power budget for 800GBASE-FR4 or          DGD penalty. For cases with a channel insertion loss less than 4 dB, as shown in Table 183–xx, the allocation for
   800GBASE-LR4.                                               penaltiesg        should be “7.9 – channel insertion loss”                                                                                   In this illustrative link power budget the value shown includes an allocation of 0.4 dB for MPI penalty and 0.7 dB for
                                                   DGD penalty. For cases with a channel insertion loss less than 6.3 dB, as shown in Table 183–yy, the allocation for
                                                                             penalties should be “11.3 – channel insertion loss”



       July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507         D2.0 comment(s) #288                   16

## Page 17

CL 183.8.2 Optical fiber connection (1)


                                                          Table 183-xx —Maximum channel insertion loss versus•  CL 183.8.2 is to be rewritten to mirror the sub-
                                                number of discrete reflectances for 800GBASE-FR4   clause structure and text in CL 180.8.2, with liberal
   use of editorial license.
•  Table 183-11, Maximum value of each discrete                                                             Maximum
                                                                                 Number of discrete reflectances > –55 dB and ≤ –45 dB
   reflectance, is to be deleted.                                      channel
•  A new Table 183-xx of Maximum channel insertion        insertion loss    0      1      2      3      4      5      6      7      8                                                                                        (dB)
   loss for 800GBASE-FR4 is to be added with the                                                                             0 to 3    4.0     4.0     4.0     4.0     4.0     4.0     4.0     4.0     4.0
   values shown at right.                                                                           dB
                                                                               4      4.0     4.0     4.0     4.0     4.0     3.9     3.9     3.9     3.9
•  Table 183-9 in CL 183.8 is modified as shown                                                                                                                                                                                                                                                                                                                                                                                                                                                 reflectances –35
   below in red.                           ≤    5      3.9     3.9     3.9     3.9     3.9     3.8     3.8     3.8     3.8
                                                                                                                and
                                                                               6      3.8     3.8     3.8     3.8     3.7     3.7     3.7     3.7   —a                                                                                                                                                                                                                                                                                                discrete dB
                                                                        of –45    7      3.5     3.5     3.5   —a   —a   —a   —a   —a   —a
                                     >

                                                                               8    —a    —a   —a   —a   —a   —a   —a   —a   —a                                                                                                                                                                                                                        Number
                                        See Table 183-xx    See Table 183-yy

                                                                                                                                                     a The indicated combination of reflectances does not provide a supported maximum channel insertion loss.




       July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507         D2.0 comment(s) #286, 287              17

## Page 18

CL 183.8.2 Optical fiber connection (2)


                                                          Table 183-yy —Maximum channel insertion loss versus•  A new Table 183-yy of Maximum channel insertion
                                                number of discrete reflectances for 800GBASE-LR4   loss for 800GBASE-LR4 is to be added with the
   values shown at right.

                                                             Maximum                                                                                 Number of discrete reflectances > –55 dB and ≤ –45 dB
                                                                               channel
                                                                                       insertion loss
                                                                                      0      1      2      3      4      5      6      7      8                                                                                        (dB)

                                                                             0 to 4    6.3     6.3     6.3     6.3     6.3     6.3     6.3     6.3     6.3
                                                                           dB
                                                                               5      6.3     6.3     6.3     6.3     6.3     6.3     6.3     6.3     6.3                                                                                                                                                                                                                                                                                                                                                                                                                                                 reflectances –35
                                     ≤
                                                                                                                and    6      6.3     6.3     6.3     6.3     6.2     6.2     6.2     6.2     6.2                                                                                                                                                                                                                                                                                                discrete dB
                                                                        of –45    7      6.2     6.2     6.1     6.2     6.1     6.1     6.1     6.1   —a
                                     >
                                                                               8      6.1     6.1     6.1   —a   —a   —a   —a   —a   —a                                                                                                                                                                                                                        Number

                                                                                                                                                 a The indicated combination of reflectances does not provide a supported maximum channel insertion loss.




       July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507         D2.0 comment(s) #286                   18

## Page 19

Thank You





July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507                                                 19

## Page 20

Backup slides from
johnson_3dj_01_2505





July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507                                                 20

## Page 21

MPI and DGD penalty budget proposal

                                                                           • The table at left shows a comparison
                   P802.3dj draft D1.5         Ghiasi_3dj_01_2503        This Proposal          of existing and proposed MPI and
                                            DGD penalty budgets.
            MPI     DGD                MPI               MPI      DGD
  802.3dj                                    DGD                                                                                              •  D1.5 doesn’t break out MPI and DGD              Penalty    Penalty   DGD_max    Penalty                Penalty     Penalty
   Optical                                                  Penalty                               penalty budgets separately except for             Budget    Budget    (ps/nm)    Budget               Budget     Budget
  PMD                                                      (dB)                              800G-LR4.                (dB)       (dB)                    (dB)                    (dB)         (dB)
                                                                                               • MPI and DGD penalty budget proposals
                                                           made by Ali against D1.4 are shown for
   Cl. 180                     0.1*             2.24        0.12       0.18         0.1          0.2                reference.
   DRn
                                                                           • The proposed MPI penalty budget
   Cl. 181                     0.5*             2.24        0.41       0.18         0.4          0.2         values are very close to those
  FR4-500                                                   proposed by Ali.
   Cl. 182                                                                    • Pending new data on DGD penalty,                     0.4*              2.3         0.1        0.18         0.1          0.2
   DRn-2                                                         propose to adopt the values in
                                                              ghiasi_3dj_01_2503.
   Cl. 183
                     0.5*              2.3       N/A      N/A         0.3          0.2    FR4                                                                      • Where the proposed MPI+DGD
                                                               penalty budget is different than D1.5,
   Cl. 183                                                      adjustments must be made to the                 0.4        0.7         4          0.3       N/A         0.4          0.7
    LR4                                                    power budget for max TDECQ and TX
                                                            launch OMA specs.
* Combined MPI+DGD Penalty budget.


         July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507                                                 21

## Page 22

Additional spec adjustments

                                                                            Cl. 180, DRn                               Cl. 181, FR4-500                              Cl. 182, DRn-2

           Parameter (dB or dBm)                P802.3dj D1.5      This Proposal      P802.3dj D1.5      This Proposal      P802.3dj D1.5      This Proposal

Power Budget

Power budget (for max TDECQ)                            6.5                 6.7                 7.4                 7.5                 7.8                 7.7

Allocation for penalties (for max TDECQ)                   3.5                 3.7                 3.9               4                  3.8                 3.7

TX Characteristics

Average launch power, each lane (min)                      -3.3                 -3.1                 -2.2                 -2.1                 -3.3                 -3.1

Outer Optical Modulation Amplitude
(OMAouter), each lane (min)
for max(TECQ, TDECQ) < X dB                               -0.3                 -0.1                0.8                 0.9                  -0.3                 -0.1
for X dB < max(TECQ, TDECQ) < Y dB                   -1.2 + TDECQ        -1 + TDECQ         -0.1 + TDECQ       0 + TDECQ         -1.2 + TDECQ        -1 + TDECQ

RX Characteristics

Average receive power, each lane (min)                     -6.3                 -6.1                 -5.7                 -5.6                 -7.3                 -7.1

Receiver sensitivity (OMAouter), each lane (max)
for TECQ < X dB                    —        —        —        —                  -4.7                 -4.4
for X dB < TECQ < SECQ                                                                                                                      -5.6 + TECQ         -5.3 + TECQ

Stressed receiver sensitivity (OMAouter), each      —        —        —        —
                                                                                                                                                  -2.2                 -1.9
lane (max)

 •    Cl. 180 and Cl. 181 TX OMA are changed to match new power budgets. RX sensitivity is unchanged.
 •    Cl. 182 TX OMA is changed to be the same as proposed Cl. 180. Adjust RX sensitivity to match new power budget.
 •  No power budget changes required for Cl. 183 PMDs.
 •   Associated updates will be needed to some footnotes, equations and OMA vs. TDECQ figures.

     July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507                                                 22

## Page 23

Cl. 180 – 500m DR1/2/4/8



                                                                                           Number of -45dB reflections
                                                      MPI Penalty (dB)
                                                                               0        1        2        3        4        5        6        7        8
                                                                      0       0.04      0.05      0.07      0.09      0.11      0.13      0.15      0.17      0.20
                                                                      1       0.10      0.13      0.14      0.17      0.20      0.22      0.24      0.28      0.29                                                                                                                                                        -35dB                                                                      2       0.20      0.22      0.25      0.27      0.29      0.32      0.35      0.39      0.40
                                                             of
                                                                      3       0.31      0.34      0.37      0.40      0.42      0.45      0.48      0.49      0.53
                                                                      4       0.43      0.47      0.51      0.53      0.57      0.58      0.63      0.65      0.68                                                                                                                                                                                                                                                                                                                                                            reflections                                                                                                                                                                                      Number        5       0.58      0.62      0.64      0.66      0.69      0.72      0.72      0.77      0.79
                                                                      6       0.73      0.75      0.78      0.84      0.86      0.85      0.90      0.89      0.98

                                          Double-link parallel cabling → MPI penalty budget = 0.1 dB.
                                 MPI penalty > 0.65 dB highlighted in RED.


                                                                                            Number of -45dB reflections
                                                     Max Channel IL (dB)
                                                                               0        1        2        3        4        5        6        7        8
                                                                      0         3.0        3.0       3.0       3.0       3.0       3.0       2.9       2.9       2.9
Cl. 180 – 500m DR1/2/4/8
                                                                      1         3.0        3.0       3.0       2.9       2.9       2.9       2.9       2.8       2.8Target PAM4 SER = 4.56e-4                                                                                   -35dB                                                                      2         2.9        2.9       2.9       2.8       2.8       2.8       2.7       2.7       2.7
Extinction ratio = 3.5 dB                                    of        3         2.8        2.8       2.7       2.7       2.7       2.6       2.6       2.6       2.6
Insertion loss = 1.5 dB at mid-span                                                                      4         2.7        2.6       2.6       2.6       2.5       2.5       2.5       2.5       2.4                                                                                                                                                                                                                                                                                                                                                            reflectionsMonte Carlo iterations = 50M, conf. level = 1e-6                                   Number        5         2.5        2.5       2.5       2.4       2.4       2.4       2.4       2.3       2.3
                                                                      6         2.4        2.3       2.3       2.3       2.2       2.2       2.2       2.2       2.1
Baseline cabling = Double-link, parallel fiber          Reduce maximum channel insertion loss for MPI penalty > 0.15 dB.
MPI penalty budget = 0.1 dB                                             Channels in RED would be disallowed based on MPI penalty > 0.65 dB, i.e.
Max allowable MPI penalty = 0.65 dB
                                               replaced with “—” in the table, with an explanatory footnote as in Table 140-13.
    July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507                                                 23

## Page 24

Cl. 181 – 800GBASE-FR4-500



                                                                                           Number of -45dB reflections
                                                      MPI Penalty (dB)
                                                                               0        1        2        3        4        5        6        7        8
                                                                      0       0.03      0.05      0.06      0.08      0.10      0.12      0.14      0.17      0.19
                                                                      1       0.09      0.12      0.14      0.16      0.19      0.22      0.24      0.26      0.28                                                                                                                                                        -35dB                                                                      2       0.18      0.20      0.23      0.26      0.29      0.32      0.32      0.35      0.39
                                                             of
                                                                      3       0.29      0.32      0.35      0.37      0.40      0.42      0.46      0.48      0.50
                                                                      4       0.41      0.44      0.48      0.51      0.52      0.57      0.59      0.61      0.67                                                                                                                                                                                                                                                                                                                                                            reflections                                                                                                                                                                                      Number        5       0.55      0.59      0.63      0.65      0.67      0.70      0.73      0.77      0.78
                                                                      6       0.70      0.72      0.76      0.79      0.80      0.83      0.86      0.88      0.92

                                          Double-link duplex cabling → MPI penalty budget = 0.4 dB.
                                 MPI penalty > 0.65 dB highlighted in RED.


                                                                                            Number of -45dB reflections
                                                     Max Channel IL (dB)
                                                                               0        1        2        3        4        5        6        7        8
                                                                      0         3.5        3.5       3.5       3.5       3.5       3.5       3.5       3.5       3.5
Cl. 181 – 800GBASE-FR4-500
                                                                      1         3.5        3.5       3.5       3.5       3.5       3.5       3.5       3.5       3.5Target PAM4 SER = 4.56e-4                                                                                   -35dB                                                                      2         3.5        3.5       3.5       3.5       3.5       3.5       3.5       3.5       3.5
Extinction ratio = 3.5 dB                                    of        3         3.5        3.5       3.5       3.5       3.5       3.5       3.4       3.4       3.4
Insertion loss = 1.75 dB at mid-span                                                                      4         3.5        3.5       3.4       3.4       3.4       3.3       3.3       3.3       3.2                                                                                                                                                                                                                                                                                                                                                            reflectionsMonte Carlo iterations = 50M, conf. level = 1e-6                                   Number        5         3.3        3.3       3.3       3.3       3.2       3.2       3.2       3.1       3.1
                                                                      6         3.2        3.2       3.1       3.1       3.1       3.1       3.0       3.0       3.0
Baseline cabling = Double-link, duplex fiber
MPI penalty budget = 0.4 dB                  Reduce maximum channel insertion loss for MPI penalty > 0.45 dB.
Max allowable MPI penalty = 0.65 dB             Channels in RED would be disallowed based on MPI penalty > 0.65 dB.

    July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507                                                 24

## Page 25

Cl. 182 – 2km DR1/2/4/8-2

                                                                                           Number of -45dB reflections
                                                      MPI Penalty (dB)
                                                                               0        1        2        3        4        5        6        7        8
                                                                      0       0.02      0.03      0.04      0.05      0.06      0.07      0.08      0.09      0.11
                                                                      1       0.05      0.07      0.08      0.09      0.11      0.12      0.13      0.16      0.17
                                                                      2       0.10      0.12      0.14      0.15      0.16      0.18      0.20      0.22      0.24                                                                                                                                                                                                                                                                                                                                                     reflections
                                                                      3       0.17      0.20      0.21      0.24      0.27      0.27      0.29      0.31      0.33
                                                                      4       0.26      0.28      0.30      0.32      0.34      0.36      0.40      0.39      0.42                                                                                                                                                           -35dB
                                                                      5       0.35      0.39      0.40      0.42      0.44      0.47      0.47      0.49      0.51                                                              of
                                                                      6       0.48      0.49      0.50      0.54      0.55      0.57      0.60      0.62      0.66
                                                                      7       0.59      0.60      0.64      0.65      0.67      0.69      0.71      0.70      0.73                                                                                                                                                                                          Number       8       0.74      0.76      0.77      0.79      0.80      0.80      0.84      0.84      0.87
                                          Double-link parallel cabling → MPI penalty budget = 0.1 dB.
                                 MPI penalty > 0.65 dB highlighted in RED.

                                                                                            Number of -45dB reflections
                                                     Max Channel IL (dB)
                                                                               0        1        2        3        4        5        6        7        8
                                                                      0         4.0        4.0       4.0       4.0       4.0       4.0       4.0       4.0       4.0
                                                                      1         4.0        4.0       4.0       4.0       4.0       4.0       4.0       3.9       3.9Cl. 182 – 2km DR1/2/4/8-2
                                                                      2         4.0        4.0       4.0       3.9       3.9       3.9       3.9       3.9       3.9Target PAM4 SER = 9.6e-3                                                                                                                                                                                                    reflections
                                                                      3         3.9        3.9       3.9       3.9       3.8       3.8       3.8       3.8       3.8
Extinction ratio = 3.5 dB                                                                      4         3.8        3.8       3.8       3.8       3.8       3.7       3.7       3.7       3.7                                                                                                                                                           -35dBInsertion loss = 2 dB at mid-span                                                                      5         3.7        3.7       3.7       3.7       3.7       3.6       3.6       3.6       3.6                                                              of
Monte Carlo iterations = 50M, conf. level = 1e-6                      6         3.6        3.6       3.6       3.6       3.5       3.5       3.5       3.5       3.4
                                                                      7         3.5        3.5       3.5       3.4       3.4       3.4       3.4       3.4       3.4                                                                                                                                                                                          Number       8         3.4        3.3       3.3       3.3       3.3       3.3       3.3       3.3       3.2Baseline cabling = Double-link, parallel fiber
MPI penalty budget = 0.1 dB                  Reduce maximum channel insertion loss for MPI penalty > 0.15 dB.
Max allowable MPI penalty = 0.65 dB
                                         Values in RED would be disallowed based on MPI penalty > 0.65 dB.
    July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507                                                 25

## Page 26

Cl. 183 – 800GBASE-FR4


                                                                                           Number of -45dB reflections
                                                      MPI Penalty (dB)
                                                                               0        1        2        3        4        5        6        7        8
                                                                      0       0.02      0.03      0.04      0.05      0.06      0.07      0.08      0.09      0.11
                                                                      1       0.05      0.07      0.08      0.09      0.11      0.12      0.13      0.16      0.17
                                                                      2       0.10      0.12      0.14      0.15      0.16      0.18      0.20      0.22      0.24                                                                                                                                                                                                                                                                                                                                                     reflections
                                                                      3       0.17      0.20      0.21      0.24      0.27      0.27      0.29      0.31      0.33
                                                                      4       0.26      0.28      0.30      0.32      0.34      0.36      0.40      0.39      0.42                                                                                                                                                           -35dB
                                                                      5       0.35      0.39      0.40      0.42      0.44      0.47      0.47      0.49      0.51                                                              of
                                                                      6       0.48      0.49      0.50      0.54      0.55      0.57      0.60      0.62      0.66
                                                                      7       0.59      0.60      0.64      0.65      0.67      0.69      0.71      0.70      0.73                                                                                                                                                                                          Number       8       0.74      0.76      0.77      0.79      0.80      0.80      0.84      0.84      0.87

                                          Double-link parallel cabling → MPI penalty budget = 0.3 dB.
                                 MPI penalty > 0.65 dB highlighted in RED.


                                                                                            Number of -45dB reflections
                                                     Max Channel IL (dB)
Cl. 181 FR4-500 PMD                                                         0        1        2        3        4        5        6        7        8
                                                                    0 to 3      4.0        4.0       4.0       4.0       4.0       4.0       4.0       4.0       4.0Target PAM4 SER = 9.6e-3
                                                                      4         4.0        4.0       4.0       4.0       4.0       3.9       3.9       3.9       3.9Extinction ratio = 3.5 dB                                                                                           -35dB
                                                             of        5         3.9        3.9       3.9       3.9       3.9       3.8       3.8       3.8       3.8
Insertion loss = 2 dB at mid-span
                                                                      6         3.8        3.8       3.8       3.8       3.7       3.7       3.7       3.7       3.6Monte Carlo iterations = 50M, conf. level = 1e-6                                                                              reflections                                                                      7         3.5        3.5       3.5       3.4       3.4       3.4       3.4       3.4       3.4                                                                                                                                                                                      Number                                                                      8         3.4        3.3       3.3       3.3       3.3       3.3       3.3       3.3       3.2
Baseline cabling = Double-link, parallel fiber
MPI penalty budget = 0.3 dB                  Reduce maximum channel insertion loss for MPI penalty > 0.35 dB.
Max allowable MPI penalty = 0.65 dB              Values in RED would be disallowed based on MPI penalty > 0.65 dB.

    July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507                                                 26

## Page 27

Cl. 183 – 800GBASE-LR4

                                                                                           Number of -45dB reflections
                                                      MPI Penalty (dB)
                                                                               0        1        2        3        4        5        6        7        8
                                                                      0       0.01      0.02      0.03      0.04      0.04      0.05      0.06      0.07      0.08
                                                                      1       0.04      0.05      0.06      0.07      0.08      0.09      0.11      0.12      0.13
                                                                      2       0.08      0.09      0.11      0.12      0.13      0.15      0.16      0.18      0.19                                                                                                                                                                                                                                                                                                                                                     reflections       3       0.14      0.15      0.17      0.19      0.22      0.22      0.24      0.25      0.27
                                                                                                                                                           -35dB       45       0.210.29      0.220.32      0.250.33      0.260.35      0.280.37      0.300.39      0.330.39      0.330.40      0.350.43
                                                              of       6       0.39      0.41      0.42      0.44      0.46      0.47      0.50      0.53      0.54
                                                                      7       0.51      0.51      0.55      0.55      0.57      0.61      0.60      0.60      0.66
                                                                      8       0.59      0.62      0.64      0.67      0.71      0.74      0.68      0.72      0.74                                                                                                                                                                                          Number
                                                                      9       0.73      0.80      0.78      0.76      0.80      0.81      0.82      0.80      0.86
                                                  Triple-link duplex cabling → MPI penalty budget = 0.4 dB.
                                 MPI penalty > 0.65 dB highlighted in RED.


                                                                                            Number of -45dB reflections
                                                     Max Channel IL (dB)
Cl. 183 – 800GBASE-LR4                                                      0        1        2        3        4        5        6        7        8
                                                                    0 to 4      6.3        6.3       6.3       6.3       6.3       6.3       6.3       6.3       6.3Target PAM4 SER = 9.6e-3
                                                                      5         6.3        6.3       6.3       6.3       6.3       6.3       6.3       6.3       6.3Extinction ratio = 3.5 dB                                                                                           -35dB
                                                             of        6         6.3        6.3       6.3       6.3       6.2       6.2       6.2       6.2       6.2
Insertion loss = 3.15 dB at mid-span
                                                                      7         6.2        6.2       6.1       6.2       6.1       6.1       6.1       6.1       6.0Monte Carlo iterations = 50M, conf. level = 1e-6                                                                              reflections                                                                      8         6.1        6.1       6.1       6.0       6.0       6.0       6.0       6.0       6.0                                                                                                                                                                                      Number                                                                      9         6.0        5.9       5.9       5.9       5.9       5.9       5.9       5.9       5.8
Baseline cabling = Triple-link, duplex fiber
MPI penalty budget = 0.4 dB                  Reduce maximum channel insertion loss for MPI penalty > 0.45 dB.
Max allowable MPI penalty = 0.65 dB              Values in RED would be disallowed based on MPI penalty > 0.65 dB.

    July 28, 2025                                                IEEE P802.3dj, johnson_3dj_01a_2507                                                 27
