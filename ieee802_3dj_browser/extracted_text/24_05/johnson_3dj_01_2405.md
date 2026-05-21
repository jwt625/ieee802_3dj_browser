# Supporting explanations for P802.3dj draft D1.0 comments

## Page 1

Supporting explanations for
   P802.3dj draft D1.0 comments

                         John Johnson, Broadcom

                        May 13, 2024





5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_01_2405                                      1

## Page 2

Comments against P802.3dj draft D1.0


1.   Addition of TX Channel requirements sub-clauses 180.8.5.1 and 182.8.5.1, including
     Transmitter compliance channel specifications tables with correct ORL requirements, rather
    than referencing 121.8.5.2 (D1.0 comments #001, 003)
2.   Proposed values for Total average launch power (max) TBD’s in Tables 181-5 and 183-6
    (800GBASE-FR4-500 and -FR4) (D1.0 comments #006, 007)
3.   Proposed values for Difference in launch power between any two lanes (OMAouter) (max)
     TBD’s in Tables 181-5 and 183-6 (800GBASE-FR4-500 and -FR4) (D1.0 comments #008, 009)
4.   Proposed values for Difference in receive power between any two lanes (OMAouter) (max) TBD
     in Tables 181-6 and 183-7 (800GBASE-FR4-500 and -FR4) (D1.0 comments #010, 011)
5.  Use of max(TECQ, TDECQ) in place in Table 183-6 (800GBASE-FR4/LR4) and elsewhere in clause
     183. (D1.0 comment #012)
6.   Population of TBD clauses 183.7.1 and 183.7.2 with text from clauses 182.7.1 and 182.7.2.
     (D1.0 comments #125, 126)
7.   Addition of informative MPI and DGD penalty allocation to Link power budgets in Tables 180-9
    (500m DRn) and 181-7 (800GBASE-FR4-500). (D1.0 comments #127, 128)




5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_01_2405                                      2

## Page 3

1. TX Channel requirements
 (D1.0 comments #001, 003)





                                                                                  •  180.8.5 points to 121.8.5.2 for TX channel requirements
                                                                                  •  Table 121-11 in 121.8.5.2 lists ORL = 21.4 dB for
                                                          200GBASE-DR4
                                                                                                    •   This ORL matches 400G/800G/1.6TBASE-DRn, but not
                                                                          200GBASE-DR1, which is 15.5 dB
                                                                                                    •  A similar issue occurs in 182.8.5 with the ORL for
                                                                            200GBASE-FR1, which is 17.1 dB, not 21.4 dB.
                                                                                  •  Proposed change:
                                                                                                    •  Add a new exception to the list: “The optical return loss is
                                                                                    as given in Table 180-6” (or Table 182-7, as appropriate)



5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_01_2405                                      3

## Page 4

2. Total average launch power (max)
(D1.0 comments #006, 007)

• Total average launch power(max) is TBD in
  Table 181-5 (800GBASE-FR4-500) and Table
 183-6 (800GBASE-FR4)                                                                                                                                 Average launch
                                                                                                                                                                          Total average
                                                                                  PMD          power, each lane
                                                                                                                                                         launch power (max)
                                                                                                                                        (max)• In 50G/L and 100G/L FR4 and LR4 PMDs,
  this is simply the Average launch power,                   200GBASE-FR4200GBASE-LR4             4.75.3                10.711.3
                                                                                                        400GBASE-FR4             4.4                10.4
 each lane(max) + 6 dB.                                                       400GBASE-LR4-6            5.1                11.1
                                                                                                        800GBASE-FR4-500           4.9               10.9
                                                                                                        800GBASE-FR4             4.9               10.9• There is no obvious reason not to follow the

                                                                                                                                        Values in dBm same methodology for 800GBASE-FR4-500
 and 800GBASE-FR4 for D1.1.
• Propose to replace the TBD’s with 10.9 dBm
  in both tables.



5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_01_2405                                      4

## Page 5

3. Difference in launch power between any
two lanes (OMAouter) (max)
 (D1.0 comments #008, 009)

• Difference in launch power between
  any two lanes (OMAouter)(max) is TBD
                                                                                                        Outer Optical     Outer Optical                        Difference in  in Table 181-5 (800GBASE-FR4-500)
 and Table 183-6 (800GBASE-FR4)                  PMD           ModulationAmplitude       ModulationAmplitude    OMAouter(max)minus      betweenlaunch powerany two
                                                                                                      (OMAouter), each (OMAouter), each  OMAouter(min)  lanes (OMAouter)
                                                                                                                    lane (max)        lane (min)                          (max)• In 50G/L and 100G/L FR4 and LR4
 PMDs, this is given as OMAouter(max)          200GBASE-FR4            2.8                -3                5.8             4
                                                                                 200GBASE-LR4            4.5                -1.2               5.7             4  – OMAouter(min) or 4 dB, whichever is
  smaller.                                                               400GBASE-FR4            3.7                -0.2               3.9               3.9                                                                                  400GBASE-LR4-6           4.4               0.3               4.1             4
                                                                                800GBASE-FR4-500          4.8               0.8             4              4• There is no obvious reason not to                                                                                800GBASE-FR4            4.8               0.8             4              4
  follow the same methodology for
  800GBASE-FR4-500 and 800GBASE-FR4                                                Values in dB, dBm
  for D1.1.
• Propose to replace the TBD’s with 4 dB
  in both tables.



5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_01_2405                                      5

## Page 6

4. Difference in receive power between any
two lanes (OMAouter) (max)
(D1.0 comments #010, 011)
• Difference in receive power between any
 two lanes (OMAouter)(max) is TBD in Table
  181-6 (800GBASE-FR4-500) and Table 183-
 7 (800GBASE-FR4)
                                                                                                                                         Difference in      Difference in
                                                                                                                                 launch power     receive power• In 50G/L and 100G/L FR4 PMDs, this is                        PMD        between any two between any two
                                                                                                                                       lanes (OMAouter) lanes (OMAouter)  given as OMAouter(max) – OMAouter(min)
  + 0.1 or 0.2 dB.                                                                                                (max)            (max)
     • The 0.1-0.2 dB presumably accounts for the                        200GBASE-FR4400GBASE-FR4            3.94                4.14.1
       difference in attenuation between the two                        800GBASE-FR4-500         4                4.1
      extreme wavelengths.                                                       800GBASE-FR4           4                4.1

                                                                                                                                  Values in dB• There is no obvious reason not to follow
  the same methodology for 800GBASE-FR4-
 500 and 800GBASE-FR4 for D1.1.
• Propose to replace the TBD’s with 4.1 dB in
  both tables.


5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_01_2405                                      6

## Page 7

5. Use of max(TECQ, TDECQ) in Clause 183
 (D1.0 comment #012)

• A TX must be compliant over the full range of fiber length
  (chromatic dispersion), so the use of TDECQ alone is insufficient to
  determine Outer Optical Modulation Amplitude (OMAouter), each
  lane (min) in Table 183-6 (800GBASE-FR4/LR4).
      •  It’s possible to bias an EAM such that TDECQ < TECQ when the EAM has
       non-zero chirp and the fiber has significant dispersion
       (Johnson_3df_01a_221011)
      •  This TX spec methodology is already adopted in clauses 180, 181 and
       182.
• Propose to replace TDECQ with max(TECQ, TDECQ) in Table 183-6.
      • Note that “-0.1 + max(TECQ, TDECQ)” is already in Equation 183-1
       referenced in Table 183-6.
      •  For consistency with clauses 180-182, replace "Equation 183-1" with
        "-0.1 + max(TECQ, TDECQ)" in Table 183-6, and delete Equation 183-1 on
      page 435, line 20. (not sure why it’s there)
      • Update Figures 183-3, 183-5, 183-6 and associated descriptive text with
      max(TECQ, TDECQ).





 5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_01_2405                                      7

## Page 8

6. Population of clauses 183.7.1 and 183.7.2
 (D1.0 comments #125, 126)

                                                                                              183.7.1
• Clause 183.7.1 Optical fiber cable is TBD.
     • The specs in this clause are simply reporting
       values from external fiber cabling standards.
     • There is no difference between the fiber
       cable specs to be used for the FR4/LR4                                      183–XX
     PMDs, and any other PMD.
     • Propose to use the same text and table as
       given in 182.7.1.
• Clause 183.7.2 Optical fiber connection is
  TBD.
     • Propose to use the same text as given in
       182.7.2: "An optical fiber connection, as
     shown in Figure 183–7, consists of a mated
       pair of optical connectors."                                        183.7.2
     • Since this is a basic definition of terms, it                                               183–7
      should not be controversial.





5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_01_2405                                      8

## Page 9

7. Informative MPI and DGD power penalties
  (D1.0 comments #127, 128)


• The link power budget does not explicitly say
  what the penalty allocation is for MPI and DGD.
     •  It's only implied by the difference between
       Allocation for penalties (for max TDECQ) and
      TDECQ(max).
     • This makes it hard for average readers to understand
      the power budget.
• Propose to add to the footnotes on the link                                  0.1 dB for MPI and DGDThispenalties.value includes an allocation of
  power budget tables an informative value for the
  MPI and DGD penalty
     • Table 180-9, footnote (b). Add: "This value includes
      an allocation of 0.1 dB for MPI and DGD penalties."
     • Table 181-7, footnote (d). Add: "This value includes
      an allocation of 0.5 dB for MPI and DGD penalties."





                                                                                                                   This value includes an allocation of 0.5 dB for MPI and DGD penalties.

   5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_01_2405                                      9

## Page 10

Thank you





5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_01_2405                                    10
