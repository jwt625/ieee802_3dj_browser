# Proposal for P802.3dj MPI penalty calculation and specification

## Page 1

Proposal for P802.3dj MPI
       penalty calculation and
             specification


                         John Johnson, Broadcom





05/12/25                                                    IEEE P802.3dj, johnson_3dj_01a_2505                                                  1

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




05/12/25                                                    IEEE P802.3dj, johnson_3dj_01a_2505                                                  2

## Page 3

MPI calculation and specification

• Johnson_3dj_01a_2503 discussed the path to consensus on MPI simulation parameters
  and spec methodology for 3dj PMDs.
• There was consensus that the MPI penalty allocations and the underlying MPI Monte
  Carlo calculation parameters should be more conservative than what was used in
  802.3bs/cd.
     • Use more conservative ER and IL values and keep the 1e-6 confidence level.
     • Non-linear addition of ISI and MPI penalties (Pcross) was raised but is not addressed here.
• There was consensus that the MPI penalty spec method of Table 140-13, included as
  Table 180-12 in D1.5, should be adopted for all 3dj PMDs.
     • Allows more general fiber cabling models with arbitrary numbers of connectors
     • Allows trading off channel insertion loss for MPI penalty
     • Constructing the table requires definition of two MPI values:
             • MPI penalty budget at maximum channel insertion loss
             • Maximum allowable MPI penalty that can be compensated by channel insertion loss reduction
• This contribution presents a set of proposed MPI calculations and spec changes based on
  the assumptions listed above, with the goal of submitting them as comments against
  Working Group draft D2.0.



05/12/25                                                    IEEE P802.3dj, johnson_3dj_01a_2505                                                  3

## Page 4

Summary of MPI calculation parameters

                                                Proposed                                  802.3bs/cd                     Approx MPI
          Parameter                                  802.3dj                     Comments
                                parameters                         penalty, dB
                                                 parameters

                                                   4.56e-4 (FECo)         0          Penalty is reduced
           Target SER                 4.8e-4
                                                     9.6e-3 (FECi)          -0.15           for FECi PMDs

       Extinction ratio (dB)               4.5               3.5             +0.18      More conservative

                                                        Half Max IL at
        Insertion loss (dB)      Max IL at RX end                        +0.05      More conservative
                                                  mid-span

    Monte Carlo Confidence
                                              1e-6                    0          No change
      (Channel Probability)

                                                -26 (TX/RX MDI)
  Connector Reflectivities (dB)                    -35 (LC)                   0          No change
                                                   -45 (MPO)

                                        Double link parallel (DRn)
  Baseline Fiber Cabling Model
                                        Double link duplex (FR4)             0          No change
     used in Power Budget                                                     Triple link duplex (LR4)



05/12/25                                                    IEEE P802.3dj, johnson_3dj_01a_2505                                                  4

## Page 5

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
   05/12/25                                                    IEEE P802.3dj, johnson_3dj_01a_2505                                                  5

## Page 6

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

   05/12/25                                                    IEEE P802.3dj, johnson_3dj_01a_2505                                                  6

## Page 7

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
   05/12/25                                                    IEEE P802.3dj, johnson_3dj_01a_2505                                                  7

## Page 8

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

   05/12/25                                                    IEEE P802.3dj, johnson_3dj_01a_2505                                                  8

## Page 9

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

   05/12/25                                                    IEEE P802.3dj, johnson_3dj_01a_2505                                                  9

## Page 10

MPI and DGD penalty budget proposal

                                                                           • The table at left shows a comparison
                   P802.3dj draft D1.5         Ghiasi_3dj_01_2503        This Proposal          of existing and proposed MPI and
                                            DGD penalty budgets.
            MPI     DGD                MPI               MPI      DGD
  802.3dj                                           DGD                                                                         D1.5 doesn’t break out MPI and DGD              Penalty    Penalty   DGD_max    Penalty                                                                       Penalty     Penalty              •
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


       05/12/25                                                    IEEE P802.3dj, johnson_3dj_01a_2505                                                 10

## Page 11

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

    05/12/25                                                    IEEE P802.3dj, johnson_3dj_01a_2505                                                 11

## Page 12

Discussion

• This contribution presents a set of proposed MPI calculations and spec
 changes to be submitted against D2.0.
• The parameters used for the MPI calculations are the same or more
  conservative than used previously for 802.3bs/cd.
• New tables of max channel insertion loss as a function of connector
  reflectivity are generated for each PMD.
     • 0.65dB MPI penalty is proposed as an upper limit for allowed insertion loss tradeoff.
• New power budgets are calculated using MPI penalties for baseline fiber
  cabling models using DGD penalties proposed in ghiasi_3dj_01_2503.
     • The resulting differences in power budgets are < 0.2dB.
• The power budget changes result in small changes to the TX and RX spec
  tables in Cl. 180, 181 and 182.
     • No changes are required for Cl. 183 because the power budgets are unchanged.


05/12/25                                                    IEEE P802.3dj, johnson_3dj_01a_2505                                                 12

## Page 13

Thank You





05/12/25                                                    IEEE P802.3dj, johnson_3dj_01a_2505                                                 13

## Page 14

Appendix





05/12/25                                                    IEEE P802.3dj, johnson_3dj_01a_2505                                                 14

## Page 15

Fiber cabling models adopted by P802.3bs
(Nicholl_3bs_01a_0316)





05/12/25                                                    IEEE P802.3dj, johnson_3dj_01a_2505                                                 15

## Page 16

Specification Method 2: Variable MPI penalty

• MPI penalty is calculated over a
 broad range of cable models.
• As MPI penalty increases, link
 power budget is shifted from                               MPO connectors
  channel insertion loss to penalties.
• Pros:
     • Link power budget is a constant.              LC connectors
     • Channel IL is easily measured.
     • More connectors can be
     accommodated by procuring lower
      loss connectors and cables.
• Cons:                                              No adjustment for              Double link,
                                                          MPI penalty < 0.15 dB            duplex fiber case     • Channel IL is not a constant,
      complicating network design.
                                                  -35dB and -45dB are used in the simulations, even though
                                                     these are the worst cases for each class of connector.


05/12/25                                                    IEEE P802.3dj, johnson_3dj_01a_2505                                                 16
