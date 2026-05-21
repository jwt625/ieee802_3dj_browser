# 212Gb/s Per Lane PAM4 CR Channels with Flexible Host Architectures and Longer Reach Cables - NIC Perspective

## Page 1

212Gb/s Per Lane PAM4 CR Channels with
Flexible Host Architectures and Longer
Reach Cables - NIC Perspective

Femi Akinwale, Howard Heck, and Kent Lusted
Intel
IEEE P802.3dj
November 2023 - Hawaii





                                                             IEEE P802.3dj                                                            1

## Page 2

Contributors

• Sam Kocsis, Amphenol
• Michael Rowlands, Amphenol
• Megha Shanbhag, TE Connectivity
• Nathan Tracy, TE Connectivity





                                                                       IEEE P802.3dj                                                            2

## Page 3

Objective
• To provide a set of simulated CR channels with a focus on NIC perspective
 (Host-Low)
    • TP0 – TP5: Ball-to-Ball
                         Host Loss     Cable Assembly     Host Loss       Vendor
          Channel 1        4dB        22dB (CA-C)        4dB            “X”
          Channel 2        4dB        27dB (CA-D)        4dB            “X”
          Channel 3        4dB        22dB (CA-C)        4dB            “Y”
          Channel 4        4dB        27dB (CA-D)        4dB            “Y”
• This presentation intends to provide a set of channels to support a
  flexible host and longer cable approach. Refer to tracy_3dj_01_2311
• This is a companion contribution to weaver_3dj_01_2311 which
 represents the switch perspective
                                                                       IEEE P802.3dj                                                            3

## Page 4

Channel Description

• Simulation of 200Gbps/Lane CR channels
• Number of aggressors
     • FEXT: 3 aggressors
     • NEXT: 2 aggressors
• BGA escape model.
     • BGA ball not included, 5 mil stub, 0.8mm pitch
     • Via Drill Depth: Tx: 10 mils and Rx: 20 mils
• Host PCB
     • 93 ohms
     • 1.5dB/in @ 53.125 GHz
• Does NOT include Package or Silicon structures


                                                                       IEEE P802.3dj                                                            4

## Page 5

Copper Cable Assembly + Conventional Host


ASIC Tx                                                                                                  ASIC Rx
Does NOT                                                                                        Does NOT
Include package                                                                                                         Include package

                                    OSFP               OSFP

                                                  Twinax




                                                     All components are at room temperatureOSFP SMT 200G Connector
                                             Skew is not artificially includedHost Loss: 4dB @ 53.125GHz
Cable Loss: 22dB and 27dB @ 53.125GHz


                                                                                IEEE P802.3dj                                                            5

## Page 6

OSFP Pin out





 4 Tx and 2 Rx differential pairs selected
  Tx7 -> Rx 7 is the victim path





                                                                       IEEE P802.3dj                                                            6

## Page 7

CR Channel Characteristics

                   Insertion Loss, Differential, Zref = 100 ohms                                   Return Loss, Differential, Zref = 100 ohms





Channel 1
Channel 2

Channel 3
Channel 4                        Power Sum FEXT, Differential, Zref = 100 ohms                   Power Sum NEXT, Differential, Zref = 100 ohms





                                                                        IEEE P802.3dj                                                            7

## Page 8

Channel Naming Convention
                         CHANNEL 1                                                     CHANNEL 2

Tx_PCB_4dB_OSFP_22dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorX_thru1.s4p        Tx_PCB_4dB_OSFP_27dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorX_thru1.s4p

Tx_PCB_4dB_OSFP_22dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorX_xtalk1_Fext.s4p   Tx_PCB_4dB_OSFP_27dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorX_xtalk1_Fext.s4p

Tx_PCB_4dB_OSFP_22dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorX_xtalk2_Fext.s4p   Tx_PCB_4dB_OSFP_27dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorX_xtalk2_Fext.s4p

Tx_PCB_4dB_OSFP_22dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorX_xtalk3_Fext.s4p   Tx_PCB_4dB_OSFP_27dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorX_xtalk3_Fext.s4p

Tx_PCB_4dB_OSFP_22dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorX_xtalk4_Next.s4p   Tx_PCB_4dB_OSFP_27dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorX_xtalk4_Next.s4p

Tx_PCB_4dB_OSFP_22dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorX_xtalk5_Next.s4p   Tx_PCB_4dB_OSFP_27dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorX_xtalk5_Next.s4p
                         CHANNEL 3                                                     CHANNEL 4

Tx_PCB_4dB_OSFP_22dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorY_thru1.s4p        Tx_PCB_4dB_OSFP_27dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorY_thru1.s4p

Tx_PCB_4dB_OSFP_22dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorY_xtalk1_Fext.s4p   Tx_PCB_4dB_OSFP_27dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorY_xtalk1_Fext.s4p

Tx_PCB_4dB_OSFP_22dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorY_xtalk2_Fext.s4p   Tx_PCB_4dB_OSFP_27dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorY_xtalk2_Fext.s4p

Tx_PCB_4dB_OSFP_22dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorY_xtalk3_Fext.s4p   Tx_PCB_4dB_OSFP_27dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorY_xtalk3_Fext.s4p

Tx_PCB_4dB_OSFP_22dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorY_xtalk4_Next.s4p   Tx_PCB_4dB_OSFP_27dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorY_xtalk4_Next.s4p

Tx_PCB_4dB_OSFP_22dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorY_xtalk5_Next.s4p   Tx_PCB_4dB_OSFP_27dB_OSFP_4dB_PCB_Rx_TP0_TP5_VendorY_xtalk5_Next.s4p

                                                                          IEEE P802.3dj                                                            8

## Page 9

Summary

• We have created a set of CR channels supporting the flexible host
  architecture and cable reach.
    • Nominal Conditions: Temperature and Impedance
    • No skew is added intentionally
• These CR channels include PCB Vias, PCB Traces, OSFP Connectors,
 and External Cables.





                                                                       IEEE P802.3dj                                                            9
