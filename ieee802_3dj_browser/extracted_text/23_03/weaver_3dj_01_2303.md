# 212Gb/s Per Lane KR Cable Backplane Channels

## Page 1

212Gb/s Per Lane PAM4 KR Cabled Backplane Channels





      Jim Weaver - Arista Networks
      Jason Chan - Arista Networks





1

## Page 2

Contributors



  § Sam Kocsis - Amphenol
  §  Merrick Moeller - Amphenol
  § Michael Rowlands - Amphenol
  § Marc Charbonneau - Amphenol
  § Vysakh Sivarajan - Amphenol





2

## Page 3

Overview


§  This is a preliminary investigation into a typical host-to-host cabled backplane architecture

§  These are high-loss KR channels, as are found in large switches and routers.

§  The intent is to facilitate early discussion among participants using realizable channels

     • PCB trace s-parameter data measurement procedure similar to Delta-L but using AFR
     •  Cable models vetted with measured data by Merrick Moeller, affiliated with Amphenol
     •  Connector simulation models provided by Vysakh Sivarajan, affiliated with Amphenol
     •  All PCB footprints designed using HFSS and conform to the DFM rules of major fabricators

§  These models are ball-to-ball to allow use with different package models

     •  Bump-to-bump channel specification is still critical, owing to large package losses

§  Development is continuing, so all models are subject to continuous refinement.

     • New channels will be contributed as refinements are made


3

## Page 4

Description


  §  Simulation of a typical KR cabled backplane architecture over various cable lengths
  §  Contributions:
        • BGA / PCB trace / NPC via escapes simulated with HFSS
        • NPC + BP cable assemblies: provided by Michael Rowlands, affiliated with Amphenol
  §  Ball-to-Ball topology: does not include package effects
  §  This presentation does NOT propose the following:
        •  Specific aggregate or cable losses
        •  Specific host architecture implementations

                      TP0                                                                         TP5
                                                           Backplane Channel


          Host ASIC Package                                                                                  Host ASIC Package
                                   29AWG                                                                  29AWG             Not Included                                                        BP                     BP                                                                         NPC               Not Included                               NPC
                                              Cable                                    Cable                                                                 Cable                      Cable
                                                        Conn     27AWG      Conn
                  PCB Etch                      BP Cable                  PCB Etch

              BGA         NPC                                NPC          BGA
4                    Vias              Vias                                               Vias              Vias

## Page 5

KR Backplane Cable Assembly + Host


§  PCB Composition                                             §   Cable Assembly Composition
        •  BGA & NPC Breakout Footprints                                   •   Near Packaged Copper (NPC)
       —  ~ 3mm PTH breakout depth                    —  95 ohm 29 AWG Twinax lengths
       —  8 mil vias with 5 mil stubs                         —  200mm, 250mm, 300mm, 350mm, 400mm
       —  Conforms to current PCB fab design rules             —  Room Temperature
       —  Nothing exotic: no skip layers, no microvias            —  Assumes symmetric lengths on both sides of
                                                                                   channel        •   Host Breakout Trace
                                                                                        •  BP Cable Connector + Twinax       —  Fanout length to NPC’s: ~ 3 inches
                                           —  95 ohm 27 AWG       —   Loss: ~ 1.25 dB/in @ 53.125 GHz
                                           —  Twinax length: 800mm       —  90 ohm @ 6 mil line width
                                           —  Room Temperature       —  Room Temperature
                                    TP0                                                          TP5
                                                                  Backplane Channel

                           Host ASIC Package                                                              Host ASIC Package
                                            29AWG   BP                BP  29AWG NPC           Not Included                              Not Included        NPC
                                                          Cable   Cable                Cable   Cable
                                                                  Conn   27AWG    Conn
                            PCB Etch                BP Cable             PCB Etch

                         BGA       NP                          NP        BGA
                                    Vias        C                          C            Vias5
                                                  Vias                                     Vias

## Page 6

Signaling Topology





                                                                    Host 1 Signal           Host 2 Signal

                                                                     XTLK1                XTLK1

                                                                     XTLK2                XTLK2
     Host 1 BGA Grid                                                          Host 2 BGA Grid                                                                     XTLK3                XTLK3

                                                                    TP0                 TP5
                                                                       Tx Victim             Rx Victim

            XTLK4                                             XTLK4                XTLK4                                 XTLK4

  XTLK2               XTLK6                                                                XTLK2               XTLK6                                                                     XTLK5                XTLK5
           TP0 Victim                                                                                   TP5 Victim
                                                                     XTLK6                XTLK6
  XTLK1               XTLK5                                                                XTLK1               XTLK5
            XTLK3               XTLK [1:6] on Host 1 / Host 2 are                        XTLK3
                                     configurable as Tx or Rx
                                                         TP0                                                                                     TP5
                                                                                                        Backplane Channel
 GND Pad
                                                Host ASIC Package                                                                                                 Host ASIC Package
                                                                     29AWG                                                                                                         29AWG                                                   Not Included                                                                                                                 NPC                  Not Included                                                               NPC Signal Pad                                                                                          Cable     BP                   BP                                                                                                                                         Cable
                                                                                                    Cable                     Cable
                                                                                      Conn      27AWG      Conn
                                              PCB Etch                          BP Cable                      PCB Etch

6                                       BGA           NPC                                      NPC            BGA
                                                          Vias                Vias                                                       Vias                 Vias

## Page 7

KR BP Cable Channel Model
     Sdd21 / Sdd11





       NPC Cable (mm)    BP Cable (mm)    IL @ 53.125 GHz (dB)
          200mm          800mm              23.48
          300mm          800mm              25.41
7         400mm          800mm              27.67

## Page 8

KR BP Cable Channel Model
     Power Sum FEXT





                                                                                                             Host 1 Signal           Host 2 Signal
                                                                                                                   Tx XTLK1              Rx XTLK1  FEXT1

                                                                                                                   Tx XTLK2              Rx XTLK2  FEXT2

                                                                                                                   Tx XTLK3              Rx XTLK3   FEXT3

                                                                                                         TP0                 TP5
                                                                                                                Tx Victim             Rx Victim
                                                                                                                   Tx XTLK4              Rx XTLK4  FEXT4

                                                                                                                   Tx XTLK5              Rx XTLK5  FEXT5
                                                                                                                   Tx XTLK6              Rx XTLK6  FEXT6





8

## Page 9

KR BP Cable Channel Model
     Power Sum NEXT





                                                                                                             Host 1 Signal           Host 2 Signal
                                                                                                           Rx XTLK1              Rx XTLK1  NEXT1

                                                                                                           Rx XTLK2               Tx XTLK2  NEXT2

                                                                                                           Rx XTLK3               Tx XTLK3  NEXT3

                                                                                                         TP0                 TP5
                                                                                                                Tx Victim             Rx Victim
                                                                                                           Rx XTLK4               Tx XTLK4  NEXT4

                                                                                                           Rx XTLK5               Tx XTLK5  NEXT5
                                                                                                           Rx XTLK6               Tx XTLK6  NEXT6





9

## Page 10

KR BP Cable Channel Model
     Power Sum XTLK (Mixed Tx/Rx Example)





                                                                                                              Host 1 Signal           Host 2 Signal
                                                                                                            Rx XTLK1               Tx XTLK1  NEXT1

                                                                                                                     Tx XTLK2              Rx XTLK2  NEXT2

                                                                                                            Rx XTLK3               Tx XTLK3   FEXT3

                                                                                                          TP0                 TP5
                                                                                                                 Tx Victim             Rx Victim
                                                                                                                     Tx XTLK4              Rx XTLK4  FEXT4

                                                                                                                     Tx XTLK5              Rx XTLK5  FEXT5
                                                                                                            Rx XTLK6               Tx XTLK6  NEXT6





10

## Page 11

Summary



    •  Contributed channels model a KR link with a cable backplane – daughter cards use near package cabling





              •  TP0 to TP5 insertion losses range from 23.5dB to 27.7dB in five different model variants

              •   Each variant contains 7 signal lanes: 1 victim and 6 aggressors

              •   Return losses less than –10dB to 70GHz

              •   Power summed FEXT less than –50dB to ~80GHz

              •   Power summed NEXT less than –40dB to ~65GHz
11

## Page 12

KR Backplane Cable Channels



   File Naming Convention: TP0àTP5 Thru Channels

                                                       NPC Cable        Backplane           Backplane
                          PCB Length                            Gauge         Cable Length        Cable Gauge


               KR_ch_3in_PCB_NPC_[length]mm_29AWG_BP_800mm_27AWG_thru.s4p



                                          NPC Cable Length                                                                                                   Port 1                                Port 2
                                                 250mm
                                                 300mm          TP0                 Thru Channel             TP5
                                                 350mm                     Port 3                                Port 4
                                                 400mm
           Thru Channel Files:
          KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_thru.s4p
         KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_thru .s4p
         KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_thru .s4p
         KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_thru .s4p
         KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_thru .s4p
12

## Page 13

KR Backplane Cable Channels



 File Naming Convention: XTLK Channels


                                                                                                       Backplane                                                NPC Cable        Backplane
                   PCB Length                                                                  Cable Gauge                                                          Gauge         Cable Length


        KR_ch_3in_PCB_NPC_[length]mm_29AWG_BP_800mm_27AWG_[xtlk][#].s4p


                        NPC Cable Length                                                        XTLK Type     Aggressor #
                             250mm                                                         FEXT          [1,2,…6]
                             300mm                                                      NEXT
                             350mm
                             400mm

                                                                                           Port 1                                Port 2
                                                                       Aggressor                                                                                              Thru Channel             TP5
                                                                     Source    Port 3                                Port 4


13

## Page 14

KR Backplane Cable Channels



  XTLK Channel Files:


             200mm NPC Cables                            250mm NPC Cables

  KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_FEXT1.s4p        KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_FEXT1.s4p
  KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_FEXT2.s4p        KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_FEXT2.s4p
  KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_FEXT3.s4p        KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_FEXT3.s4p
  KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_FEXT4.s4p        KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_FEXT4.s4p
  KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_FEXT5.s4p        KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_FEXT5.s4p
  KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_FEXT6.s4p        KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_FEXT6.s4p
  KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NEXT1.s4p        KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NEXT1.s4p
  KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NEXT2.s4p        KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NEXT2.s4p
  KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NEXT3.s4p        KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NEXT3.s4p
  KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NEXT4.s4p        KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NEXT4.s4p
  KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NEXT5.s4p        KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NEXT5.s4p
  KR_ch_3in_PCB_NPC_200mm_29AWG_BP_800mm_27AWG_NEXT6.s4p        KR_ch_3in_PCB_NPC_250mm_29AWG_BP_800mm_27AWG_NEXT6.s4p





14

## Page 15

KR Backplane Cable Channels


  XTLK Channel Files:


             300mm NPC Cables                            350mm NPC Cables

  KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_FEXT1.s4p        KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_FEXT1.s4p
  KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_FEXT2.s4p        KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_FEXT2.s4p
  KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_FEXT3.s4p        KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_FEXT3.s4p
  KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_FEXT4.s4p        KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_FEXT4.s4p
  KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_FEXT5.s4p        KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_FEXT5.s4p
  KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_FEXT6.s4p        KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_FEXT6.s4p
  KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NEXT1.s4p        KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NEXT1.s4p
  KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NEXT2.s4p        KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NEXT2.s4p
  KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NEXT3.s4p        KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NEXT3.s4p
  KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NEXT4.s4p        KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NEXT4.s4p
  KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NEXT5.s4p        KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NEXT5.s4p
  KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NEXT6.s4p        KR_ch_3in_PCB_NPC_350mm_29AWG_BP_800mm_27AWG_NEXT6.s4p





15

## Page 16

KR Backplane Cable Channels


  XTLK Channel Files:


                400mm NPC Cables

        KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_FEXT1.s4p
        KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_FEXT2.s4p
        KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_FEXT3.s4p
        KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_FEXT4.s4p
        KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_FEXT5.s4p
        KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_FEXT6.s4p
        KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NEXT1.s4p
        KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NEXT2.s4p
        KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NEXT3.s4p
        KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NEXT4.s4p
        KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NEXT5.s4p
        KR_ch_3in_PCB_NPC_400mm_29AWG_BP_800mm_27AWG_NEXT6.s4p





16
