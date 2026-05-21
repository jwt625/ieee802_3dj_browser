# AUI Types vs. FEC Partitioning (Update)

## Page 1

802.3bj FEC Overview and Status
AUI Types vs. FEC Partitioning
     DRAFT



            IEEE P802.3dj  Atlanta
                March  2023

              Mark Gustlin – Cisco
John D’Ambrosia – Futurewei/U.S. Subsidiary of Huawei
                Kent Lusted – Intel
                Matt Brown – Huawei
              Mark Nowell – Cisco
               Gary Nicholl - Cisco

## Page 2

Introduction



 • We are developing a standard that seeks to enable as many implementations as possible
      • Some instantiations of AUI’s may require FEC partitioning
      •  Target PHYs or PMDs may necessitate different FEC codes or partitioning

 • Review of adopted logic architecture and its ability to support these various implementations





     Page 2

## Page 3

Recap – 400GbE Architecture at 100G/Lane

                               MAC Link
                                           Single RS544 FEC spanning the link (Type 1 PHY/FEC)

  M   P   P                 P                  P  P         P  P                 P                    P   P  M                         AUI(1)                      AUI(2)           PMD                  AUI(3)                     AUI(4)   A   C  M             M               M M       M M              M               M  C   A
   C   S   A                 A                  A D         D A                 A                    A   S   C
                         1e-5                     1e-5                  2.4e-4                  1e-5                     1e-5


    Includes                                                                                       Includes
RS(544,514,10)                                                                          RS(544,514,10)


   •  AUI’s absorb small portion of FEC budget (no high BER AUIs)
   •  Assumes random errors for optical PMD
   •  See Pete Anslow’s analysis for end-to-end BER/FLR (see opsasnick_3df_logic_220630a.pdf for summary
       of references)

## Page 4

New considerations for 800 GbE

                                   MAC Link
                                                             Single RS544 FEC spanning the link


  M   P   P                P                P   F  P  P      P  P  F  P                P                P   P  M                           AUI(1)                         AUI(2)               PMD                        AUI(3)                       AUI(4)  A   C  M             M             M   E M M     M M  E M            M            M  C   A
  C   S   A                A                A   C A D     D A  C  A                A                A   S   C



   Includes                                    Possible use of Inner FEC code                                 Includes
RS(544,514,10)                                    Concatenation                                   RS(544,514,10)
                                                      (several candidates)
  •  Two different 200 Gb/s based AUI loss ranges
  •   Consideration of a concatenated FEC to support some optical PMDs
  •  Use of extender sublayers might be required to reset (segment) FEC due to increased utilization of FEC budget for AUI
  •  Usage of DFE/MLSE will increase error correlation (burstiness)
  •   Potential Symbol muxing for 200Gb/s AUI’s needs to co-exist with bit-muxed 100Gb/s AUI’s
  •   Successful P802.3dj adoption will need to consider all the above

  •  BER is used as a convenience in the rest of this presentation, but what really matters is FLR and properly accounting
      for burst errors

## Page 5

Adopted Logic Architecture for Reference





 FEC for 200G/lane AUIs
 already adopted (RS(544))

## Page 6

Only Medium BER AUIs – No Inner FEC example

                                   MAC Link
                                                    Single RS544 FEC spanning the link (Type 1 PHY/FEC)

  M   P   P                 P               P   P                 P  P                P               P   P  M                           AUI(1)                         AUI(2)               PMD                        AUI(3)                       AUI(4)  A   C  M              M            M  M             M M            M            M  C   A
  C   S   A                 A               A  D               D  A                A               A   S   C
                  Medium BER             Medium BER                                   Medium BER            Medium BER
                         ~1e-5                      ~1e-5                                                 ~1e-5                     ~1e-5

   Includes                                   In this example, no inner FEC code                               Includes
RS(544,514,10)                                                                                      RS(544,514,10)


  •  Type 1 PHY/FEC with 2 AUIs on each side
  •  No MII Extenders on either side
  •   Current assumption: Each AUI maintains a BER of ~1e-5, but may have worst case burst errors, needs more analysis
  •  The combination of the AUI and PMD link BERs must be analyzed, tradeoffs must be made
  •  Lowest latency option of the possible AUI configurations
  •  Assuming 200G AUIs; this also works for 100G AUIs

## Page 7

Only Medium BER AUIs – With possible Inner FEC example

                                   MAC Link
                                                    Single RS544 FEC spanning the link (type 2 PHY/FEC)

  M   P   P                 P               P        P      P       P                P               P   P  M                           AUI(1)                         AUI(2)               PMD                        AUI(3)                       AUI(4)  A   C  M              M            M      M     M     M            M            M  C   A
  C   S   A                 A               A       D     D       A                A               A   S   C                                                                                                                   FEC_I  PMA_I                         PMA_I FEC_I      Medium BER            Medium BER                  Medium BER             Medium BER
                         ~1e-5                      ~1e-5                                                 ~1e-5                     ~1e-5

   Includes                                   Possible use of Inner FEC code                                 Includes
RS(544,514,10)                                    Concatenation                                   RS(544,514,10)
                                                      (several candidates)

  •  Type 2 PHY/FEC with 2 AUIs on each sides
  •  No MII extenders on either side
  •   Current assumption: Each AIU must maintain a BER of ~1e-5 , but may have worst case burst errors
  •  The combination of the AUI and PMD link BERs must be analyzed, tradeoffs must be made
  •  Lowest latency option of the possible AUI configurations (but inner FEC add latency)
  •  Assuming 200G AUIs; this also works for 100G AUIs

## Page 8

One High BER AUI

                                   MAC Link              RS544 FEC segment 1 (MII extender)                                 RS544 FEC segment 2 (type 2 PHY/FEC)


  M   X   P                         P   X   P        P       P       P                P               P   P  M                                     AUI(1)                            PMD                        AUI(2)                       AUI(3)  A   S  M                    M   S  C      M     M     M             M            M  C   A
  C       A                         A      S       D      D       A                A               A   S   C                                                                                                                  FEC_IFEC_I  PMA_IPMA_I                          PMA_IPMA_I FEC_I      Medium BER             Medium BER                                High BER
                                 ~1e-4                                                                   ~1e-5                      ~1e-5

   Includes                                    Possible use of Inner FEC code                                Includes
RS(544,514,10)                                    Concatenation                                   RS(544,514,10)
                                                       (several candidates)


  •  Type 2 PHY/FEC with no AUIs on left side and 2 AUIs on right side
  •  MII Extender with 1 high-BER AUI on left side
  •  Current assumption: High BER AUIs targeting ~1e-4 require XS
        •   Isolates errors from the high BER AUI
  •   Higher latency option due to XS across the AUI(1) (does not consider FEC inner code decision)

## Page 9

Two High BER AUIs

                                  MAC Link
                 RS544 FEC segment 1 (MII Extender)         RS544 FEC segment 2 (Type 2 PHY/FEC)     RS544 FEC segment 3 (MII Extender)


  M   X   P                         P   X   P        P       P       P   X   P                         P   X  M                                     AUI(1)                            PMD                                               AUI(2)   A   S  M                    M   S  C      M     M      C   S  M                    M   S   A
  C       A                         A      S       D      D       S       A                         A      C                                                                                                                   FEC_I  PMA_I                          PMA_I FEC_I                                 High BER                                                                                        High BER
                                  ~1e-4                                                                                          ~1e-4

    Includes                                    Possible use of Inner FEC code                                Includes
RS(544,514,10)                                    Concatenation                                   RS(544,514,10)
                                                       (several candidates)

   •  Type 2 PHY/FEC with no AUIs on either side
   •  MII Extender on both sides with one high-BER AUI each
   •  Current assumption: High BER AUIs targeting ~1e-4 require XS
         •   Isolates errors from the high BER AUI
              •  PMD can’t take advantage of this, must support worst case
         •  Two extenders in this example
   •   Input BER to PMD portion of the link ~0
   •   Highest latency option due to XS across the AUI(1) and AUI(2) (does not consider FEC inner code decision)

## Page 10

Two High BER AUIs on one side

                                  MAC Link                    RS544 FEC segment 1 (MII Extender)                           RS544 FEC segment 2 (Type 2 PHY/FEC)


  M   X   P            P             P   X   P        P       P       P                P                P   P  M                       AUI(1)               AUI(2)                        PMD                        AUI(3)                       AUI(4)  A   S  M         M          M   S  C      M     M     M            M            M  C   A
  C       A            A             A      S       D      D       A                A                A   S   C                                                                                                                  FEC_I  PMA_I                          PMA_I FEC_I      Medium BER             Medium BER                    High BER            High BER
                     ~1e-4              ~1e-4                                                             ~1e-5                      ~1e-5

   Includes                                    Possible use of Inner FEC code                                Includes
RS(544,514,10)                                    Concatenation                                   RS(544,514,10)
                                                       (several candidates)


   •  Type 2 PHY/FEC with no AUIs on left side and 2 AUIs on right side
   •   MII Extender with 2 high BER AUIs on left side
   •   Current assumption: High BER AUIs targeting ~1e-4 require XS
         •   Isolates errors from the high BER AUI
         •  One extender in this example (covering two high BER AUIs)
   •   Higher latency option (does not consider FEC inner code decision)

## Page 11

Summary


 • The presentation looks at how the FEC partitioning is impacted by the AUI assumptions
     • How the FEC is segmented is dependent on the AUI type (medium or high BER)
 •  List of assumptions/Rules:
     • Medium BER AUIs don’t require XS
           • Targeting ~1e-5 BER
     • High BER AUIs must use and XS (extender) sublayer
           • Targeting ~1e-4 BER
           • Is this the right direction?
     • XS can cover up to two high BER AUIs (on one side of the link)
     • Detailed BER/FLR analysis is required to partition BER/FLR across the link

 • Any FEC baseline proposal should include a BER/FLR partitioning analysis





     Page 11
