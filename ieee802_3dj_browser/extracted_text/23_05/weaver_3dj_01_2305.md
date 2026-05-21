# 212Gb/s Per Lane PAM4 KR Cabled Backplane Channels with Asymmetric NPC Cable Lengths

## Page 1

212Gb/s Per Lane PAM4 KR Cabled Backplane Channels
    with Asymmetric NPC Cable Lengths




     James Weaver - Arista Networks
      Jason Chan - Arista Networks




1

## Page 2

Contributors


 Sam Kocsis - Amphenol
  Merrick Moeller - Amphenol
  Michael Rowlands - Amphenol
  Marc Charbonneau - Amphenol
  Vysakh Sivarajan - Amphenol





2

## Page 3

Overview


   This is a preliminary investigation into a typical host-to-host cabled backplane architecture

   These are high-loss KR channels, as are found in large switches and routers.

   The intent is to facilitate early discussion among participants using realizable channels
     • PCB trace s-parameter data measurement procedure similar to Delta-L but using AFR
     •  Cable models vetted with measured data by Merrick Moeller, affiliated with Amphenol
            •   Update to weaver 3dj_01_2303: updated twinax cable models
     •  Connector simulation models provided by Vysakh Sivarajan, affiliated with Amphenol
            •   Update to weaver 3dj_01_2303: updated connector models
     •  All PCB footprints designed using HFSS and conform to the DFM rules of major fabricators

  These models are ball-to-ball to allow use with different package models
     •  Bump-to-bump channel specification is still critical, owing to large package losses
  Development is continuing, so all models are subject to continuous refinement.
3    • New channels will be contributed as refinements are made

## Page 4

Description


       Simulation of a typical KR cabled backplane architecture over various cable lengths
       Contributions:
        • BGA / PCB trace / NPC via escapes simulated with HFSS
        • NPC + BP cable assemblies: provided by Michael Rowlands, affiliated with Amphenol
              •  Update to weaver 3dj_01_2303: includes updated NPC and BP cable assembly models
       Ball-to-Ball topology: does not include package effects
       This presentation does NOT propose the following:
        •  Specific aggregate or cable losses
        •  Specific host architecture implementations
                      TP0                                                                          TP5
                                                           Backplane Channel

          Host ASIC Package                                                                                  Host ASIC Package
                                   29AWG                                                                   29AWG             Not Included                                                                                                                Not Included                                                         BP                     BP                                                                          NPC                               NPC                                               Cable                                    Cable                                                                  Cable                      Cable
                                                         Conn     27AWG      Conn
                   PCB Etch                      BP Cable                  PCB Etch

4              BGA         NPC                                NPC          BGA
                     Vias              Vias                                               Vias              Vias

## Page 5

KR Backplane Cable Assembly + Host


                                                                                Cable Assembly Composition     PCB Composition
            •  BGA & NPC Breakout Footprints                                      •   Near Packaged Copper (NPC)
         —  ~ 3mm PTH breakout depth                      —  95 ohm 29 AWG Twinax lengths
         —  8 mil vias with 5 mil stubs                          —  200mm, 250mm, 300mm, 350mm, 400mm
         —  Conforms to current PCB fab design rules                  —  Update to weaver 3dj_01_2303: 150mm
         —   Nothing exotic: no skip layers, no microvias                                   length now included
                                              —  Room Temperature            •   Host Breakout Trace                                              —  Assumes symmetric lengths on both sides of         —  Fanout length to NPC’s: ~ 3 inches                                                                                       channel         —   Loss: ~ 1.25 dB/in @ 53.125 GHz                                                 —  Update to weaver 3dj_01_2303:         —  90 ohm @ 6 mil line width                                                                                     asymmetric lengths now included         —  Room Temperature
                                                                                                 •  BP Cable Connector + Twinax
                                              —  95 ohm 27 AWG
                                              —  Twinax length: 800mm
           TP0                                                          TP5                                              —  Room Temperature                                       Backplane Channel

Host ASIC Package                                                              Host ASIC Package                       29AWG                    29AWG                                       BP                BP        NPC           Not Included   Not Included        NPC                              Cable                            Cable                                            Cable                Cable
                                      Conn   27AWG    Conn
          PCB Etch                BP Cable             PCB Etch
       BGA         5 NPC                         NPC       BGA
          Vias           Vias                                    Vias          Vias

## Page 6

Signaling Topology





                                                                    Host 1 Signal           Host 2 Signal

                                                                     XTLK1                XTLK1


                                                                     XTLK2                XTLK2
     Host 1 BGA Grid                                    XTLK3                XTLK3                      Host 2 BGA Grid

                                                                    TP0                 TP5
                                                                       Tx Victim             Rx Victim
            XTLK4                                             XTLK4                XTLK4                                 XTLK4
  XTLK2               XTLK6                                                                XTLK2               XTLK6                                                                     XTLK5                XTLK5
           TP0 Victim                                                                                    TP5 Victim
                                                                     XTLK6                XTLK6
  XTLK1               XTLK5                                                                XTLK1               XTLK5
            XTLK3               XTLK [1:6] on Host 1 / Host 2 are                        XTLK3
                                     configurable as Tx or Rx
                                                         TP0                                                                                     TP5
                                                                                                        Backplane Channel
 GND Pad                          Host ASIC Package                                                                                                 Host ASIC Package
                                                   Not Included                    29AWG                               29AWG                         Not Included                                                               NPC                                                                                          Cable     BP                   BP       Cable   NPC Signal Pad
                                                                                                    Cable                     Cable
                                                                                      Conn      27AWG      Conn
                                              PCB Etch                          BP Cable                      PCB Etch
6                                       BGA           NPC                                      NPC            BGA
                                                           Vias                Vias                                                       Vias                 Vias

## Page 7

KR BP Cable Channel Model (Symmetric)
     Sdd21 / Sdd11





       Host 1 NPC Cable (mm)   BP Cable (mm)     Host 2 NPC Cable (mm)   IL @ 53.125 GHz (dB)
           150mm           800mm            150mm                 21.69
           200mm           800mm            200mm                 22.74
           300mm           800mm            300mm                 24.68
7          400mm           800mm            400mm                 26.94

## Page 8

KR BP Cable Channel Model (Symmetric)
     Power Sum FEXT





                                                                                                             Host 1 Signal           Host 2 Signal

                                                                                                                   Tx XTLK1              Rx XTLK1                                                                         FEXT1

                                                                                                                   Tx XTLK2              Rx XTLK2                                                                         FEXT2
                                                                                                                   Tx XTLK3              Rx XTLK3   FEXT3

                                                                                                         TP0                 TP5
                                                                                                                Tx Victim             Rx Victim

                                                                                                                   Tx XTLK4              Rx XTLK4                                                                         FEXT4

                                                                                                                   Tx XTLK5              Rx XTLK5                                                                         FEXT5
                                                                                                                   Tx XTLK6              Rx XTLK6  FEXT6





8

## Page 9

KR BP Cable Channel Model (Symmetric)
     Power Sum NEXT





                                                                                                             Host 1 Signal           Host 2 Signal

                                                                                                           Rx XTLK1              Rx XTLK1                                                                       NEXT1

                                                                                                           Rx XTLK2               Tx XTLK2                                                                       NEXT2
                                                                                                           Rx XTLK3               Tx XTLK3  NEXT3

                                                                                                         TP0                 TP5
                                                                                                                Tx Victim             Rx Victim

                                                                                                           Rx XTLK4               Tx XTLK4                                                                       NEXT4

                                                                                                           Rx XTLK5               Tx XTLK5                                                                       NEXT5
                                                                                                           Rx XTLK6               Tx XTLK6  NEXT6





9

## Page 10

KR BP Cable Channel Model (Symmetric)
     Power Sum XTLK (Mixed Tx/Rx Example)





                                                                                                              Host 1 Signal           Host 2 Signal

                                                                                                            Rx XTLK1               Tx XTLK1                                                                       NEXT1

                                                                                                                     Tx XTLK2              Rx XTLK2                                                                       NEXT2
                                                                                                            Rx XTLK3               Tx XTLK3   FEXT3

                                                                                                           TP0                 TP5
                                                                                                                 Tx Victim             Rx Victim

                                                                                                                     Tx XTLK4              Rx XTLK4                                                                          FEXT4

                                                                                                                     Tx XTLK5              Rx XTLK5                                                                          FEXT5
                                                                                                            Rx XTLK6               Tx XTLK6  NEXT6





10

## Page 11

KR BP Cable Channel Model (Asymmetric)
     Sdd21 / Sdd11





     Host 1 NPC Cable (mm)   BP Cable (mm)     Host 2 NPC Cable (mm)   IL @ 53.125 GHz (dB)        Shorter Host2 cable length (blue) shows
         150mm           800mm            400mm                 24.36                                                           higher return loss peaks at TP5 due to closer
         400mm           800mm            150mm                 24.36           spacing between BGA and NPC vias
11

## Page 12

KR BP Cable Channel Model (Asymmetric)
     Power Sum FEXT





                                                                                                              Host 1 Signal           Host 2 Signal

                                                                                                                     Tx XTLK1              Rx XTLK1                                                                          FEXT1

                                                                                                                     Tx XTLK2              Rx XTLK2                                                                          FEXT2
                                                                                                                     Tx XTLK3              Rx XTLK3   FEXT3

                                                                                                           TP0                 TP5
                                                                                                                 Tx Victim             Rx Victim

                                                                                                                     Tx XTLK4              Rx XTLK4                                                                          FEXT4

                                                                                                                     Tx XTLK5              Rx XTLK5                                                                          FEXT5
                                                                                                                     Tx XTLK6              Rx XTLK6  FEXT6





12

## Page 13

KR BP Cable Channel Model (Asymmetric)
     Power Sum NEXT





                                                                                                              Host 1 Signal           Host 2 Signal

                                                                                                             Rx XTLK1              Rx XTLK1                                                                       NEXT1

                                                                                                             Rx XTLK2               Tx XTLK2                                                                       NEXT2
                                                                                                             Rx XTLK3               Tx XTLK3  NEXT3

                                                                                                           TP0                 TP5
                                                                                                                 Tx Victim             Rx Victim

                                                                                                             Rx XTLK4               Tx XTLK4                                                                       NEXT4

                                                                                                             Rx XTLK5               Tx XTLK5                                                                       NEXT5
                                                                                                             Rx XTLK6               Tx XTLK6  NEXT6



             Despite shorter Host 2 cable length (red), NEXT spectra are virtually the same. This implies
13             that most of the NEXT coupling is happening at the BGA via field.

## Page 14

KR BP Cable Channel Model (Asymmetric)
     Power Sum XTLK (Mixed Tx/Rx Example)





                                                                                                              Host 1 Signal           Host 2 Signal

                                                                                                            Rx XTLK1               Tx XTLK1                                                                       NEXT1

                                                                                                                     Tx XTLK2              Rx XTLK2                                                                       NEXT2
                                                                                                            Rx XTLK3               Tx XTLK3   FEXT3

                                                                                                           TP0                 TP5
                                                                                                                 Tx Victim             Rx Victim

                                                                                                                     Tx XTLK4              Rx XTLK4                                                                          FEXT4

                                                                                                                     Tx XTLK5              Rx XTLK5                                                                          FEXT5
                                                                                                            Rx XTLK6               Tx XTLK6  NEXT6





14

## Page 15

Summary


    •  Contributed channels model a KR link with a cable backplane – daughter cards use near package cabling





              •   Updates to weaver 3dj_01_2303
            Added 150mm NPC cable to extend range of losses
            Added asymmetric NPC cable length combinations to extend # of variants from 5 to 36
            Refreshed all channel models with updated cable, NPC, and BP Cable connector models
              •   TP0 to TP5 insertion losses range from 21.69dB to 26.94dB in 36 different model variants
              •   Each variant contains 7 signal lanes: 1 victim and 6 aggressors
              •   Return losses less than –10dB to 70GHz
              •   Power summed FEXT less than –50dB to ~80GHz
              •   Power summed NEXT less than –40dB to ~65GHz

15

## Page 16

KR Backplane Cable Channels


   File Naming Convention: TP0TP5 Thru Channels

                                         NPC Cable       Backplane           Backplane                NPC Cable
       PCB Length                             Gauge (Host 1)    Cable Length        Cable Gauge                Gauge (Host 1)

   KR_ch_3in_PCB_NPC_[length]mm_29AWG_BP_800mm_27AWG_NPC_[length]mm_29AWG.s4p


                        NPC Cable Length (Host 1)                                NPC Cable Length (Host 2)
                                250mm                                              250mm
                                300mm                                              300mm
                                350mm                                              350mm
                                400mm                                              400mm


                                                                Port 1                               Port 2
                                          TP0                 Thru Channel             TP5
                                                               Port 3                               Port 4




16

## Page 17

KR Backplane Cable Channels

 Thru Channel Files:

 KR_ch_3in_PCB_NPC_150mm_29AWG_BP_800mm_27AWG_NPC_150mm_29AWG.s4p   KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_150mm_29AWG.s4p
 KR_ch_3in_PCB_NPC_150mm_29AWG_BP_800mm_27AWG_NPC_200mm_29AWG.s4p   KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_200mm_29AWG.s4p
 KR_ch_3in_PCB_NPC_150mm_29AWG_BP_800mm_27AWG_NPC_250mm_29AWG.s4p   KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_250mm_29AWG.s4p
 KR_ch_3in_PCB_NPC_150mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG.s4p   KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG.s4p
 KR_ch_3in_PCB_NPC_150mm_29AWG_BP_800mm_27AWG_NPC_350mm_29AWG.s4p   KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_350mm_29AWG.s4p
 KR_ch_3in_PCB_NPC_150mm_29AWG_BP_800mm_27AWG_NPC_400mm_29AWG.s4p   KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_400mm_29AWG.s4p

 KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NPC_150mm_29AWG.s4p   KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NPC_150mm_29AWG.s4p
 KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NPC_200mm_29AWG.s4p   KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NPC_200mm_29AWG.s4p
 KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NPC_250mm_29AWG.s4p   KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NPC_250mm_29AWG.s4p
 KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG.s4p   KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG.s4p
 KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NPC_350mm_29AWG.s4p   KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NPC_350mm_29AWG.s4p
 KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NPC_400mm_29AWG.s4p   KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NPC_400mm_29AWG.s4p

 KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NPC_150mm_29AWG.s4p   KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NPC_150mm_29AWG.s4p
 KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NPC_200mm_29AWG.s4p   KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NPC_200mm_29AWG.s4p
 KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NPC_250mm_29AWG.s4p   KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NPC_250mm_29AWG.s4p
 KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG.s4p   KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG.s4p
 KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NPC_350mm_29AWG.s4p   KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NPC_350mm_29AWG.s4p
 KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NPC_400mm_29AWG.s4p   KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NPC_400mm_29AWG.s4p
17

## Page 18

KR Backplane Cable Channels


 File Naming Convention: XTLK Channels


                                       NPC Cable     Backplane         Backplane            NPC Cable          PCB Length                                            Gauge (Host 1)  Cable Length      Cable Gauge            Gauge (Host 2)

       KR_ch_3in_PCB_NPC_[length]mm_29AWG_BP_800mm_27AWG_NPC_[length]mm_29AWG _[xtlk][#].s4p

                        NPC Cable Length (Host 1)                    NPC Cable Length (Host 2)
                                250mm                                  250mm         XTLK Type     Aggressor #                                300mm                                  300mm
                                350mm                                  350mm           FEXT          [1,2,…6]
                                400mm                                  400mm          NEXT


                                                                  Port 1                               Port 2
                                                 Aggressor                                                                        Thru Channel             TP5
                                                Source    Port 3                               Port 4


18

## Page 19

KR Backplane Cable Channels


  XTLK Channel Files:
                           Host 1 NPC Cable: 150mm
                           Host 2 NPC Cable: ### = [150, 200, 250, 300, 350, 400] mm

                         KR_ch_3in_PCB_NPC_150mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT1.s4p
                         KR_ch_3in_PCB_NPC_150mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT2.s4p
                         KR_ch_3in_PCB_NPC_150mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT3.s4p
                         KR_ch_3in_PCB_NPC_150mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT4.s4p
                         KR_ch_3in_PCB_NPC_150mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT5.s4p
                         KR_ch_3in_PCB_NPC_150mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT6.s4p

                        KR_ch_3in_PCB_NPC_150mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT1.s4p
                        KR_ch_3in_PCB_NPC_150mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT2.s4p
                        KR_ch_3in_PCB_NPC_150mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT3.s4p
                        KR_ch_3in_PCB_NPC_150mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT4.s4p
                        KR_ch_3in_PCB_NPC_150mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT5.s4p
                        KR_ch_3in_PCB_NPC_150mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT6.s4p


19

## Page 20

KR Backplane Cable Channels


  XTLK Channel Files:
                           Host 1 NPC Cable: 200mm
                           Host 2 NPC Cable: ### = [150, 200, 250, 300, 350, 400] mm

                         KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT1.s4p
                         KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT2.s4p
                         KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT3.s4p
                         KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT4.s4p
                         KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT5.s4p
                         KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT6.s4p

                        KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT1.s4p
                        KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT2.s4p
                        KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT3.s4p
                        KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT4.s4p
                        KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT5.s4p
                        KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT6.s4p


20

## Page 21

KR Backplane Cable Channels


  XTLK Channel Files:
                           Host 1 NPC Cable: 250mm
                           Host 2 NPC Cable: ### = [150, 200, 250, 300, 350, 400] mm

                         KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT1.s4p
                         KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT2.s4p
                         KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT3.s4p
                         KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT4.s4p
                         KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT5.s4p
                         KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT6.s4p

                        KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT1.s4p
                        KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT2.s4p
                        KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT3.s4p
                        KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT4.s4p
                        KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT5.s4p
                        KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT6.s4p


21

## Page 22

KR Backplane Cable Channels


  XTLK Channel Files:
                           Host 1 NPC Cable: 300mm
                           Host 2 NPC Cable: ### = [150, 200, 250, 300, 350, 400] mm

                         KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT1.s4p
                         KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT2.s4p
                         KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT3.s4p
                         KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT4.s4p
                         KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT5.s4p
                         KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT6.s4p

                        KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT1.s4p
                        KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT2.s4p
                        KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT3.s4p
                        KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT4.s4p
                        KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT5.s4p
                        KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT6.s4p


22

## Page 23

KR Backplane Cable Channels


  XTLK Channel Files:
                           Host 1 NPC Cable: 350mm
                           Host 2 NPC Cable: ### = [150, 200, 250, 300, 350, 400] mm

                         KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT1.s4p
                         KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT2.s4p
                         KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT3.s4p
                         KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT4.s4p
                         KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT5.s4p
                         KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT6.s4p

                        KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT1.s4p
                        KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT2.s4p
                        KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT3.s4p
                        KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT4.s4p
                        KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT5.s4p
                        KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT6.s4p


23

## Page 24

KR Backplane Cable Channels


  XTLK Channel Files:
                           Host 1 NPC Cable: 400mm
                           Host 2 NPC Cable: ### = [150, 200, 250, 300, 350, 400] mm

                         KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT1.s4p
                         KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT2.s4p
                         KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT3.s4p
                         KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT4.s4p
                         KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT5.s4p
                         KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_FEXT6.s4p

                        KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT1.s4p
                        KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT2.s4p
                        KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT3.s4p
                        KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT4.s4p
                        KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT5.s4p
                        KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NPC_###mm_29AWG_NEXT6.s4p


24
