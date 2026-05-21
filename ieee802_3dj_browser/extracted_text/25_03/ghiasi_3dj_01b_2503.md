# Revisiting MPI Penalty for Optical PMDs

## Page 1

Revisiting MPI Penalty for Optical PMDs
             (Addressing comments 143, 145, 147, 149)




                   Ali Ghiasi - Ghiasi Quantum/Marvell





                           IEEE 802.3dj Meeting
                                  Atlanta


                        March 10, 2025

## Page 2

Supporters


John Johnson – Broadcom
Gary Nicoll – Cisco
Vipul Bhatt – Coherent
Chris Cole – Coherent
Haifeng Liu – HG Genuine
Mike Dudek – Marvell
Mark Kimber – Semtech.





A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            2

## Page 3

Overview


Background on DGD penalty
Background on MPI penalties
Revisiting cable plants
CL180/182 MPI penalties discrepancies
Reconciling discrepancy in CL180/182 with method of CL140
Underlaying MPI assumptions
Few MPI analysis
Summary.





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
For PMDs listing combined DGD/MPI
   penalty the MPI value should be added
   to the above values of DGDs.





       MPI/A. Ghiasi                                                           IEEE 802.3dJ Task Force                                                            4

## Page 5

Revisiting the MPI/DGD Penalties


MPI penalty based on statistical model proposed by King_01a_01116_smf developed in 802.3bs
   has been adopted for MPI penalty estimation
   – 802.3bs MPI analysis was based on assumption in liu_3bs_01a_0316
   – 802.3cd MPI analysis and how to reconcile PC and APC connectors penalties was based on
       traverso_3cd_01_0317
ghiasi_3dj_02_2501 raised concern regarding fixed allocation of MPI penalties
   – 180.7.3 has allocation of 0.1 dB MPI/DGD penalty to support 200GBASE-DR1 @-35 dB discrete
       reflectance and 400GBASE-DR2/800GBASE-DR4/1.6TBASE-DR8 @-45 dB discrete reflectance
   – 182.7.3 has allocation of 0.4 dB MPI/DGD penalty to support 200GBASE-DR1-2 @-35 dB discrete
       reflectance and 400GBASE-DR2-2/800GBASE-DR4-2/1.6TBASE-DR8-2 @-45 dB discrete reflectance
   – Clause 181.7.3 and 183.7.3 generally is acceptable but may want to revisit some of the assumptions
      and make adjustment accordingly
johnson_3dj_adhoc_01_250220 additional background on the history of MPI penalty and there
  may be good reason to revisit some of the underlaying assumptions
Reconciling PC and APC MPI penalties is top priority for 802.3dj
   –  Its also time to revisit underlaying MPI assumptions which applies to all clauses.



MPI/A. Ghiasi                                                           IEEE 802.3dJ Task Force                                                            5

## Page 6

Cable Plants
  Cable plant model per kolesar_3bs_01_0514 double and triple link and nicholl_3bs_01a_0316
      for MPI calculations
     – Are these acceptable cable plant assumptions for 802.3dj optical PMDs?

 200GBASE-DR          •  Double-link
                                                                                                      2-f 200GBASE-DR-2                                   fan-out              fan-out           fan-out             fan-out                                                      2-f cord                              cord                                    6 LC                                                               array cable                          array cable
 800GBASE-FR4-500           2-fiber xcvr                                                                                               2-fiber xcvr
                                                                                           + 4 MPOs
 800GBASE-FR4                                 MDI(LC)                                                                   MDI(LC))
                                           LC  MPO     MPO   LC     LC  MPO     MPO   LC
400GBASE-DR2
400GBASE-DR2-2        •  Double-link
800GBASE-DR4
                                                   array cord     array cable      array cord       array cable     array cord              6 MPO800GBASE-DR2-4                   parallel xcvr                                                                                          parallel xcvr
1.6TGBASE-DR8                               MDI(MPO)                                                  MDI(MPO)                                  MPO                                             MPO      MPO       MPO1.6TGBASE-DR8-2

                   •   Triple-link
                                                                                              8 LC
800GBASE-LR4                         fan-out              fan-out                                   fan-out              fan-out                                         2-f cord                                                     OSP cable                                                                                                                                                              2-f cord          + 4 MPO                                                    array cable           2-f cord                                                                                                                 2-f cord         array cable
                          2-fiber xcvr                                                                                                                         2-fiber xcvr

                         MDI(LC)                                                                                     MDI(LC)
                                                                             LC      LC  MPO    MPO   LC                                   LC   MPO    MPO   LC    LC

        A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            6

## Page 7

Current Clause 180/182 Discrepancies

Clause 180 allocate 0.1 dB of MPI and DGD penalties for both LC and MPO cable plants
   – See footnote in table 180-9
Clause 182 allocate 0.4 dB of MPI and DGD penalties for both LC and MPO cable plants
   – See footnote in table 182-9


                           Table 180-12/182-12- Maximum value of each discrete reflectance





   A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            7

## Page 8

Best Method to Reconcile MPI Penalty for Mixed MPO/LC PMDs

Clause 180 and 182 PMDs both use double link cable plant and using fixed MPI penalty doesn’t work
  when LC reflectance is -35 dB and MPO -45 dB
    – 2 fibers LC for 200GBASE-DR and 200GBASE-DR-2
    –  Parallel fiber MPO for 400GBASE-DR2, 400GBASE-DR2-2, 800GBASE-DR4, 800GBASE-DR2-4, 1.6TGBASE-DR8,
       1.6TGBASE-DR8-2
traverso_3cd_01_0317 proposed method can reconcile MPI penalty in mixed mode PMDs such as for
   200GBASE-DR and 00GBASE-DR-2
    – Row 0 with 0 >-45 dB and ≤-35 dB reflectance is the MPI for double link MPO cable plant
    – Row 0 with 0 >-45 dB and ≤-35 dB reflectance is used for MPI allocation of double link LC cable plant but cable
        plant loss are reduced with additional number of discrete reflectance's (LC) >-45 and ≤-35 dB.

           MPI Penalty Calculation Table from Traverso





       A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            8

## Page 9

Underlaying MPI Penalty Assumptions


Underlaying assumptions in the 802.3bs/cd  Proposed assumptions for 802.3dj
    –  Cable plant follow double or tipple link model          –  Cable plant follow double or tipple link model
    – Max loss at the end of cable plant                  –  Placing 3/4 of loss in middle of cable *
    – LC reflectance -35 dB                            – LC reflectance -35 dB
    – MPO reflectance -45 dB                          – MPO reflectance -45 dB
    – ER=5 dB                                     – ER=3.5 dB (min allowed) to better support 200G SiP
    – BER 2E-4                                    – BER 2.28E-4 for CL180 and 182, BER 4.8E-3 for
                                                         CL182 and 183
                                                 – Given the work done to improve SMF channel    – MPI penalty extrapolated to 1E-6
                                                       model rodes_3dj_01a_2401 through Monte Carlo
                                                                        Analysis, extrapolation to 1E-5 is sufficient.





                                                                        * MPI penalty is ~ the same as putting 100% of loss at RX input.


  A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                           9

## Page 10

Adding Loss in the Middle vs the End

Adding Loss at middle result in higher MPI (Double link with 4 LC and 4 MPO)
    –  At confidence 1E-5 adding loss in the middle result in MPI penalty of 0.4 dB vs 0.45 dB with loss at the end
    –  Putting the loss in the middle seems more reasonable but we may not want to use max loss in the middle!





  A. Ghiasi                                                               IEEE 802.3 BS Task Force                                                           10

## Page 11

MPI for 3.5 and 5 dB ER

For Double link with 4 LC and 4 MPO with max loss in the middle
    – ER of 3.5 dB results in MPI penalty of 0.4 dB
    – ER of 5.0 dB result in MPI penalty of 0.27 dB!





  A. Ghiasi                                                               IEEE 802.3 BS Task Force                                                           11

## Page 12

MPI Penalty as Function of ER

MPI penalty as function of ER for
    link configuration on previous page
    –  802.3bs/cd calculated MPI penalty
       with max loss at receive end with
      assumed ER=5 dB                                                               802.3bj Need to
    – More typical cable plant have max                                            Calculated MPI
                                                                                                          in this region
        loss is in the middle
             •  Loss in the middle has slightly lower
          MPI penalty
             •  Putting ~75% of loss in the middle
            produces about the same MPI and                                                                                                                         802.3bs/CD
          more aligned with cable plant                                                                                                                                      Calculated MPI
    – 200G SiP MZM typically operate                                                                                          at this point
        closer to 3.5 dB





   A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                           12

## Page 13

Summary

The biggest issue in D1.4 is associated with 200GBASE-DR and 200GBASE-DR-2 PMDs as they use LC
   connector with reflectance of -35 dB with fixed MPI penalty allocation
    –  Use of Method in CL140 (Table 140-12) reducing maximum cable plant loss to offset increased MPI as result of LC -35
      dB connectors
Assuming use of CL140 MPI-loss trade off Clauses 180 and 182 total allocated penalty must be adjusted to
   support MPI+DGD penalties without any LC -35 dB connectors
    –  Current CL180 with combined MPI+DGD penalties of 0.1 dB insufficient to support these penalties
Key items for the task force is to decide on the MPI calculation conditions
   – Cable plant follows double or tipple link model
   – Where and how much loss to place for MPI analysis
   – LC reflectance -35 dB and MPO reflectance -45 dB
   – ER=3.5 dB (min) better aligned with 200G SiP MZM
   – BER 2.28E-4 for CL180 and 182, BER 4.8E-3 for CL182 and 183
   – Confidence level at 1E-5
After agreeing on the underlaying assumption next step is updating MPI penalty for all the clauses
    –  All incorporate CL140 MPI-loss trade-off for CL180 and 182 PMDs.




MPI/A. Ghiasi                                                           IEEE 802.3dJ Task Force                                                           13

## Page 14

Thank You!





                                                                      IEEE 802.3dJ Task ForceMPI/A. Ghiasi                                                                                                                               14
