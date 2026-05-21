# APSU support for 800GBASE-ER1/ER1-20

## Page 1

APSU support for 800GBASE-ER1/ER1-20
          Addresses comments #315, 126, 127, and 128 against D3.0



                             Gary Nicholl, Adee Ran – Cisco
                              Matt Brown - Qualcomm
                                            Jeff Slavick - Broadcom
                    Marco Mascitto, Tom Huber, Luz Osorio - Nokia
                                   Sebastien Gareau, Ciena
                               Leon Bruckman, NVIDIA



                                IEEE 802.3dj May 2026 Session

                                                                                                                                              1

## Page 2

Supporters

     •  Add my name!





                                                                                                                                             2




-

## Page 3

Background

      • Task force discussions and an associated straw poll during the March Plenary
       indicated a preference for the “ER1 Overhead” method to signal RTS state (see
      motions_3dj_2603)
      • Update presented in nicholl_178b_01_260422 at the Annex 178B Ad hoc April 22
             •  Straw poll (polls_178b_260422) showed clear support for the approach to map IS_SIGNAL service
              interface primitives to/from the MNT field in the 800GBASE-ER1 tributary frame overhead using
            the 2-bit mapping scheme (Yes 16 / No 0 / Abstain 1)
      • This presentation provides details for implementing the APSU signaling for an
     800GBASE-ER1 or 800GBASE-ER1-20 PHY.





                                                                                                                                             3




-

## Page 4

Quick review of the approach





                                                                                                                                             4




-

## Page 5

Overview of the proposal


       • 800GBASE-ER1 participates in APSU by transferring RTS status across the 800GBASE-ER1 PMD
       •  This is achieved by mapping the ER1 FEC sublayer service interface signal status primitives to the CSTAT
          bits (MNT field) of the 800GBASE-ER1 tributary frame overhead
       • Whether any APSU state machines run on ER1 interfaces depends on whether the existing state
       machines are refactored to separate the ILT and RTS functions; this is orthogonal to the discussion of
        encoding RTS information into the ER1 frame overhead.





                                                                                                                                             5




-

## Page 6

800GBASE-ER1 participates in APSU by transferring RTS status between
                                            the AUIs on either side of the medium



                                                        RTS status
                                                                                    (carried in CSTAT)





                                                        RTS status
                                                                                    (carried in CSTAT)





                                           No RTS (Figure 178B-9) or Training Control
                                                                (Figure 178B-10) state machines running
                                                    on the 800GBASE-ER1 Interfaces
                                                              (could be different if existing APSU state
                                                            machines are refactored)


                                                                                                                                             6




-

## Page 7

Mapping of RTS Status to CSTAT
     • RTS status from adjacent AUI interface is mapped to MNT field of the CSTAT octet in the 800GBASE-ER1
       tributary frame overhead as shown below:
                                                         Currently not used by ER1

                                                                0    1   2    3    4    5    6    7



                                                                                                                                                          am_sf
                                                                   CSF      MNT       RES    <0>  RD   LD



                                      MNT field (3-bits) used by ZR, ZR+
                                                                                            Proposed modification

                                                          Value  ITU G709.1          OIF ZR, ZR+    IEEE ER1

                                                               000     Normal Operation         Normal Operation   SIGNAL_OK = OK

                                                               001      Not used                 Not used         SIGNAL_OK = READY

                                                               010      Not used                 Not used         SIGNAL_OK = IN_PROGRESS

                                                                  011      Not used                 Not used         SIGNAL_OK = FAIL

                                                               100      Reserved (SquelchText)    Reserved          Reserved

                                                               101     LCK                LCK              Reserved

                                                                  110     OCI                    Reserved          Reserved

                                                                     111      AIS                    Reserved          Reserved
                                        Ref: https://www.ieee802.org/3/dj/public/26_03/mascitto_3dj_01a_2603.pdf                                                                                                                                             7




-

## Page 8

FEC:IS_SIGNAL.request

                                                                                                                                            In receive direction:

                                                                                                           Use received MNT field plus local status to generate
                                                                                                                           FEC:IS_SIGNALindication(SIGNAL_OK).





    In transmit direction:

   Use FEC:IS_SIGNAL.request(SIGNAL_OK) plus
    local status to set the transmit MNT field

                                                                                                                               Recover MNT field

                                                          Set MNT field




                                                                                                            Note: This slide captures the intended
                                                                                                                      behavior, but further work is required
                                                                                                                       to fully define the SIL function





                                                                                                                                             8




-

## Page 9

Proposed changes





                                                                                                                                             9




-

## Page 10

Service interface
   (proposed changes)
     •  In Cl186, add the service interface
        primitive shown to include
      SIGNAL_OK parameter in the
                                                                                                                                   FEC:IS_SIGNAL.request
       transmit direction
     •  FEC service interface (above the
      800GBASE-ER1 FEC)
              •  FEC:SIGNAL.request(SIGNAL_OK)





                                                                                                                                            10




-

## Page 11

800GBASE-ER1 FEC mapping to service interface
   (proposed changes)                                             Table 186-x FEC:IS_SIGNAL.indication(SIGNAL_OK) generation
     •  Changes in subclause 186.2.2
              •  Add FEC:IS_SIGNAL.request(SIGNAL_OK) primitive
              •  Add new paragraph to state that the sublayer provides
                 signal status information to the client sublayer below
               using FEC:IS_SIGNAL.request(SIGNAL_OK) primitive.                                                                                                                       Table 186-y FEC:IS_SIGNAL.request(SIGNAL_OK) generation
              •   Define the SIGNAL_OK parameter based on these
                tables shown here.
              •   Update related text appropriately.





                                                                                                                                                     11




-

## Page 12

Map SIGNAL_OK parameters to MNT bits (proposed
   changes)
     •  Map the FEC:IS_SIGNAL.request(SIGNAL_OK) parameters
              •   Subclause 186.2.3.5.11 Client status (CSTAT), add a new rule that states:
         The client status information may also be used to convey the RTS signal as part of autonomous path
             startup (Annex 178B). The MNT<2:0> bits are set according to Table 186-y and placed in
         CSTAT<1:3>.
     •  Map the FEC:IS_SIGNAL.indication(SIGNAL_OK) parameters
              •   Subclause 186.2.4.7.6 Client status (CSTAT), add a new rule that states:
         The client status information may also be used to convey the RTS signal as part of autonomous path
             startup (Annex 178B). The FEC:IS_SIGNAL.indication(SIGNAL_OK) parameter is set according
             to Table 186-y by extracting the MNT bits found in CSTAT<1:3>.





                                                                                                                                            12




-

## Page 13

New subclause (proposed changes)

     •  Add a new subclause in Cl187 as follows:


    187.x.x Autonomous path startup (APSU) functions
   APSU functions are supported by the 800GBASE-ER1 FEC sublayer (see
    186.2).





                                                                                                                                            13




-

## Page 14

Thanks !





                                                                                                                                            14




-
