# A Baseline Proposal To Enable More Flexible Architectures and Longer Reach 200Gb/Lane Passive Copper Cables

## Page 1

A Baseline Proposal To Enable More
Flexible Architectures and Longer Reach
  200Gb/Lane Passive Copper Cables




                      Matt Brown, AlphaWave             Kent Lusted, Intel
                    Sam Kocsis, Amphenol            Rick Rabinovich, Keysight
                            Jason Chan, Arista             Mike Dudek, Marvell
                            Jim Weaver, Arista                  Piers Dawe, Nvidia
                   Adam Healey, Broadcom       Chris Diminico, PHY-SI/SenTekse
                          Karlheinz Muth, Broadcom          Richard Mellitz, Samtec
                       Howard Heck, Intel      Megha Shanbhag, TE Connectivity
                           Mike Li, Intel            Nathan Tracy, TE Connectivity




     1                                   November 2023

## Page 2

Supporters

• Leesa Noujeim, Google                • Jeffery Maki, Juniper Networks
• Cedric Lam, Google                                            • Ali Ghiasi, Ghiasi Quantum
• Alex Levin, Microsoft                                            • Mike Klempa, AlphaWave
• Karl Bois, Nvidia                                            • David Cassan, AlphaWave
• Scott Sommers, Molex
                                            • Upen Reddy Kareti, Cisco
• Vivek Shah, Molex
                                            • Pirooz Tooyserkani, Cisco
• Lenin Patra, Marvell
• Femi Akinwale, Intel
• Terry Little, FIT



  2

## Page 3

Background

• As CR signalling rates increase, the loss per length increases as
  f(GHz) increases, and the cable reach, decreases. To address this, this
  presentation proposes careful management of the budgeted losses for
 200G/lane passive copper cables
• July 2023: “A Possible Path to More Flexible Architectures and Longer
 Reach Passive Copper Cables” presentation (tracy_3dj_01a_2307.pdf)
  presented the concept of reallocating loss budget where it is not being
  utilized to enable more flexible architectures and longer cables.
• September 2023: “Considerations for Insertion Loss Budget Baseline”
  presentation (diminico_3dj_01a_2309.pdf) proposed insertion loss budgets
  for symmetrical link cases as well as these new flexible architectures and
  longer cables
• Further detail was requested in September to support the proposal




  3

## Page 4

Proposal from Sept: diminico_3dj_01a_2309


                                                         • Requested to bring
                                                  further support for HL
                                               (Host-Low) and HH
                                                 (Host-High)
                                             implementations
                                                         • Following slides show
                                               supporting examples





  4
              This is NOT a nomenclature proposal!  It’s about better utilization of our loss budgets

## Page 5

Package Losses


• Overall package size varies
      • NIC or FPGA may be small to medium package, short to
     medium traces
      • Switches or routers typically have larger packages
      •  Loss optimized/Radix optimized may have short, medium
      and long package traces, all in the same device

• Differences between shortest package trace to longest
                                                       Package  package trace within a given package become more
  significant with large packages                                                            Die

• We want to be able use every dB of loss effectively





  5

## Page 6

Package    Host PCB Traces
                                                                                                                                                                   Die                       IO Conn
  Host losses

                                                                                                 Near-Chip
                                                                                             Connector/Cable
                                                                                                                                                             Host PCB Traces• Host loss will vary:                                               Package
                                                                               Die                                         IO Conn
    • NIC or FPGA may have short to
    medium traces                                                                                                                                              IO Conn
                                                                                                                                                                                     Internal Twinax Cables

    • Nominal cases may have mix of PCB
      traces, and
                                                                Package
                                                                            Near-Chip
                                                                        Connector/Cable    • Mix of internally cabled twinax                                                                                                             IO Conn
                                                                     Die
     w/near-chip connectors,                                                                                          Host PCB Traces

    • Or, 100% cabled twinax


                                                                                                                                                                             Internal Twinax Cables

                                                                                                                                                                                          IO Conn
        6

## Page 7

HN (Host-Nominal) Possible Implementation


•  This has been adopted as baseline at Sept ’23:
        •  “Move to adopt the the CR host and cable assembly insertion loss budget
         proposed in diminico_3dj_01a_2309, slide 7 for the symmetrical CR use
           case.”
        •  See: (motion 5, page 22 of
         https://www.ieee802.org/3/dj/public/23_09/motions_3cwdfdj_2309.pdf )
        •  Host (pkg+PCB trace) loss of 11.5dB and cable assembly loss of 17dB were
         adopted
•  HN traditionally is for an implementation using a large package on a high radix port
   count. Some ports will fall into HN, but the extreme ports will be HH
•  11.5dB overall host loss –
         •   Example allocation, PCB host based:                                                                                          Near-Chip
                     •   5dB package
                                                                                      Connector/Cable
                     •   0.5dB BGA transition
                     •   6dB for PCB trace, ~4.28” reach, based on assumptions in weaver_3dj_elec_01_230831.pdf
                                                                   Package            Host PCB Traces
         •   Example allocation, cabled host based:                                                                         Die                                         IO Conn                     •   5dB for package
                     •   0.5dB for BGA transition
                     •   2.8dB for PCB trace, ~2” reach, based on assumptions in weaver_3dj_elec_01_230831.pdf                                                                           IO Conn
                     •   1dB for the Near package connector
                     •   2.2dB for 30AWG-6.8in cable                                                                                                                    Internal Twinax Cables





  7

## Page 8

HL (Host-Low) Possible Implementation

• The classic thought of HL is a NIC,
 but could also be a retimer
• 6.5dB overall HL loss –
    • Example allocation:
          • 3.9dB for package loss
          • 0.5dB for BGA transition
          • 2.1dB for PCB trace, ~1.5” reach, based on
          assumptions in
          weaver_3dj_elec_01_230831.pdf
                                                                                                                    Package    Host PCB Traces
                                                                                                                                          Die                       IO Conn





  8

## Page 9

HH (Host-High) Possible Implementation


• HH is for an implementation using a large package
  on a higher radix port count. Some ports will fall
  into HN, but the extreme ports will be HH
• 16.5dB overall host loss –
      • Example allocation, PCB host based:
               •  9dB package
               •  0.5dB BGA transition
               •  7dB for PCB trace, ~5” reach, based on assumptions in
              weaver_3dj_elec_01_230831.pdf

      • Example allocation, cabled host based:                          Package
               •  9dB for package
               •  0.5dB for BGA transition                                     Near-Chip                                                                         IO Conn
                                                                           Connector/Cable       Die               •  2.8dB for PCB trace, ~2” reach, based on assumptions in                                                                                                                                                 Host PCB Traces
              weaver_3dj_elec_01_230831.pdf
               •  1dB for the Near package connector
               •  3.2dB for 32AWG-8in cable




                                                                                                                                                                     Internal Twinax Cables

                                                                                                                                                                                   IO Conn
  9

## Page 10

HL, HN, and HH Can All Exist In A Single
 Implementation
• Best case pkg loss, worst case
 pkg loss all on the same device
                                                               Package
                                                                            Near-Chip• Low host loss, nominal host loss   Connector/Cable
                                                                                                                                                                                       IO Conn
 and high host loss all on the PCB                    Die
                                                                                                                                                 Host PCB Traces                    IO Conn


                                                                                                                                                                         Retimer• It is reasonable that product
 implementations can have a
 combination of HL, HN, HH
                                                                                                                                                                    Internal Twinax Cables

                                                                                                                                                                                       IO Conn• End users can leverage these
 combinations for longer external
  cables




  10

## Page 11

Flexible Host Architecture
                                            HL Host PCB Traces   Package

                                                                                                                                          IO Conn                        Die



 Near-Chip
Connector/    Package                            HN                           Connector/CableNear-Chip
   Cable                                                                              IO Conn                    CA-A, B                                                                                                                                                     Host PCB Traces   Package                  HN
             Die                                                                                                                                         IO
                                              Host PCB Traces              IO Conn                                                                Conn                       Die                      HL
                                                               Retimer                                                                                     IO
                                                                                                                                                    Conn

                                                                                                                                                                   Internal Twinax Cables



                                                 Internal Twinax Cables
                                                                                         IO Conn                                                                                                   Near-Chip                  HH                                     HH                                     Connector/
                                                                                                                                                                      Cable
                                                                                                 Package

                                                                                                                                          IO
                                                   CA-A: 12dB                                                       Conn                       Die
                                                                                                                                                       Host PCB Traces
                                                    CA-B: 17dB
      Cable Assembly Types

                                                     CA-C: 22dB                                                                                             Internal Twinax Cables
                                                                                                                                          IO
                                                                                                                      Conn
                                                   CA-D: 27dB
            11

## Page 12

Proposed CR die-to-die Informative Annex - Insertion Loss @53.125 GHz, page 1

      •  Flexible host architectures and cable assemblies

                              Link Configurations IL (TX to RX)

                                                                                                                                                                       Insertion Loss
                                                                                                                                Cable Assembly
                                            Device Package           Host-Low      Host-Nominal         Host-High                                    Cable +
                                          + Host PCB                6.5 dB           11.5 dB             16.5 dB                                 2*Connectors

                                    Host -Low 6.5 dB                 CA-A,B,C,D        CA-A,B,C            CA-A,B                  CA-A            12 dB


                                    Host-Nominal 11.5 dB             CA-A,B,C         CA-A,B             CA-A                                   17 dB
                                                                                                                         CA-B

                                                                                                                                       22 dB
                                     Host-High 16.5 dB                 CA-A,B          CA-A           not supported               CA-C

                                                                                                                                       27 dB
                                                                                                                     CA-D
                                            Proposed baseline content

                               Host-High                           Host-Low                                    Host-Nominal                          Host-Low





                                            CA-B=17 dB
                                                                                                                          CA-C=22 dB





                            MAX IL =40-(16.5+6.5)=17 dB
                                                                                        MAX IL =40-(11.5+6.5)=22 dB

               NOTE—The 16.5 dB and 6.5 dB ILdd                                               NOTE—The 11.5 dB and 6.5 dB ILdd
                     includes allowance for BGA and connector footprint vias.                                             includes allowance for BGA and connector footprint vias.               *Host Losses predicated on MTF IL assumptions
                                                                                                                                                        https://www.ieee802.org/3/df/public/
                                                                                                                                                         adhoc/electrical/22_0502/
12
               Note: Module compliance board (MCB) is not shown and is the subject of a separate proposal                                     diminico_3df_01_220502.pdf slide 7

## Page 13

page 2 Proposed CR die-to-die Informative Annex - Insertion Loss @53.125 GHz,


      •  Flexible host architectures and cable assemblies


                              Host-Low                            Host-Low                                     Host-High                            Host-Nominal





                                             CA-D=27 dB

                                                                                                                             CA-A=12 dB





                              MAX IL =40-(6.5+6.5)=27 dB
                                                                                          MAX IL =40-(16.5+11.5)=12 dB


            NOTE— 6.5 dB ILdd includes allowance for BGA and connector footprint vias.                      NOTE—The 16.5 dB and 11.5 dB ILdd includes allowance for BGA and connector footprint vias.





                                                                                                                                            *Host Losses predicated on MTF IL assumptions
                                                                                                                                                        https://www.ieee802.org/3/df/public/
13                                                                                                                                                      adhoc/electrical/22_0502/
               Note: Module compliance board (MCB) is not shown and is the subject of a separate proposal                                     diminico_3df_01_220502.pdf slide 7

## Page 14

Summary

• The concept of insertion loss ‘harvesting’ and reallocation has been
 introduced with strong support
• Baseline content has been proposed with supporting ‘example’
 implementations
• Consistent with actual use cases and deployments (at prior rates)
• Complementary to the symmetrical CR baseline (HN) that has already
 been adopted:
      • Move to adopt the the CR host and cable assembly insertion loss budget proposed in
       diminico_3dj_01a_2309, slide 7 for the symmetrical CR use case.
      •  See: (motion 5, page 22 of https://www.ieee802.org/3/dj/public/23_09/motions_3cwdfdj_2309.pdf )
• Enhances broad market potential




 14

## Page 15

Q & A





15

## Page 16

Adopted baseline CR die-to-die Informative Annex - Insertion Loss @53.125 GHz



                                                                TP2                         TP3




                              (die)       +                                                                                      +    (die)



                                                TP0d-TP5d= 11.5+17+11.5= 40 dB
                    NOTE—The 11.5 dB ILdd
                            includes allowance for BGA and               *HOST-NOMINAL                          HOST-NOMINAL
                         connector footprint vias.





                                                                               CA-B=17 dB





             *Host Losses predicated on MTF IL assumptions
              https://www.ieee802.org/3/df/public/                                                      MAX IL =40-(11.5+11.5)=17 dB
               adhoc/electrical/22_0502/
              diminico_3df_01_220502.pdf slide 7
 16                                                                                                         : Values adopted at Sept interim or prior

## Page 17

Cable Assembly    Mated-Cable IL

                                                                                           CA-A            Up to 12 dB
COM and Compliance Validation                                                                                             CA-B            Up to 17 dB

                                                                                             CA-C            Up to 22 dB
• COM analysis similar to 802.3ck                                                   CA-D            Up to 27 dB
  with addition of Host Loss
  options in COM setup file (Host-
                                                               Link Configurations IL (TX to RX)  Low, Host-Nominal, Host-High)
                                                      Device Package
• COM setup file would define a                 +            Host-Low (6.5 dB)   Host-Nominal (11.5 dB)    Host-High (16.5 dB)
  single reference allocation of                Host PCB
  package + PCB for each of the           Host-Low (6.5 dB)        CA-A,B,C,D             CA-A,B,C                CA-A,B
  Host options (H-L, H-N, H-H)                                                Host-Nominal (11.5 dB)       CA-A,B,C              CA-A,B                CA-A
• COM analysis would be done for                                                    Host-High (16.5 dB)         CA-A,B              CA-A
  a subset of cases depending on
                                                                                                                Link Configuration IL = 40dB (TP0d-TP5d)  the cable assembly

                                                                      Cable Assembly
                                                             Measurement
                                                                                                                                      Cable Assembly      •  Further work to be completed to                         (.sNp)                                                                     COM Script
        verify that additional validation                                                               (.m)                               (Pass/Fail)
                                                                                                                                       CA-A,B,C,D
       steps are not necessary                    COM Setup File
                                                                                                     (.xlsx)
 17
