# 200G AUI C2M System Application and Chanel Model Update

## Page 1

200G AUI C2M System
Application and Channel Model
         Contribution

                       Upen Reddy Kareti, Cisco
                                           Yi Tang, Cisco
                                 Darja Padilla, Cisco

                           IEEE P802.3dj Electrical Ad Hoc

## Page 2

Contributor

• David Nozadze, Cisco
• Mike Sapozhnikov, Cisco

## Page 3

Background and Introduction:


• Presented in kareti_3df_01a_2207.pdf: Large Scale Switch - high bandwidth (102.4T), high radix (e.g.
  512x200G)
      • SERDES on all sides of pkg
      •  Large Package (>16x the area)                                                 200G PAM4 w RS544 FEC
                                                                                                   Highest Bump-to-bump Loss      • Wider ball size & pitch (solderability reasons)
                                                                              Cabled host             36.26dB       •  64 optics on one side (“pizza box” font panel)                                                                     PCB host               43.51dB

## Page 4

Updated Channel Loss Estimate

• Channel optimization was conducted on a fully routed 512-radix
 system with both PCB host and cabled host implementations
    • Co-optimization of host package routing and PCB routing.
    • New loss target provided by PCB material suppliers – performance across
     temperatures needs to be investigated further.
    • New loss target provided by connector vendors.
• PCB host: worst-case bump-to-bump channel loss improved from
 43dB (kareti_3df_01a_2207) to a little over 36dB, and about 2/3 of
 channels have an insertion loss of less than 32dB.
• Cabled host: worst-case bump-to-bump channel loss improved from
 36dB (kareti_3df_01a_2207) to a little over 34dB.

## Page 5

PCB Host AUI C2M Channel Model Overview

                                                                                                               Not included in the
                                                                                                                          channel   Not included in the                                                                                         Module DSP
   channel                                                   Module Connector

                                      ASIC

                                                                           Module PCB
                                                                            Conn. footprint
           BGA footprint                              Host PCB


• 6 PCB host channels were built and uploaded: 12dB, 15dB, 20dB, 22dB, 24dB,
  26dB
• The C2M channels include host PCB via, host PCB, connector, module PCB,
  module PCB via.

## Page 6

Differential Insertion Loss – PCB Host

## Page 7

Differential Return Loss – PCB Host

## Page 8

Far-end & Near-end Crosstalk – PCB Host





           PowerSUM NEXT is based on the case when IO connector is closest to the RX – i.e., at Module RX

## Page 9

Cabled Host AUI C2M Channel Model
Overview

                                                                                                               Not included in the
   Not included in the                          Near Host                                                           channel                                                                                         Module DSP
   channel                                    Connector           Module Connector

                                      ASIC
                                                          Cable
                                                                           Module PCB

           BGA footprint
                                                             Host PCB

• 6 cabled host channels were built and uploaded: 11dB, 15dB, 20dB, 22dB, 24dB,
 26dB
• The C2M channels include host PCB via, host PCB to near host connector, near
  host connector, cable, module connector, module PCB via.

## Page 10

Differential Insertion Loss – Cabled Host

## Page 11

Differential Return Loss – Cabled Host

## Page 12

Far-end & Near-end Crosstalk – Cabled Host





           PowerSUM NEXT is based on the case when IO connector is closest to the RX – i.e., at Module RX                                                                                                       12
