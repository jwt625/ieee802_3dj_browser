# Optical auto-negotiation (OAN) baseline

## Page 1

Optical auto-negotiation
        (OAN) baseline

                       Matt Brown, Alphawave Semi
                              Kent Lusted, Intel
                             Gary Nicholl, Cisco
                                    Ali Ghiasi, Ghiasi Quantum
                                  Ulf Parkholm, Ericsson





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                           1

## Page 2

Supporters
  Mike Dudek, Marvell





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                           2

## Page 3

Introduction


  •  There has been a series of contributions proposing methods and reasons to
      specify optical auto-negotiation for optical PHYs.
  •  An accompanying presentation provides some background on OAN.
       •  https://www.ieee802.org/3/dj/public/24_05/brown_3dj_03_2405.pdf
  •  Another presentation proposes a baseline for optical link training which is a
      different topic.
       •  https://www.ieee802.org/3/dj/public/24_05/ghiasi_3dj_01_2405.pdf
  •  This contribution gathers proposals from several previous contributions with
     the intent of proposing a baseline specification for OAN.





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                           3

## Page 4

Previous presentations proposing
 specifications for OAN

  •  2023 November Plenary Meeting
       •   https://www.ieee802.org/3/dj/public/23_1128/brown_3dj_01a_2311.pdf
          Matt Brown, et al
  •  2024 January Interim Meeting
       •   https://www.ieee802.org/3/dj/public/24_01/brown_3dj_02_2401.pdf
          Matt Brown, et al
  •  2024 March Plenary Meeting
       •   https://www.ieee802.org/3/dj/public/24_03/brown_3dj_03_2403.pdf
          Matt Brown, et al





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                           4

## Page 5

Motivation

  •  The primary motivation at this time for OAN is to provide a means
    to select between a FEC mode that includes Inner FEC (AKA FECi)
    and another that does not include Inner FEC (AKA FECo).
  •  These FEC modes are represented by one of two PHY types:
       •  For Inner FEC (FECi)…
              •  200GBASE-FR1, 400GBASE-DR2-2, 800GBASE-DR4-2, 1.6TBASE-DR8-2, or 800GBASE-
            FR4
       •  For no Inner FEC (FECo)…
              •  200GBASE-DR1, 400GBASE-DR2, 800GBASE-DR4, 1.6TBASE-DR8, or 800GBASE-FR4-500





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                           5

## Page 6

Starting point

  •  This motivation (previous slide) is essentially the same that inspired
     specification of auto-negotiation for electrical (CR, KR) PMDs
    defined in Clause 73.
       •  brown_3dj_01a_2311 proposed that this could be repurposed for OAN
  •  The Clause 73 AN provides all of the features needed for OAN plus
     extra features to support future needs.
  •  Reuse of Clause 73 AN will enable significant leverage of mature
    designs used for electrical AN.
  • No need to reinvent the wheel.





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                           6

## Page 7

Useful features


  • Means to exchange information between link partners
       •   e.g., signaling and data structure
  • Means to initiate automatic configuration
  • Means to select which technologies to permit
  • Means to select a common mode of operation
       •  Also detect technology mismatch
  • Means to transition from automatic configuration to data mode
  •  State machines to coordinate the above features





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                           7

## Page 8

General high level state diagram



                                                          Restart link

                                                 Restart action
                                                 complete

                                              Send and                        No common
                    mode exchanged             receive data

                                          Data exchange
                                                 complete                                                                              Link training fails or
                                                                              receive input fails
                                                     Determine
                                           common
                                       PHY types

                              Common PHY type
                                               determined

                                                                Start link
                                                           operation





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                           8

## Page 9

Optical OAN specification summary

  •  Use Clause 73 as a starting point with considerations as follows.
  •   Include new optical auto-negotiation (OAN) sublayer below the PMD.
  •   Specify OAN is optional to implement and optional to use.
  •   Imply that OAN is co-resident with the PMD on the module, i.e., not on the host.
  •  Use signaling as defined in 73.5 except...
       •   specify OMA requirements rather than electrical peak to peak swing
       •   Specify other optical parameters as necessary, but inclusive of any anticipated PMD specifications
       •  On transmitter, transmit AN over the lane that is deemed as lane 0.
       •  On receiver, monitor for AN on all lanes, then use lane on which AN signal is detected. (allows for mismatch fiber
             connect)
  •  Use page structure (base and next pages) and delineation based on those defined in 73, except…
       •   Specify new allocation of PHY types and capabilities to base page rather than specification in 73.6.
       •   Specify new PHY prioritization table.
  •  Use state machines defined in Clause 73





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                           9

## Page 10

Optical Auto-Negotiation (OAN) sublayer




                              ▪OAN specified in a standalone clause or annex.
                                           ▪In the figure to the left, it is assumed that it is specified in
                                                        Clause 500.
                                           ▪Based upon, but not the same as Clause 73.
                              ▪OAN sublayer is positioned below the PMD.
                                              ▪Implementation of OAN is optional.
                                   ▪Use of OAN is optional.
                                   ▪The PHY is configured only once AN has determined a
                                       common technology (highest common denominator or
                                             HCD).





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                          10

## Page 11

Functions and signaling


  • OAN has three functions
       • OAN transmit – send advertised information to the link partner
       • OAN receive – receive advertised information from the link partner
       • OAN arbitration – determines common advertised technology





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                          11

## Page 12

Clause 73 – link codeword structure





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                          12

## Page 13

Link codeword fields

  •  Define the link codeword fields based on Clause 73 as follows:
       •  The base page provides 48 bits, denoted D0 to D47 or D[0:47] of
         information to be exchanged.
              •   Selector field S[0:4] from D[0:4] – no change
              •  Echoed nonce field E[0:4] from D[5:9] – no change
              •  Pause capability field C[0:2] from D[10:12] – no change
              •  RF/ACK/NP fields from D(13:15) – no change
              •  Transmitted nonce field T[0:4] from D[16:20] – no change
              •  Technology advertisement A[0:26] from D[21:47] – this is changed
                     •   Define A[0:26] with technologies mapped on next slide.





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                          13

## Page 14

Link codeword advertisement field A[0:27]

▪Allocate A[0:27] to technologies as shown in the table to         Bit         Technology                Capability
  the right.                                               A0    1.6TBASE-DR8-2         1.6 Tb/s, 2 km, parallel
                                                         A1    1.6TBASE-DR8           1.6 Tb/s, 500 m, parallel
▪A value of 1 indicates that the PHY is advertising the
                                                         A2    800GBASE-FR4         800 Gb/s, 2 km, duplex  corresponding technology.
                                                         A3    800GBASE-DR4-2       800 Gb/s, 2 km, parallel
▪It is expected that if advertising a technology, the
                                                         A4    800GBASE-FR4-500m   800 Gb/s, 500 m, duplex
  implementation can support that PHY type.
                                                         A5    800GBASE-DR4        800 Gb/s, 500 m
▪Although module may support a large set of PHY types,        A6    400GBASE-DR2-2       400 Gb/s, 2 km, parallel
  AN may advertise only a subset.                                                         A7    400GBASE-DR2        400 Gb/s, 500 m
  ▪e.g., A particular PHY type can be forced by advertising only                                                         A8    200GBASE-FR1         200 Gb/s, 2 km, parallel
     that PHY type.
                                                         A9    200GBASE-DR1        200 Gb/s, 500 m

                                   …

                                                          A27    Reserved





 May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                          14

## Page 15

Priority resolution table

▪     If the two devices, one at each end of a fiber, advertise            Priority       Technology                Capability
    multiple common technologies, then a mechanism to              1     1.6TBASE-DR8-2         1.6 Tb/s, 2 km, parallel
                                                                               highest    reconcile is required.
                                                                    2     1.6TBASE-DR8           1.6 Tb/s, 500 m, parallel
▪  A prioritization table is defined to determine which of a set
                                                                    3    800GBASE-FR4         800 Gb/s, 2 km, duplex
    of common technologies to select.
                                                                    4    800GBASE-DR4-2       800 Gb/s, 2 km, parallel
▪  A priority table, to the right, is proposed as a means to                                                                    5    800GBASE-FR4-500m   800 Gb/s, 500 m, duplex
    determine the highest common denominator (HCD).                                                                    6    800GBASE-DR4        800 Gb/s, 500 m
▪   The proposed order of priority based upon the following           7    400GBASE-DR2-2       400 Gb/s, 2 km, parallel
     criteria, in order of prioritization:                                 8    400GBASE-DR2        400 Gb/s, 500 m
     ▪   Ethernet rate: higher rate = higher priority                        9    200GBASE-FR1         200 Gb/s, 2 km, parallel
     ▪   Reach: longer reach = higher priority                            10    200GBASE-DR1        200 Gb/s, 500 m
                                                                              lowest     ▪   Data rate per lane: higher data rate = higher priority
     ▪   Number of fibers (inverse): fewer fibers = higher priority
            ▪    e.g., FR4 higher priority than DR4-2





   May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                          15

## Page 16

Example of technology resolution

                  TX1
                  TX2
                                                                                      RX1                                                                                                               Module        1  TX3                                                                                      RX2                                                                                                               #2                  TX4
              AN                                                                        RX3    (no break-out)      Module       RX1                                         Group                                                                      RX4
        #1         RX2                                                                                 AN                                                                                                            4 fibers per     (break-out)      RX3                                                                     TX1
                                                                                                                                                direction                 RX4                                                                     TX2
                                                                                           TX3    8 fibers per                  TX5                                                                                   800 Gb/s total                                                                                           TX4       direction                  TX6
        2  TX7
    1.6 Tb/s total                  TX8
              AN                 RX5                                         Group                 RX6
                 RX7
                 RX8

Scenario      Module #1 advertises on    Module #2 advertises on    Common advertised        HCD selected
             TX1 (TX “lane 0”)          TX1 (TX “lane 0”)             capabilities

1            800GBASE-DR4-2 (A3)      800GBASE-DR4-2 (A3)      800GBASE-DR4-2            800GBASE-DR4-2
            800GBASE-DR4 (A5)       800GBASE-DR4 (A5)       800GBASE-DR4                (based on priority table)

1            800GBASE-DR4-2 (A3)      800GBASE-DR4-2 (A3)      800GBASE-DR4-2            800GBASE-DR4-2
                                   800GBASE-DR4 (A5)                                                             (i.e., module #1 forces FECi)

2            800GBASE-DR4 (A5)        800GBASE-DR4-2 (A3)      800GBASE-DR4             800GBASE-DR4
                                   800GBASE-DR4 (A5)                                                             (i.e., module #1 forces FECo)

3            800GBASE-DR4-2 (A3)      800GBASE-DR4 (A5)       No common capability        MISMATCH ERROR
    May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                          16

## Page 17

Use of “next pages”


  •  “next pages” provide extra bits to expand beyond the base page.
  •  Any number of “next pages” may be used.
  •  These can be used for various reasons:
       •  Not enough bits on base page; use for forward compatibility.
       •  Use for vendor specific purpose outside the scope of IEEE.
  •  For OAN, include “next pages” as specified in 73.7.7 for forward
     compatibility and vendor specific use.





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                          17

## Page 18

Clause 73 – AN signaling





                                 Given 3.2 ns width (T3)
                                            this is equivalent to NRZ
                                       signaling rate 312.5 MBd





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                          18

## Page 19

OAN Signal Characteristics

▪  The timing requirement are the same as defined in Clause 73.
▪  The signal will be defined by optical rather than electrical characteristics.
     ▪  The table below is proposed as a starting point.
     ▪  The range of OMA should be specified to be inclusive of the ranges natural for the expected PMD types.
     ▪   Are there other optical parameters that must be constrained?




                    Parameter               Value               Unit

               Transmit OMA              TBD to TBD         dBm

               Receive OMA               TBD to TBD         dBm





   May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                          19

## Page 20

Clause 73 AN – State diagrams – transmitter and
 receiver





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                          20

## Page 21

Exchange advertised abilities
                                                                                                                                      Restart link
 Clause 73 AN
 – arbitration





                                                                                                                                                Mutually
                       “Parallel detection” for                                                                                          acknowledge
             PHYs that do not support                                                                                                                  that common
                           auto-negotiation                                                                            mode is
                                                                                                                                                              available.


                                               Initiate AN
                                             (start here)

                                                                                                                                    Wait for next
                                                                                                                        page if
                            Wait for negotiated link to                                                                                                  available.
                                          start up successfully





                                 Normal operation





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                          21

## Page 22

State Diagrams
  •  The transmit and receive state diagrams manage the pattern
    generation and detection
       •  For OAN use the state diagrams in Figure 73-9 and Figure 73-10 without
         modification.
  •  The arbitration state diagram manages AN as a whole including
      initializing and restarting the link, interpretation of the pages.
       •  For OAN use the state diagram in Figure 73-11 except
              •   link_fail_inhibit_timer value is TBD.
              •   link_status is TBD
                     •  Might be the PCS status provided by the host or might be a parameter from the segment
                  by segment link training (or both).





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                          22

## Page 23

Example AN High-Level Process

  •  Host picks Ethernet rate: e.g., 800GE (same number of fibers for both PHY types)
  •  Host configures the AUI or AUIs for 800G
  •  Host configure the module optics:
       •   Configures for OAN
       •   Configures advertised PHY types (e.g., 800GBASE-DR4 and 800GBASE-DR4-2)
       •    Initiates module PHY operation
  •  Module actions after host passes the baton
       •   Sends AN pages
       •   Receive AN pages
       •   Determine HCD
       •     If HCD, then module configures itself for that HCD PHY type; otherwise AN restarts
       •   Starts the optical PMD operation
       •   Going to AN_good requires some confirmation that the link is working (TBD)
              •    could be provided by host or by link training
       •  On fault AN state machine restarts
              •    Could be provided by host or by local Inner FEC state  (if Inner FEC PHY detects loss of inner FEC synchronization)



May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                          23

## Page 24

Summary


  •  This contribution proposes a specification for optical auto-
     negotiation of PHY types with future expandability.
  •  This proposal may be adopted as a starting point for optical auto-
     negotiation for the following PHY types:
       •  200GBASE-FR1 and 200GBASE-DR1
       •  400GBASE-DR2-2 and 400GBASE-DR2
       •  800GBASE-DR4-2 and 800GBASE-DR4
       •  1.6TBASE-DR8-2 and 1.6TBASE-DR8
       •  800GBASE-FR4 and 800GBASE-FR4-500





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                          24

## Page 25

Thanks





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                          25
