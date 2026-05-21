# Enabling coherent PMDs to participate in 802.3dj APSU

## Page 1

Enabling coherent PMDs to
participate in 802.3dj APSU


              Gary Nicholl, Cisco       Sebastien Gareau, Ciena
             Matt Brown, Qualcomm     Guangcan Mi, Huawei
                  Jeff Slavick, Broadcom         Xiang He, Huawei
               Luz Osorio, Nokia       Leon Bruckman, NVIDIA
             Tom Huber, Nokia          Adee Ran, Cisco
            Marco Mascitto, Nokia              Jeff Maki, HPE



            IEEE 802.3dj Plenary, March 2026

## Page 2

Background
• There is a requirement to create paths that contain both 200G/lane AUIs and
  coherent interfaces.
• Annex 178B APSU is designed to minimize the amount of human intervention
  needed to initialize a path, which preserves the plug-and-play nature of Ethernet.
• The 800GBASE-LR1 and 800GBASE-ER1/ER1-20 PMDs currently do not participate
  in APSU.
     • These coherent PMDs do not “train” in the classical way IMDD optical interfaces perform
       training using O1 training frames.
     • Sending O1 frames on the line interface without pilot sequences is not a valid coherent
       signal.
• There are currently no provisions for these coherent PMDs to support the RTS
  function in P802.3dj D3.0.
• OIF 1.6T interfaces could also benefit from a solution to support the RTS function, as
  they make use of 200G/lane AUIs on the client interface.
     • RTS is slightly more complicated when you consider 1600ZR+ interface, as it has multiple
      multiplexed clients
             • The optical interface also needs to be in mission mode prior to the training of any client interface, as
              clients may be activated at any time throughout the life of the path


                                                                                                                              2

## Page 3

The issue ….



800GBASE-LR1





800GBASE-ER1/ER1-20





     ISL B currently presents an issue because there is no way to propagate RTS from ISL A to ISL C (and vice versa)

                                                                                                                                     3

## Page 4

Goals and assumptions

• Select mechanisms for coherent interfaces to signal RTS.
• The goal is to find solutions for the following interfaces as part of this effort:
     • IEEE 802.3: 800GBASE-LR1 and 800GBASE-ER1/ER1-20
     • OIF IAs: 1600ZR, 1600ZR+ and 1600CL
    as LR1 and CL share common attributes, and ZR, ZR+ and ER1 share common attributes.
• Do not change the model for RTS propagation in 178B.
     • Keep the training independent from RTS propagation.
• As much as possible, leverage the mechanisms currently found in P802.3dj
 D3.0 to perform the signaling of RTS.
     • We cannot use squelch to signal RTS for coherent interfaces
     • We cannot use O1 because it is not a valid coherent signal
• A common solution for LR1 and ER1 is not required but can be considered
 depending on the trade-offs.



                                                                                                                              4

## Page 5

Options for IEEE 800GBASE-LR1
(and OIF 1600CL)
The options presented in this section apply to both LR1 and CL





                                                                                                                              5

## Page 6

OPTION LR1-A
Inner FEC encoded PRBS31

• Indicate local_rts through selection of a locally generated pattern that is
 mapped into the LR1 inner FEC:
     • Transmit inverse-PRBS31 local pattern when !local_rts
     • Transmit PRBS31 local pattern when local_rts
• It may be possible to use the LOCAL_PATTERN mode of the ILT function to
 implement this option.





                                                                                                                              6

## Page 7

OPTION LR1-A


PRBS31 pattern insertion point and detection
point Cl184 Inner FEC

 •  Could be based on the test pattern generation and
   check points currently in P802.3dj D3.0 Cl184.
 •  Change would mean the ability to generate and detect
   an inverse-PRBS31 pattern, in addition to the currently
    defined PRBS31 pattern.





                                                                   7

## Page 8

OPTION LR1-B
 Define a new O2 training frame

• Presented on Nov 2025: https://www.ieee802.org/3/dj/public/25_11/ran_3dj_03_2511.pdf
• Define a new O2 training frame format. The O2 frame format provides only status signals, with
  no ability to change the transmitter pattern, modulation or equalization.
      •  For example, O2 training frame structure contains only the control and status fields Parity, Receiver Ready
        (local_rx_ready), Receiver frame lock (local_tf_lock) and Continue Training (local_rts) with a training pattern of
        free-running PRBS31.
• The O2 training frames are mapped into the LR1 Inner FEC, similar to the PRBS31 generator
  and checker in option LR1-A.
• TRAINING mode of the ILT function is used to implement this option.





                                                                                                                                 8

## Page 9

OPTION LR1-B                                                        O2 training frame
O2 training frame insertion point and
detection point (same as option LR1-A)





                                                                                                                                 9

## Page 10

OPTION LR1-C
Using pilot symbol sequences





                                                             •  Originally proposed in ILT for Coherent PMDs*
                                                             • The DSP frame contains a pilot sequence of 96 x
                                                      4-bits (P0 to P95) as described in Cl184.4.9
                                                             • Proposal is to use alternate pilot sequences to
                                                 represent RTS and !RTS
                                                                           • Must be DC balanced
                                                                           • Good auto-correlation for sync and channel
                                                           estimation
                                                                           • Low cross-correlation to minimize interference
                                                             •  It may be possible to use the LOCAL_PATTERN
                                    mode of the ILT function to implement this
                                                   option.



                                                                               *Guangcan Mi, Xiang He (IEEE plenary meeting, July 2025)
                                                                                               https://ieee802.org/3/dj/public/25_07/mi_3dj_01a_2507.pdf            10

## Page 11

Options for 800GBASE-ER1/ER1-20
(OIF 1600ZR, OIF 1600ZR+)
The options presented in this section apply to ER1, ER1-20, ZR and ZR+





                                                                                                                             11

## Page 12

OPTION ER1-A
GMP mapped PRBS31

• Same as Option LR1-A, using Cl186 PRBS31 generator/checker point at the
 GMP mapper.
• Note: in OIF applications, this can be done on a per client basis, which would
  facilitate client multiplexing.





                                                                                                                             12

## Page 13

OPTION ER1-A




PRBS31 pattern insertion point and detection
point Cl186 (GMP mapped)





                                                                 13

## Page 14

OPTION ER1-B
Define a new O2 training frame

• Same as Option LR1-B but inserting the O2 training frames at the input of the
 GMP mapper.
• Note: in OIF applications, this can be done on a per client basis, which would
  facilitate client multiplexing.





                                                                                                                             14

## Page 15

OPTION ER1-B
O2 training frame insertion point and detection
point (same as option ER1-A)                           O2 training frame





                                                                                                                                 15

## Page 16

OPTION ER1-C
Using OH bits in ER1 frame

• Unlike LR1, there are overhead bits available in the ER1 tributary frame
  (Cl186).
• Define bit values to indicate RTS status.
• Note: in OIF applications, this can be done on a per client basis, which would
  facilitate client multiplexing.





                                                                                                                             16

## Page 17

OPTION ER1-C
800GBASE-ER1 tributary frame overhead

                                                 Currently not used by ER1

                                                          0    1    2    3    4    5    6    7

                                                            CSF      MNT       RES    am_sf<0>   RD   LD


                                    MNT field (3-bits) used by ZR, ZR+
                                                                                       Proposed modification

                                                      Value  ITU G709.1           OIF ZR, ZR+           IEEE ER1

                                                            000     Normal Operation        Normal Operation        Normal Operation/RTS
                                                            001     Not used                Not used                  !RTS
                                                            010     Not used                Not used                Not used
                                                            011     Not used                Not used                Not used
                                                            100     Reserved (SquelchText)     Reserved                Reserved
                                                            101     LCK                  LCK                     Reserved
                                                            110     OCI                     Reserved                Reserved
                                                            111      AIS                      Reserved                Reserved                                                                                                                             17

## Page 18

Options Matrix



        Interface                      Options               Design Changes               Changes to D3.0

                                                                         Enhance the Inner FEC PRBS31 test pattern logic to                          LR1-A) Inner FEC encoded PRBS31         Low                                                                                 support inverted PRBS31
800GBASE-LR1
                                                                            The addition of training frame generation and(Compatible with OIF     LR1-B) Define a new O2 training frame        High                                                                                     detection logic in the Inner FEC sublayer
1600 CL)
                                                                   Need to specify a new pilot sequence to indicate                          LR1-C) Using pilot symbol sequences    Medium*/High                                                                                          !RTS, with associated detection logic
                                                                         Enhance the Inner FEC PRBS31 test pattern logic to                          ER1-A) GMP mapped PRBS31             Low                                                                                 support inverted PRBS31
800GBASE-ER1/ER1-20
                                                                            The addition of training frame generation and(Compatible with OIF     ER1-B) Define a new O2 training frame        High                                                                                     detection logic in the Inner FEC sublayer
1600ZR and 1600ZR+)
                                                                                      Specify the values of the MNT bits to indicate RTS                         ER1-C) Using OH bits in ER1 frame        None*/Low                                                                        and !RTS


                                                                                     *assuming programmability already exists



                                                                                                                                   18

## Page 19

Summary

• All the options are technically feasible.
• The options have different degrees of software and hardware
 implications on real world implementations.





                                                                                                                             19

## Page 20

Backup





                                                                                                                             20

## Page 21

OPTION LR1-B/ER1-B
Using an O2 training frame
                                          O2 pattern field structure
 O2 pattern format (identical to O1)                  (red indicates differences to O1, i.e. fields
                                                    not necessary for this application)





                                                                                                                             21

## Page 22

ILT function





                                                                                                                             22

## Page 23

RTS function





                                                                                                                             23

## Page 24

APSU





                                                                                                                             24

## Page 25

802.3dj ILT state diagrams



                                                “LOCAL_PATTERN” mode                                                      “TRAINING” mode
                                                           (mr_training_enable=False)                                                             (mr_training_enable=True)





                                                                                                                             25

## Page 26

RTS and ILT Functions





                                                                                                                             26

## Page 27

Example 1: 800GBASE-LR1



                                  APSU path
                         Pluggable Module A           Pluggable Module B

            PCS                                          FEC  PMD                                               SM-PMA                                                                                SM-PMA                                                 AUI                   AUI                               32:4                                                     4:32                                                                                                                                                                                                                     800GBASE-R                                                                                                                                    800GBASE-R           800GMII                       800GAUI-4 C2M                   Fiber Medium                     800GAUI-4 C2M                             800GMII                                                             Component                                                        Component                                                                                             4:32                                                     32:4 MAC/RS                                                                                                                                                                                                                                                                                                                                                                                              800GBASE-LR1        800GBASE-LR1                                                                                                                        800GBASE-R              MAC/RS
                    AUI                   AUI                                                                                                                                                                                                                                                                                                       Component                                                        Component                                                                                                                                                                                                                                                800GBASE-LR1        800GBASE-LR1                                        800GBASE-R                                                                                                    PMD  FEC                                                                                                                                 PCS                                                                              800GBASE-R                                                                                                                                                                                                                             800GBASE-R                                                                                                                                                                                                                                                                          SM-PMA                                                                               SM-PMA

                     ISL A                                                   ISL C                                                 ISL B

     ISL B currently presents an issue because there is no way to propagate RTS from ISL A to ISL C.



                                                                                                                             27

## Page 28

Example 2: 800GBASE-ER1/ER1-20



                                    APSU path
                          Pluggable Module A              Pluggable Module B

           PCS                                          FEC  PMA  PMD                                              SM-PMA                                                                                SM-PMA                                                          AUI                   AUI                              32:4                                                     4:32                                                                                                                                                                                                                                                               800GBASE-R                                                                                                                                    800GBASE-R          800GMII                       800GAUI-4 C2M                       Fiber Medium                         800GAUI-4 C2M                             800GMII                                                            Component                                                        Component                                                                                                             4:32                                                     32:4MAC/RS                                                                                                                                                                                                                                                                                                                                                                                                                   800GBASE-ER1        800GBASE-ER1         800GBASE-ER1                                                                                                                        800GBASE-R              MAC/RS
                    AUI                   AUI                                                                                                                                                                                                                                                                                                                                Component                                                        Component                                      800GBASE-R                                                                                                                                                                                                                                              800GBASE-ER1         800GBASE-ER1        800GBASE-ER1                                                                                                                                         PCS                                                                                                         PMD  PMA  FEC                                                                            800GBASE-R                                                                                                                                     800GBASE-R                                                                                                                                                                                                                                                                                                  SM-PMA                                                                               SM-PMA

                    ISL A                                                         ISL C                                                    ISL B

        ISL B currently presents an issue because there is no way to propagate RTS from ISL A to ISL C.



                                                                                                                                 28
