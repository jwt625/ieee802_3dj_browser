# aseline Proposal to Satisfy the Objective: Define a physical layer specification that supports 800 Gb/s operation over 4 wavelengths over a single SMF in each direction with lengths up to at least 500m

## Page 1

Baseline Proposal to Satisfy the Objective: Define a physical
 layer specification that supports 800 Gb/s operation over 4
wavelengths over a single SMF in each direction with lengths
                up to at least 500m

                                 Brian Welch (Cisco)
                           John Johnson (Broadcom)
                                    Piers Dawe (Nvidia)
                          Frank Chang (Source Photonics)





                                                 IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  1

## Page 2

Contributors and Supporters

• Zvi Rechtman (Nvidia)                • Dave Cassan (Alphawave Semi)
• Vasu Parthasarathy (Broadcom)     • David Ofelt (Juniper Networks)
• Sridhar Ramesh (Maxlinear)         • Matt Brown (Alphawave Semi)
• Drew Guckenberger (Maxlinear)    • Mark Kimber (Semtech)
• Rang-Chen (Ryan) Yu (InnoLight)    • Roberto Rodes (Coherent)
• Kent Lusted (Intel)
• Jeffery Maki (Juniper Networks)
• Ryan Latchman (Macom)




                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  2

## Page 3

Caveats and Disclaimers

• In this presentation we are using the temporary nomenclature 800G-
 4λ-500m. This is not a nomenclature presentation, and it is expected
  this will be changed in the final standard.





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  3

## Page 4

Overview

• Loss budget for 500m duplex

• Baseline proposal for 500m duplex

• Technical feasibility for 500m duplex





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  4

## Page 5

Loss Budget





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  5

## Page 6

Loss Budgets: Legacy

• Since their introduction, 500m and 2km SMF reaches have used a
  statistical loss budgeting approach (MMF had used this previously for
  shorter reaches).
    • Double-link cabling channel (see next side)

• Many contributions on this topic in 802.3bs, including from Jonathan
 King and Paul Kolesar
    • A good example is kolesar_3bs_01_0514.pdf





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  6

## Page 7

Fiber Plant Constructions





                                                                        From: kolesar_3bs_01_0514.pdf



                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  7

## Page 8

Fiber Plant: Loss Requirement





                                                                       •  2km duplex defined in the spec as 3 dB of
                                                         connector + splice loss and 1dB of fiber loss (at
                                                              0.5 dB/km) = 4dB total for 2km

                                                                       •  Reducing to 500m yields ~ 3.25 dB total loss

                                                                       •  Proposing to round up 3.5 dB loss budget in
                                                              baseline proposal, which aligns to prior MSA
                                             500m duplex spec (cwdm4-ocp-specification)




 Taken from 802.3-2022
                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  8

## Page 9

Baseline Proposal





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  9

## Page 10

Baseline Proposal – Key Details

• Proposal is based on FECo – RS(544,514,10) as the only FEC encoding

• Transmitter min power levels are the same as those adopted in
 800GBASE-FR4
    • Differences in data-rate and max TDECQ due to FECo

• Receiver min power levels have been increased by 0.5 dB (vs.
 800GBASE-FR4), due to the reduced loss budget.
    • Also changes in baud rate and max TECQ/SECQ due to FECo





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 10

## Page 11

TDECQ/TECQ/SECQ Reference Receiver – Tap
Restrictions


                                                                         Symbol                                Value                          Units

Feedforward equalizer (FFE) length                                                 Nb                                 15                             UI

Maximum FFE pre-cursors                                                                                           3                             UI

Maximum FFE post-cursors                                                                                         13                             UI

Normalized FFE coefficient maximum limit                                                 bbmax(n)
      n = -3                                                                                                     TBD†
      n = -2                                                                                            TBD
      n = -1                                                                                            TBD
      n = 0                                                                                            TBD                                          -
      n = 1                                                                                            TBD
      n = 2                                                                                            TBD
      n ≥ 3                                                                                                      TBD†

Normalized FFE coefficient minimum limit                                                   bbmin(n)
      n = -3                                                                                                     TBD†
      n = -2                                                                                            TBD
      n = -1                                                                                            TBD
      n = 0                                                                                            TBD                                          -
      n = 1                                                                                            TBD
      n = 2                                                                                            TBD
      n ≥ 3                                                                                                      TBD†

Sum of all tap weights                                                                   bbsum                                1

                                                                                            † Coefficients at +/- 3 and beyond expected to be small

                                          IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  11

## Page 12

Location in Ethernet Stack: FECo

                               Optional MII extender if
                                 additional AUI(s) are required

           MAC/RS         MAC/RS         MAC/RS

             MII               MII               MII
           MII Extender      MII Extender      MII Extender
             MII               MII               MII
                                                          PCS based on RS(544,514) FEC                                            PCS (FEC)
                                   PMA
                            PCS (FEC)           AUI
PHY                     PMA         PMA
            PCS (FEC)           AUI              AUI
          PMA         PMA         PMA
          PMD         PMD         PMD                                 200G/L Optical PMD
            MDI           MDI           MDI
          Medium        Medium        Medium

        PHY with no AUI    PHY with one     PHY with two
                               AUI              AUI


                                                IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 12

## Page 13

BER Requirements

• FECo : The BER of the PMD link shall be less than 2.4 x 10-4 provided that the error
  statistics are sufficiently random that this results in a frame loss ratio of less than 1.7
  x 10-12 for 64-octet frames with minimum interpacket gap when processed with an
 800GBASE-R PCS.





                                             IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 13

## Page 14

Proposed Transmitter Specifications


                                                                                                                      800G-4λ-500m
                                                          Description                                                                                                   Unit

 Signaling rate, each lane (range)                                                                                                    106.25 ± 50 ppm            GBd
 Modulation Format                                                                                   PAM4
                                                                                                                          1264.5 to 1277.5
                                                                                                                          1284.5 to 1297.5
 Lane wavelengths (range)                                                                                                nm
                                                                                                                          1304.5 to 1317.5
                                                                                                                          1324.5 to 1337.5
 Side-mode suppression ratio (SMSR), (min)                                                                                     30                   dB
 Average launch power, each lane (max)                                                                                                         4.9                dBm
 Average launch power, each lane (min)                                                                                                                 -1.8                dBm
 Outer Optical Modulation Amplitude (OMAouter), each lane(max)                                                                                  4.8                dBm
 Outer Optical Modulation Amplitude (OMAouter), each lane(min)
  for MAX(TECQ,TDECQ) < 0.9 dB                                                                                                               0.8                dBm
  for 0.9 dB ≤ MAX(TECQ,TDECQ) ≤ 3.4 dB                                                                               -0.1+MAX(TECQ,TDECQ)         dBm
 Transmitter and dispersion eye closure (TDECQ), each lane (max)                                                                                          3.4a                   dB
 TECQ (max)                                                                                                                                                3.4a                   dB
 |TDECQ - TECQ| (max)                                                                                                                             2.5                   dB
 Average launch power of OFF transmitter, each lane (max)                                                                                       -15                dBm
 Extinction ratio, each lane, (min)                                                                                                                    3.5                   dB
 Transmitter transition time (max)                                                                                                 8                       ps
 Transmitter over/under-shoot (max)                                                                                              22               %
 RINxOMA (max)                                                                                                                         -139                   dB/Hz
 Optical return loss tolerance (max)                                                                                                            17.1                   dB
 Transmitter reflectance (max)                                                                                                                  -26                   dB

   a Measured with FFE15 reference equalizer with SER = 4.8e-4


                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 14

## Page 15

Proposed Receiver Specifications



                                                                                                                  800G-4λ-500m
                                                    Description                                                                                               Unit


Signaling rate, each lane (range)                                                                                               106.25 ± 50 ppm              GBd
Modulation Format                                                                                PAM4
                                                                                                                      1264.5 to 1277.5
                                                                                                                      1284.5 to 1297.5
Lane wavelengths (range)                                                                                          nm
                                                                                                                      1304.5 to 1317.5
                                                                                                                      1324.5 to 1337.5
Damage threshold, each lane                                                                                                             5.9                 dBm
Average receive power, each lane (max)                                                                                                   4.9                 dBm
Average receive power, each lane (min)                                                                                                          -5.6                dBm
Receive power, each lane (OMAouter) (max)                                                                                                4.8                 dBm
Receiver reflectance (max)                                                                                                           -26                    dB
Receiver sensitivity (OMAouter), each lane (max)
  for TECQ < 0.9 dB                                                                                                                               -3.2                dBm
  for 0.9 dB ≤ TECQ ≤ SECQ                                                                                                                   -4.1 + TECQ              dBm

Stressed receiver sensitivity (OMAouter), each lane (max)                                                                                          -0.7                dBm
Conditions of stressed receiver sensitivity test:
 SECQ                                                                                                                                          3.4a                    dB

  OMAouter of each aggressor lane                                                                                                         1.9                 dBm

  a Measured with FFE15 reference equalizer with SER = 4.8e-4




                                           IEEEIEEE P802.3djP802.3dj 200200 Gb/s,Gb/s, 400400 Gb/s,Gb/s, 800800 Gb/s,Gb/s, andand 1.61.6 Tb/sTb/s EthernetEthernet TaskTask ForceForce                                 15

## Page 16

Proposed Link Budget




                                                                                                                   800G-4λ-500m
                                                    Description                                                                                                 Unit


Power budget (for max TDECQ)                                                                                                            7.6                     dB
Operating distance                                                                                                   500              m
Channel insertion loss                                                                                                                     3.5                     dB
Maximum discrete reflectance                                                                                                         -35                     dB
Allocation for penalties (for max TDECQ)                                                                                                    3.9                     dB
Additional insertion loss allowed                                                                                          0                      dB


                                                              Dispersion (ps/nm)                                          Insertion Loss         Optical Return Loss   Max mean
                                                                                                                  DGD
                                    Minimum                        Maximum


      800G-4λ-500m                   0.0115xλx[1-(1324/λ)4]                    0.0115xλx[1-(1300/λ)4]            Minimum               17.1 dB            0.8 ps



                                                              Dispersion (ps/nm)

                                    Minimum                        Maximum

      800G-4λ-500m                       ≥ -2.94                               ≤ 1.66





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 16

## Page 17

Technical Feasibility





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 17

## Page 18

Technical Feasibility - A





                                                                              800G-4λ-500m Sensitivity Spec for TECQ = 2.83 dB


                                                                                                  •  Demonstration from
                                                                               rodes_3dj_01a_2311.pdf,
                                                                                                        Margin ~ 4dB                         using an MZI type driver
                                                                                                                   Margin ~ 2 dec                  with TECQ = 2.83 dB
                                                                                                  •  Purple margin labels added

                                                                                                                                                            Error Floor
                                                                                                                                    Margin > 2 dec





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 18

## Page 19

Data contributed by Vasu Parthasarathy (Broadcom)

Technical Feasibility - B

                                                       800G-4λ-500m Sensitivity Spec for TECQ = 3.1 dB


                                                                                          •  Pre-production part/testing,

                       Demux Loss ~ 2dB                                                                                     results as of Dec 2023.
                                                         Margin ~ 3dB                                                •  Using an EML with integrated

                                                                        Margin > 2 dec                                                                                  driver and TECQ = 3.1 dB
                                                                                                                         Error Floor
                                                                                                       Margin > 4 dec                                                                                          •  Part is 800G-DR4 with an
                                                                                additional 2dB MUX loss
                                                                      annotated in the chart (red
                                                                          arrows)





                                        IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                   19

## Page 20

Data contributed by Frank Chang (Source Photonics)

                                                                                                     ATT

                                                         800G OSFP FR4Technical Feasibility - C                                     PRBS31Q
                                                                  (PRBS mode)


                                       800G-4λ-500m Sensitivity Spec for TECQ = 3.15 dB    •  800G FR4 OSFP with
                                            CWDM4 wavelengths:





                                                Margin ~ 4dB



                                                           Margin ~ 2 dec
                                                                                 •  Continuous work from
                                                                 liu_3dj_optx_01a_231019.pdf and
                                                                                                               Error Floor
                                                                                              Margin > 3 dec              chang_3dj_01b_2311.pdf, based on EML
                                                                 type transmitter with TECQ ≤3.15dB @
                                                                     2.4E-4

                                                                                 •  Good margin to execeed both Rx
                                                                                sensitivity and BER floor.




                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 20

## Page 21

Data contributed by Frank Chang (Source Photonics)
                                                                                                    ATT

                                                         800G OSFP FR4
                                                                                                                                        Traffic runTechnical Feasibility - C                   (Mission mode)
                                   @ ONT-804
                                    Max FEC BIN = 3





                                               IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 21

## Page 22

Summary

• A baseline proposal for an 800G duplex solution up to 500m has been
 proposed.

• Loss budgets have been derived from 2km duplex standards, and
 made consistent with non-IEEE precedents for 500m duplex.

• Technical feasibility has been demonstrated in different technologies
 (MZI and EML), and from multiple vendors.





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 22

## Page 23

Thank You





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 23
