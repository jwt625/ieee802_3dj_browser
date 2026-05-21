# MPI Penalty for Optical PMDs

## Page 1

MPI Penalty for Optical PMDs
  (Addressing comments 231, 232, 233, 234, 235)




         Ali Ghiasi - Ghiasi Quantum/Marvell





              IEEE 802.3dj Interim Meeting
                     Phoenix


                  January 20, 2025

## Page 2

Overview


Discrepancy in MPI penalty
Background on DGD penalty
MPI penalty clause 180
MPI penalty clause 181
MPI penalty clause 182
   – Some options to reduce200GBASE-DR-2 MPI Penalty
MPI penalty clause 183
Summary.





MPI/A. Ghiasi                                                           IEEE 802.3dJ Task Force                                                            2

## Page 3

Discrepancy in the MPI/DGD Penalties


Clause 180.7.3 supports 4 connectors at reflectance value listed below allocation of MPI/DGD penalty is
   0.1 dB
    –  With 4 connectors, maximum discreet reflectance -35 dB for 200GBASE-DR1 and -45 dB for 400GBASE-
       DR2/800GBASE-DR4/1.6TBASE-DR8
    –  Optical return loss (min) 27 dB for 200GBASE-DR1 and 37 dB for 400GBASE-DR2/800GBASE-DR4/1.6TBASE-DR8
Clause 181.7.3 at supports 4 connectors at reflectance value listed below and allocation of MPI/DGD
   penalty is 0.5 dB
    –  With 4 connectors maximum discreet reflectance -35 dB
    –  Optical return loss (min) 27 dB
Clause 182.7.3 allocation of MPI/DGD penalty is 0.4 dB
    –  Supports 6 connectors, maximum discreet reflectance -35 dB for 200GBASE-DR1-2 and -45 dB for 400GBASE-DR2-
       2/800GBASE-DR4-2/1.6TBASE-DR8-2
    –  Optical return loss (min) 25 dB for 200GBASE-DR1-2 and 37 dB for 400GBASE-DR2-2/800GBASE-DR4-2/1.6TBASE-
       DR8-2
Clause 183.7.3 allocation of MPI/DGD penalty is 0.5 dB for 800GBASE-FR4, 0.4 dB MPI and 0.7 dB DGD
    for 800GBASE-LR4
    –  With 6 connectors maximum discreet reflectance -38 dB for 800GBASE-FR4, and -35 dB for 800GBASE-LR4
    –  Optical return loss (min) 25 dB for 800GBASE-FR4 and 22 dB for 800GBASE-LR4
MPI penalty based on statistical model proposed by King_01a_01116_smf developed in 802.3bs has
   been adopted widely adopted for MPI penalty estimation.

MPI/A. Ghiasi                                                           IEEE 802.3dJ Task Force                                                            3

## Page 4

DGD Penalty for Clauses 180-183


kuschnerov_3dj_optx_01_230829 show
   worst case DGD penalty of 0.7 dB for
   clause 183 800GBASE-LR4 PMD for max
  DGD of 4 ps
    – 800GBASE-FR4 with max DGD of 2.3 ps
       has ~0.18 dB penalty
    – 800GBASE-FR4/DRx-2 with max DGD of
        2.3 ps has ~0.18 dB penalty
    – 800GBASE-FR4-500/DRx with max DGD of
       2.24 ps has ~0.18 dB penalty





       MPI/A. Ghiasi                                                           IEEE 802.3dJ Task Force                                                            4

## Page 5

MPI Penalty for Clause 180
Use 4 connectors with discrete reflectance of -35 dB for 200GBASE-DR and -45 dB for 400GBASE-
   DR2, 800GBASE-DR4, and 1.6TBASE-DR8 for mid-span channel IL=1.5 dB
    – 200GBASE-DR MPI penalty is ~0.4 dB +0.18 dB DGD, total penalty=0.58 dB, D1.3 MPI/DGP penalty= 0.1 dB
    – 400GBASE-DR2, 800GBASE-DR4, and 1.6TBASE-DR8 penalty is ~0.12 dB +0.18 dB DGD, total penalty=0.3 dB, D1.3
      MPI/DGP penalty= 0.1 dB.





         MPI/A. Ghiasi                                                           IEEE 802.3dJ Task Force                                                            5

## Page 6

MPI Penalty for Clause 181
Use 4 connectors with discrete reflectance
   of -35 dB for 800GBASE-FR4-500 for mid-
  span channel IL=1.75 dB
   – MPI penalty is ~0.41 dB with addition of
       0.18 dB DGD penalty total penalty 0.59 dB
   – In the D1.3 MPI/DGD penalty= 0.5 dB





   MPI/A. Ghiasi                                                           IEEE 802.3dJ Task Force                                                            6

## Page 7

MPI Penalty for Clause 182
Use 6 connectors with discrete reflectance of -35 dB for 200GBASE-DR-2 and -45 dB for
   400GBASE-DR2-2, 800GBASE-DR4-2, and 1.6TBASE-DR8-2 with mid-span loss of 2 dB
    – 200GBASE-DR-2 MPI penalty is ~0.45 dB +0.18 dB DGD total penalty=0.63 dB, D1.3 MPI/DGD penalty= 0.4 dB
    – 400GBASE-DR2-2, 800GBASE-DR4-2, and 1.6TBASE-DR8-2 penalty is ~0.1 dB +0.18 dB DGD total penalty=0.28
       dB, D1.3 MPI/DGD penalty= 0.4 dB.





   MPI/A. Ghiasi                                                           IEEE 802.3dJ Task Force                                                            7

## Page 8

Some Options to Reduce 200GBASE-DR-2 MPI Penalty

Options reducing MPI penalty such that total penalty meets current 0.4 dB
    –  Supporting 4 connectors at -35 dB then MPI penalty reduced to 0.28 dB with 0.18 dB DGD total penalty=0.46 dB
    –  Supporting 4 connectors at -38 dB then MPI penalty reduced to 0.17 dB with 0.18 dB DGD total penalty=0.36 dB





MPI/A. Ghiasi                                                           IEEE 802.3dJ Task Force                                                            8

## Page 9

MPI Penalty for Clause 183 800GBASE-FR4
Use 6 connectors with discrete reflectance
   of -38 dB for mid-span channel IL=2 dB
   – MPI penalty is ~0.23 dB with addition of
       0.18 dB DGD penalty total penalty 0.41 dB
   – In the D1.3 MPI/DGD penalty= 0.5 dB





   MPI/A. Ghiasi                                                           IEEE 802.3dJ Task Force                                                            9

## Page 10

MPI Penalty for Clause 183 800GBASE-LR4

Use 6 connectors with discrete
   reflectance of -35 dB for mid-span
   channel IL=3.2 dB
   – MPI penalty is ~0.32 dB
   – In the D1.3 MPI penalty= 0.4 dB





   MPI/A. Ghiasi                                                           IEEE 802.3dJ Task Force                                                           10

## Page 11

Summary


The biggest issue in D1.3 is associated with 200GBASE-DR and 200GBASE-DR-2 as these
  PMDs use connectors with lower return losses and current MPI allocation is not sufficient
   – With 35 dB connector return loss need to limit the number of connectors to 4, then only make a
        slight adjustment to the MPI penalty
           • MPI penalty for 400GBASE-DR2, 800GBASE-DR4, and 1.6TBASE-DR8 need to increase by ~0.1 dB
           • MPI penalty for 800GBASE-FR4-500 also need to increase by ~0.1 dB
Clause 182 400GBASE-DR2-2, 800GBASE-DR4-2, and 1.6TBASE-DR8-2 allocated MPI
   penalty is slightly larger than needed for of SER=9.6E-3, MPI can be reduced by ~0.1 dB
   – Keeping the current 0.4 dB MPI penalty for 400GBASE-DR2-2, 800GBASE-DR4-2, and 1.6TBASE-DR8-
      2 is a better option
           • Allows to reconcile with 200GBASE-DR-2 as 0.4 dB MPI penalty is sufficient for this PMD if the # of
           connectors are reduced to 4
Clause 183 allocated MPI/DGD slightly larger than needed at SER=9.6E-3 and MPI can be
   reduced by ~0.1 dB.



MPI/A. Ghiasi                                                           IEEE 802.3dJ Task Force                                                           11

## Page 12

Thank You!





                                                                      IEEE 802.3dJ Task ForceMPI/ A. Ghiasi                                                                                                                              12
