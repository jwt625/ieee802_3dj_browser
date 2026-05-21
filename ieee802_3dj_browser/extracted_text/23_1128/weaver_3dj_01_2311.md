# 212Gb/s Per Lane PAM4 CR Channels with Flexible Host Architectures and Longer Reach Cables - Switch Perspective

## Page 1

212Gb/s Per Lane PAM4 CR Channels with Flexible Host
   Architectures and Longer Reach Cables - Switch Perspective





     James Weaver - Arista Networks
      Jason Chan - Arista Networks





1

## Page 2

Overview


§  This is a preliminary investigation into a typical CR implementation

§ The intent is to facilitate early discussion among participants using realizable channels

     • PCB trace s-parameter data measurement procedure similar to Delta-L but using AFR
     •  All PCB footprints designed using HFSS and conform to the DFM rules of major fabricators

§  These models are ball-to-ball to allow use with different package models

     •  Bump-to-bump channel specification is still critical, owing to large package losses

§  Development is continuing, so all models are subject to continuous refinement.

     • New channels will be contributed as refinements are made





2

## Page 3

Description


  §  Simulation of a typical host-to-host CR architecture over various trace lengths where one
     of the hosts is representative of a large switch
         •  For NIC perspective, please reference akinwale_3dj_01_2311
  §  Composition:
         • BGA / PCB trace / OSFP via escapes simulated with HFSS
         •  OSFP DAC cable assembly models with mated connectors provided by 3 vendors
  §  Ball-to-Ball topology: does not include package effects
  §  This presentation does NOT propose the following:
         •  Specific aggregate losses
         •  Specific host architecture implementations
                          TP0                                                                   TP5

                Host ASIC Package                        DAC Cable                                  Host ASIC Package
                   Not Included                    OSFP                                   OSFP                    Not Included
                                                  Conn                                   Conn

                          Host PCB Etch                                          Host PCB Etch
                                                                                                          Host 2       Host 1
3                 BGA         OSFP                            OSFP         BGA
                          Vias              Vias                                         Vias              Vias

## Page 4

Host-to-Module Composition


§  PCB Composition                                         §  DAC cable Composition
        •  BGA & OSFP Breakout Footprints                            •  OSFP 1x1 SMT Connector with DAC 26AWG cable
       —  ~ 3mm worst-case PTH breakout depth             —  Vendors “X”, “Y”, “Z”
       —  8 mil vias with 5 mil stubs                    —  Room Temperature only models
       —  Conforms to current PCB fab design rules           —  Cable Lengths: 0.5m, 1.0m, 1.5m @ 26AWG
       —   Nothing exotic: no skip layers, no microvias          —   Integrated DAC cable assembly models includes
                                                    Ø  OSFP 1x1 connectors with mated module PCB’s
        •   Host Breakout Trace                                                    Ø   Cable attachment assemblies
       —  Fanout lengths to OSFP vias: 2, 3, 5 inches                                                    Ø  26AWG twinax cables
       —  Losses @Hi Temp: ~ 1.40 dB/in @ 53.125 GHz
                                                                           o   Vendor ‘X’:   100 ohms
       —  90 ohm @ 6 mil line width
                                                                           o   Vendor ‘Y’:    95 ohms
                                                                           o   Vendor ‘Z’:    92 ohms




                          TP0                                                                   TP5

                Host ASIC Package                        DAC Cable                                  Host ASIC Package
                   Not Included                    OSFP                                   OSFP                    Not Included
                                                  Conn                                   Conn

                          Host PCB Etch                                          Host PCB Etch
                                                                                                          Host 2       Host 1
4                 BGA         OSFP                            OSFP         BGA
                          Vias              Vias                                         Vias              Vias

## Page 5

Asymmetric Host / Cable Combos




                           Host #1 PCB Trace      Cable       Host #2 PCB Trace
                       HH (5 inch)         0.5m       HN (3 inch)
                       HH (5 inch)         1.0m         HL (2 inch)
                      HN (3 inch)         1.0m       HN (3 inch)
                      HN (3 inch)         1.5m         HL (2 inch)


                          TP0                                                                   TP5

                Host ASIC Package                        DAC Cable                                  Host ASIC Package
                   Not Included                    OSFP                                   OSFP                    Not Included
                                                  Conn                                   Conn

                          Host PCB Etch                                          Host PCB Etch
                                                                                                          Host 2       Host 1
                  BGA         OSFP                            OSFP         BGA
                          Vias              Vias                                         Vias              Vias

5

## Page 6

Signaling Topology




                                                            Host 1                Host 2
                                                          Channels             Channels
                                                            Tx5                 Rx5
                                                            Tx6                 Rx6
                                                            Tx7                 Rx7        Victim                 Host 2 BGA GridHost 1 BGA Grid                                                            Tx8                 Rx8
                                                         Rx7                  Tx7
                                                         Rx8                  Tx8                                                                                   TP5
   Rx8              Tx8          TP0                                                                                                                             Rx8              Tx8                                                                                                  Ingress      Rx6                             Tx6     Egress
   Rx7              Tx7                                                                                      Victim                         Victim                                                                                                                           Rx7              Tx7
                             Tx5                                                                                                                                    Rx5



GND Pad
Rx Signal Pad
Tx Signal Pad
                          TP0                                                                   TP5

                Host ASIC Package                               TP0                                     Host ASIC Package
                   Not Included                    OSFP                                   OSFP                    Not Included
                                                   Conn                                   Conn

                           Host PCB Etch                                          Host PCB Etch

 6                 BGA         OSFP                            OSFP         BGA
                           Vias              Vias                                         Vias              Vias

## Page 7

Signaling Topology




                                                           Host 1                Host 2
                                                         Channels             Channels
                                                           Tx5                 Rx5
                                                           Tx6                 Rx6                                  FEXT
                                                           Tx7                 Rx7        Victim                                    Aggressors
                                                           Tx8                 Rx8
                                                        Rx7                  Tx7          NEXT
                                                        Rx8                  Tx8          Aggressors
                                                         Vendor-provided DAC cable assembly
                                                   models limited to the above available ports



   Host 1 BGA Grid                                                             Host 2 BGA Grid                                          To include the “virtual” FEXT/NEXT from
                                   BGA signal balls Tx8a and Tx7a               TP5                                                                                                                           Tx7a
                                                           instantiate two copies of the following:            Ingress
         Rx8              Tx8          TP0                                                             Victim                Rx8              Tx8
                                   Tx6     Egress              Tx8a: “…FEXT_TP0_Tx8_to_TP5_Rx7.s4p”                                Rx6
         Rx7              Tx7           Victim               Tx7a: “…NEXT_TP0_Tx7_to_TP5_Rx7.s4p”                                        Rx7              Tx7
                                    Tx5                                                                                                                        Rx5
                Tx8a
                                          See slides 17-19 for full file names
             GND Pad
7             Rx Signal Pad
                Tx Signal Pad

## Page 8

CR Channel Model with Vendor “X” OSFP DAC Cable
 Insertion/Return Loss vs. Host PCB Lengths





8

## Page 9

CR Channel Model with Vendor “Y” OSFP DAC Cable
 Insertion/Return Loss vs. Host PCB Lengths





9

## Page 10

CR Channel Model with Vendor “Z” OSFP DAC Cable
 Insertion/Return Loss vs. Host PCB Lengths





10

## Page 11

CR Channel Model with Vendor “X” OSFP DAC Cable
 Power Sum XTLK vs. Host PCB Lengths





11

## Page 12

CR Channel Model with Vendor “Y” OSFP DAC Cable
 Insertion/Return Loss vs. Host PCB Lengths





12

## Page 13

CR Channel Model with Vendor “Z” OSFP DAC Cable
 Insertion/Return Loss vs. Host PCB Lengths





13

## Page 14

Summary


  §  Contributed CR channel models with OSFP DAC Cables

                                                                TP0-TP5 Insertion Loss (dB) @53GHz
           Host #1              Cable              Host #2       DAC 'X'     DAC 'Y'     DAC 'Z'
      HH (5" trace)        CA-A (0.5m)      HN (3" trace)        -25.35       -23.36       -25.45
      HH (5" trace)         CA-B (1.0m)        HL (2" trace)        -27.73       -26.58       -28.33
      HN (3" trace)         CA-B (1.0m)      HN (3" trace)        -29.54       -25.14       -29.23
      HN (3" trace)         CA-C (1.5m)        HL (2" trace)        -31.66       -28.49       -32.16

 §  Each victim channel contains 6 signal lanes: 1 victim and 5 aggressors
 §  Return losses less than –10dB to ~60GHz
 §  Power summed XTLK is generally less than –40dB to ~60GHz





14

## Page 15

CR Channels


   File Naming Convention: TP0àTP5 Thru Channels


                  OSFP DAC Cable Vendor Model       OSFP DAC Cable Length
                                         -----------------------------------                  -----------------------------------
                            # = [“X”, “Y”, ”Z”]                # = [0.5m, 1.0m, 1.5m]



                      H[#]_ [#]in_DAC_[#]_[#]m_H[#]_[#]in_thru_TP0_Tx7_to_TP5_Rx7.s4p




        Host 1 Class             Host 1 PCB Length                 Host 2 Class                 Host 2 PCB Length
     ------------------------------            ------------------------------                 ------------------------------                 ------------------------------
      “N” (Host Nominal)        3 inches (Host Nominal)              “N” (Host Nominal)             2 inches (Host Low)
       “H” (Host High)           5 inches (Host High)                    “L” (Host Low)             3 inches (Host Nominal)



                                                                Port 1                               Port 2

                                          TP0                 Thru Channel             TP5
                                                                Port 3                               Port 4

15

## Page 16

CR Channels


 Thru Channel Files:  OSFP DAC Cable Vendor: ### = [X, Y, Z]


                      HH_5in_DAC_###_0p5m_HN_3in_thru_TP0_Tx7_to_TP5_Rx7.s4p
                      HH_5in_DAC_###_1p0m_HL_2in_thru_TP0_Tx7_to_TP5_Rx7.s4p
                      HN_3in_DAC_###_1p0m_HN_3in_thru_TP0_Tx7_to_TP5_Rx7.s4p
                      HN_3in_DAC_###_1p5m_HL_2in_thru_TP0_Tx7_to_TP5_Rx7.s4p





16

## Page 17

CR Channels


   File Naming Convention: TP0àTP5 FEXT Channels


                  OSFP DAC Cable Vendor Model       OSFP DAC Cable Length       Far-End Aggressor Source on Host 1
                                         -----------------------------------                  -----------------------------------          -------------------------------------------------
                            # = [“X”, “Y”, ”Z”]                # = [0.5m, 1.0m, 1.5m]                 # = [5, 6, 8]



                      H[#]_ [#]in_DAC_[#]_[#]m_H[#]_[#]in_FEXT_TP0_Tx[#]_to_TP5_Rx7.s4p




        Host 1 Class             Host 1 PCB Length                 Host 2 Class                 Host 2 PCB Length
     ------------------------------            ------------------------------                 ------------------------------                 ------------------------------
      “N” (Host Nominal)        3 inches (Host Nominal)              “N” (Host Nominal)             2 inches (Host Low)
       “H” (Host High)           5 inches (Host High)                    “L” (Host Low)             3 inches (Host Nominal)



                                                        Port 1                               Port 2

                                    TP0             FEXT Channel             TP5
                                                        Port 3                               Port 4

17

## Page 18

CR Channels


   File Naming Convention: TP0àTP5 NEXT Channels


                  OSFP DAC Cable Vendor Model       OSFP DAC Cable Length       Near-End Aggressor Source on Host 2
                                         -----------------------------------                  -----------------------------------            -------------------------------------------------
                            # = [“X”, “Y”, ”Z”]                # = [0.5m, 1.0m, 1.5m]                   # = [7, 8]



                      H[#]_ [#]in_DAC_[#]_[#]m_H[#]_[#]in_NEXT_TP0_Tx[#]_to_TP5_Rx7.s4p




        Host 1 Class             Host 1 PCB Length                 Host 2 Class                 Host 2 PCB Length
     ------------------------------            ------------------------------                 ------------------------------                 ------------------------------
      “N” (Host Nominal)        3 inches (Host Nominal)              “N” (Host Nominal)             2 inches (Host Low)
       “H” (Host High)           5 inches (Host High)                    “L” (Host Low)             3 inches (Host Nominal)



                                                        Port 1                               Port 2

                                    TP0            NEXT Channel             TP5
                                                        Port 3                               Port 4

18

## Page 19

CR Channels



  XTLK Channel Files:   OSFP DAC Cable Vendor: ### = [X, Y, Z]


HH - 0.5m DAC - HN                                     HN - 1.0m DAC - HN
HH_5in_DAC_###_0p5m_HN_3in_FEXT_TP0_Tx5_to_TP5_Rx7.s4p        HN_3in_DAC_###_1p0m_HN_3in_FEXT_TP0_Tx5_to_TP5_Rx7.s4p
HH_5in_DAC_###_0p5m_HN_3in_FEXT_TP0_Tx6_to_TP5_Rx7.s4p        HN_3in_DAC_###_1p0m_HN_3in_FEXT_TP0_Tx6_to_TP5_Rx7.s4p
HH_5in_DAC_###_0p5m_HN_3in_FEXT_TP0_Tx8_to_TP5_Rx7.s4p        HN_3in_DAC_###_1p0m_HN_3in_FEXT_TP0_Tx8_to_TP5_Rx7.s4p
HH_5in_DAC_###_0p5m_HN_3in_NEXT_TP0_Tx7_to_TP5_Rx7.s4p        HN_3in_DAC_###_1p0m_HN_3in_NEXT_TP0_Tx7_to_TP5_Rx7.s4p
HH_5in_DAC_###_0p5m_HN_3in_NEXT_TP0_Tx8_to_TP5_Tx7.s4p        HN_3in_DAC_###_1p0m_HN_3in_NEXT_TP0_Tx8_to_TP5_Rx7.s4p


HH - 1.0m DAC - HL                                     HN - 1.5m DAC - HL
HH_5in_DAC_###_1p0m_HL_2in_FEXT_TP0_Tx5_to_TP5_Rx7.s4p        HN_3in_DAC_###_1p5m_HL_2in_FEXT_TP0_Tx5_to_TP5_Rx7.s4p
HH_5in_DAC_###_1p0m_HL_2in_FEXT_TP0_Tx6_to_TP5_Rx7.s4p        HN_3in_DAC_###_1p5m_HL_2in_FEXT_TP0_Tx6_to_TP5_Rx7.s4p
HH_5in_DAC_###_1p0m_HL_2in_FEXT_TP0_Tx8_to_TP5_Rx7.s4p        HN_3in_DAC_###_1p5m_HL_2in_FEXT_TP0_Tx8_to_TP5_Rx7.s4p
HH_5in_DAC_###_1p0m_HL_2in_NEXT_TP0_Tx7_to_TP5_Rx7.s4p        HN_3in_DAC_###_1p5m_HL_2in_NEXT_TP0_Tx7_to_TP5_Rx7.s4p
HH_5in_DAC_###_1p0m_HL_2in_NEXT_TP0_Tx8_to_TP5_Tx7.s4p        HN_3in_DAC_###_1p5m_HL_2in_NEXT_TP0_Tx8_to_TP5_Tx7.s4p




19
