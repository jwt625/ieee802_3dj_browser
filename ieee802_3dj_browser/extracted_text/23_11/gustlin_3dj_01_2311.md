# Missing pieces of the logic baseline

## Page 1

802.3bj FEC Overview and Status
Missing pieces of the 802.3dj logic baseline
         DRAFT


                IEEE P802.3dj Plenary Meeting
                   Hawaii   November   2023

                      Mark Gustlin – Cisco
                         Arthur Marris - Cadence
                       Gary Nicholl - Cisco
                       Matt Brown - Alphawave

## Page 2

Holes as Pointed out in Matt’s Presentation from September 2023

 This presentation will address Clause 4, 4A, 31B, 90 and 90A logic holes:





                 From: https://www.ieee802.org/3/dj/public/23_09/brown_3dj_01_2309.pdf

     Page 2

## Page 3

Holes as Pointed out in Matt’s Presentation from September 2023

And also Clause 118, 170 and 171 logic holes:





                 From: https://www.ieee802.org/3/dj/public/23_09/brown_3dj_01_2309.pdf





     Page 3

## Page 4

Clause 4 – existing 802.3df for 800G





     Page 4

## Page 5

Clause 4 and Annex 4A

• Change “Table 4–2—MAC parameters” column heading from:
   “2.5 Gb/s, 5 Gb/s, 25 Gb/s, 40 Gb/s, 50 Gb/s, 100 Gb/s, 200 Gb/s, 400 Gb/s, and 800 Gb/s”
•  to:
   “2.5 Gb/s, 5 Gb/s, 25 Gb/s, 40 Gb/s, 50 Gb/s, 100 Gb/s, 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s”

• Change Note 7 in 4.4.2 and Note 4 in 4A.4.2 to read:
   “For 40 Gb/s, 50 Gb/s, 100 Gb/s, 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s operation, the received
   interpacket gap (the spacing between two packets, from the last bit of the FCS field of the first packet
    to the first bit of the Preamble of the second packet) can have a minimum value of 8 BT (bit times), as
   measured at the XLGMII, 50GMII, CGMII, 200GMII, 400GMII, 800GMII, or 1.6TMII receive signals at
   the DTE due to clock tolerance and lane alignment requirements.”





     Page 5

## Page 6

Annex 31B – existing 802.3df for 800G





     Page 6

## Page 7

Annex 31B


• For 1.6T double the 800G numbers:

   31B.3.7 Timing considerations for PAUSE operation
    Insert the following paragraph into 31B.3.7 after the “At operating speeds of 800 Gb/s, …”) paragraph:
   At operating speeds of 1.6 Tb/s, a station shall not begin to transmit a (new) frame more than 3620
   pause_quanta after the reception of a valid PAUSE frame that contains a non-zero value of pause_time, as
   measured at the MDI
    Insert the following calculation for 1.6 Tb/s operation into 31B.3.7 after the 800 Gb/s calculation listed with
    the last paragraph (“The PAUSE response time …”):
    1.6 Tb/s – max_overrun = 231680 + frame_length.

• Add PICS item *MIIq in 31B.4.3 Major capabilities/options
• Add PICS item TIM18 in 31B.4.6 PAUSE command MAC timing considerations




     Page 7

## Page 8

Clause 90 – existing 802.3df for 800G





     Page 8

## Page 9

Annex 90A – existing 802.3df for 800G





  Page 9

## Page 10

Clause 90 and Annex 90A

• Change the second paragraph of 90.1 as follows:
• The TSSI is defined for the full-duplex mode of operation only. It supports MAC operation at various data rates.
  The MII (Clause22), GMII (Clause35), XGMII (Clause 46), 25GMII (Clause 106), XLGMII (Clause 81), CGMII
  (Clause 81), 50GMII (Clause132), 200GMII (Clause117), 400GMII (Clause117), 800GMII (Clause170), and
  1.6TMII (Clause170) specifications are all compatible with the generic Reconciliation Sublayer (gRS) defined in
  90.5.

• Add line at end of “Table 90A–1—Magnitude of potential timestamp accuracy impairments” for 1.6T
  using appropriate scaling from 800G values:


   Ethernet rate    Mismatched data       Idle insertion /    Alignment marker/   PCS lane
                   delay measurement   removal        codeword marker     distribution /
                    point                                     insertion / removal   merging
   1.6T           0.005               0.04            2.56             N/A





     Page 10

## Page 11

Clause 118

• Update clause 118 to include support for 200G/lane AUIs and corresponding symbol-muxing PMAs
• Add in the new AUIs to section 118.1.3, below are some of the specific items to change/add:
     • 200GAUI-1 chip-to-chip (Annex 120F)
     • 200GAUI-1 module (Annex 120G)

     • 400GAUI-2 chip-to-chip (Annex 120F)
     • 400GAUI-2 module (Annex 120G)

• Update Table 118-a (802.3cw), add 200GAUI-1 C2M, 200GAUI-1 C2C, new PMA
• Update Table 118-b (802.3cw), add 400GAUI-2 C2M, 400GAUI-2 C2C, new PMA
• Mark existing Clause 120 PMA as optional in the above tables since they are not used with the new AUIs
• May need some text (e.g., table footnote) to tie the new AUIs to the new PMAs





     Page 11

## Page 12

Clause 118 cont

• Add in a reference to the symbol muxing PMA (clause TBD, placeholder 302)
     •  Use editorial license to add appropriate description and references





     Page 12

## Page 13

Clause 170

• Add 1.6Tb/s to clause 170 (MII)
     •  In addition to the existing 800 Gb/s rate
• The 1.6TMII has the following
  characteristics:
     •  a) It supports a speed of 1.6 Tb/s.
     •  b) Data and delimiters are synchronous to a clock
       reference.
     •  c) It provides independent 64-bit wide transmit and
       receive data paths.
     •  d) It supports full duplex operation only.


• Make other changes as necessary
     •  Update Figure 170-1 to add the 1.6T stack (similar to
       Figure 117-1)
     •  Delay constraints are on the next page





     Page 13

## Page 14

Clause 170 delay constraints

•  Existing 800G delay constraints:





• Proposed 1.6T delay constraints (a doubling of the bit times from 800G):

          Sublayer         Maximum (bit time) Maximum         Maximum (ns)
                                                 (pause_quanta)
           1.6 Tb/s MAC, RS,         393 216              768                245.76
          and MAC Control





     Page 14

## Page 15

Clause 171

• Add 1.6Tb/s to clause 171 (XS)
     •  In addition to the existing 800 Gb/s rate
     • Add the 1.6T stack into figure 171-1
• The following is a list of the major functions
  of the 1.6TMII Extender:
      •  Simple signal mapping to the 1.6TMII
      •  The optional 1.6TMII Extender can be inserted between the
        Reconciliation Sublayer and the PHY to transparently extend the
       reach of the 1.6TMII
      •  Independent transmit and receive data paths
      •  Each 1.6TXS leverages all functions in the 1.6TBASE-R PCS (see
       Clause TBD, placeholder 301)
      •  Each 1.6TXS connects to a 1.6TAUI-n as shown in Figure 171–x

• Make other changes as necessary, including:
     •  Diagram equivalent to figure 171-2 (functional block
       diagram), 171-3 (layering); but for 1.6T
     •  Tables equivalent to tables 172-2, 172-3, 172-4, 172-5
       status and control variable mapping; but for 1.6T
     •  Service interface definitions, FEC degrade signaling etc.


     Page 15

## Page 16

Clause 171 cont

• Update Table 171-1, add 800GAUI-4 C2M, 800GAUI-4 C2C, new PMA
    • Mark existing Clause 173 PMAs as optional since they are not used with the new AUIs
    • May need some text (e.g., table footnote) to tie the new AUIs to the new PMAs.
• Add similar table for 1.6T





     Page 16

## Page 17

Thanks!
