# Revisiting MPI Penalty for Optical PMDs

## Page 1

Revisiting MPI Penalty for Optical PMDs





                   Ali Ghiasi - Ghiasi Quantum/Marvell





                           IEEE 802.3dj Meeting
                     New Orleans


                      May 12, 2025

## Page 2

Supporters


John Johnson – Broadcom
Gary Nicoll – Cisco
Vipul Bhatt – Coherent
Chris Cole – Coherent
Haifeng Liu – HG Genuine
Ahmad El-Chayeb – Keysight
Mike Dudek – Marvell
Mark Kimber – Semtech
Frank Chang – Source Photonics.





A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            2

## Page 3

Overview


Background on DGD penalty
Background on MPI penalties
Correcting MPI spreadsheet for PAM4
Revisiting cable plants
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
   – 180.7.3 has allocation of 0.1 dB MPI/DGD penalty to support DR double links with 6 discrete
       reflectance at @-45 dB discrete reflectance channel IL=3 dB
   – 181.7.3 has allocation of 0.5 dB MPI/DGD penalty to support 800GBASE-FR4-500 double link with 4
        discrete reflectance @-35 and 4 discrete reflectance @-45 dB channel IL=3.5 dB
   – 182.7.3 has allocation of 0.4 dB MPI/DGD penalty to support DR-2 double links with 4 discrete
       reflectance at @-35 dB and 4 discrete reflectance @-45 dB channel IL=4 dB
   – 183.7.3 has allocation of 0.4 dB MPI/DGD penalty to support 800GBASE-FR4 double-link with 4 MPO
      @-45 dB and 4 LC@-35 dB discrete reflectance and channel ILmax=4 dB
johnson_3dj_adhoc_01_250220 additional background on the history of MPI penalty and there
  may be good reason to revisit some of the underlaying assumptions
Reconciling PC and APC MPI penalties is top priority for 802.3dj
   –  Its also time to revisit underlaying MPI assumptions which applies to all clauses.


MPI/A. Ghiasi                                                           IEEE 802.3dJ Task Force                                                            5

## Page 6

Correcting Input BER for PAM4 in King Spreadsheet

The intention of J. King likely was to input NRZ BER into cell A5 but we have been
   inputting PAM4 BER into cell A5
   –  Cell E4 based on on PAMx converts the cell A5 NRZ BER into PAMx BER in cell EE(
   – To use J. King spreadsheet for PAM4 convert the PAM4 BER to NRZ BER by x4/3, see below.





A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            6

## Page 7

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

        A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            7

## Page 8

Underlaying MPI Penalty Assumptions


Underlaying assumptions in the 802.3bs/cd  Proposed assumptions for 802.3dj
    –  Cable plant follow double or triple link model          –  Cable plant follow double or triple link model
    – Max loss at the end of cable plant                  –  Placing 1/2 of the loss in middle of cable
    –  Cell A5 in J. King spreadsheet require inputting         – LC reflectance -35 dB
     PAM2 BER but inadvertently PAM4 BER was used       – MPO reflectance -45 dB
         in this cell for bs/cd MPI estimates, for correct                                                 – ER=3.5 dB (min allowed) to better support 200G SiP
      MPI calculation convert PAM4 BER by 4/3 in cell
                                                 – BER 2.28E-4 for CL180 and 182, BER 4.8E-3 for      A5 to convert back to NRZ
                                                         CL182 and 183
    – LC reflectance -35 dB
                                                 – MPI penalty extrapolation for now keep at 1E-6 but
    – MPO reflectance -45 dB                                                  when cross-penalty due to TDECQ eye-closure is
    – ER=5 dB                                                                 included then penalty extrapolation can be reduced
    – BER 2E-4                                                   to 1E-5 based on improved SMF channel model as
    – MPI penalty extrapolated to 1E-6                               in rodes_3dj_01a_2401.





  A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                           8

## Page 9

MPI Penalty as Function of ER

CL 180 DR and CL 181 FR4-500 MPI penalty as
   function of ER for double llink configurations as
   on page 7
    – MPI penalties for extinction ratio from 5.0 dB to
        2.5 dB based on the input that 200G SiP MZM
         typically operate closer to 3.5 dB
            •  Original analysis in 802.3bs
           liu_3bs_01a_0316 assumed ER of 5 dB with
            the full channel IL at TP3 input
            •  This analysis assumes ½ of loss placed at
           mid-span
            •  Slight MPI penalty increase due to lower
            channel loss is offsetted by correcting PAM4                                       802.3dj
          BER in King Spreadsheet                                                       Proposed ER                                                                                                                     802.3bs/CD
                                                                                                        Assumed ER   – The cross-penalty due to ISI impaired pulse
          is similar effect to ER penalty except ISI
       cross-penalty also has pattern dependency.





   A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            9

## Page 10

Best Method to Reconcile MPI Penalty for Mixed MPO/LC PMDs


traverso_3cd_01_0317 proposed method can reconcile MPI penalty in mixed mode PMDs such as for
   200GBASE-DR and 00GBASE-DR-2
    – Row 0 with 0 >-45 dB and ≤-35 dB reflectance is the MPI for double link MPO cable plant
    – Row 0 with 0 >-45 dB and ≤-35 dB reflectance is used for MPI allocation of double link LC cable plant but cable
        plant loss are reduced with additional number of discrete reflectance's (LC) >-45 and ≤-35 dB
Extending clause 180 DR MPI-loss trade off can be applied to DR-2, FR4-500, FR4, and LR4 as suggested
   in Johnson_3dj_01_2505.





           MPI Penalty Calculation Table from Traverso





       A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                           10

## Page 11

Clause 180 DR Link MPI Penalty

Double link with 6 MPO connectors
   – MPI penalty is ~0.15 dB at confidence 1E-6 after correcting for PAM4 BER and placing half the
        loss in the middle of the link.





  A. Ghiasi                                                               IEEE 802.3 BS Task Force                                                           11

## Page 12

Clause 181 FR4-500 Link MPI Penalty

Double link with 4 LC and 4 MPO
    – MPI penalty is ~0.5 dB at confidence 1E-6 after correcting for PAM4 BER and placing half the loss in the
       middle of the link.





  A. Ghiasi                                                               IEEE 802.3 BS Task Force                                                           12

## Page 13

Clause 182 DR-2 MPI Penalty
Double link with 4 LC and 4 MPO
   – MPI penalty is ~0.09 dB at confidence 1E-6 after correcting for PAM4 BER and placing half the
        loss in the middle of the link.





  A. Ghiasi                                                               IEEE 802.3 BS Task Force                                                           13

## Page 14

Clause 183 FR4 MPI Penalty

For Double link 4 LC and 4 MPO connectors
   – MPI penalty is ~0.3 dB at confidence 1E-6 after correcting for PAM4 BER and placing half the loss in the
       middle of the link.





  A. Ghiasi                                                               IEEE 802.3 BS Task Force                                                           14

## Page 15

Summary of MPI/DGD Penalties


MPI/DGD penalty must be sufficient to support expected double or triple link
   configuration.

   Clause        PMD      MPI Penalty  DGD Penalty  MPI Penalty  DGD Penalty     Proposed     Propsoed
                              DJ D1.5       DJ D1.5        Calculation    Estimate      MPI Penalty  DGD Penalty


  180            DR                   0.1 dB*               0.15 dB        0.18 dB               0.33 dB*

  181            FR4-500                 0.5 dB*                 0.5 dB        0.18 dB               0.68 dB*

  182             DR-2                  0.4 dB*               0.09 dB        0.18 dB               0.27 dB*

  183             FR4                   0.5 dB*                 0.3 dB        0.18 dB               0.48 dB*

  183              LR4            0.4 dB         0.7 dB         0.4 dB         0.7 dB        NC         NC

  * These PMDs have combined MPI/DGD penalties





A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                           15

## Page 16

Summary
The MPI/DGD penalties must be sufficient to support the underlying double or tipple link configurations
    –  Current combined MPI+DGD penalties of 0.1 dB for CL180 PMDs is insufficient to support double link with 6 MPOs
    –  Current combined MPI+DGD penalties of 0.1 dB for CL181 PMDs is insufficient to support double link with 4 MPOs
       and 4 LCs
    –  Current combined MPI+DGD penalties of 0.4 dB for CL182 PMDs is 0.13 dB excess allocation to support double link
        with 6 MPOs
    –  Current combined MPI+DGD penalties of 0.5 dB for CL183 800GBASE-FR4 PMDs is about the right allocation to
        support double link with 4 MPOs and 4 LCs
    –  Current combined MPI+DGD penalties of 0.4/0.7 dB for CL183 800GBASE-LR4 PMDs is about the right allocation to
        support triple configuration with 6 LC and 4 MPOs
Trading off MPI penalty vs channel IL as in Table 180-12 allow supporting greater set of channel
   configurations but the MPI/DGD penalty must be sufficient to support the basic link configuration
Current MPI penalty doesn’t account cross-penalty where low transition (low ISI) reflected pulse interfere
   with high transition (high ISI TDECQ ~ 3 dB)
    –  In worst case the MPI penalty may double – such even frequency would be low and data dependent
              •  For now there is ~0.05 dB of margin allocated to ISI cross-penalty by using confidence level of 1E-6 instead of 1E-5
              •  Best option is to develop a model for ISI cross-penalty then do a combined Monte Carlo
              •  Other option is to further reduce ER as ISI cross-penalty effect is like MPI penalty due to ER
    –  Effects of ISI cross-penalty needs more study as doubling MPI penalty would be excessive and costly!

MPI/A. Ghiasi                                                           IEEE 802.3dJ Task Force                                                              To 16

## Page 17

Thank You!





                                                                      IEEE 802.3dJ Task ForceMPI/A. Ghiasi                                                                                                                               17
