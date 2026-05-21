# IEEE P802.3dj Package Status Update & Next Steps

## Page 1

IEEE P802.3dj Package Status
    Update & Next Steps

                             Kent Lusted, Intel
                               Liav Ben-Artsi, Marvell
                          Matt Brown, Alphawave Semi
                              Ali Ghiasi, Ghiasi Quantum / Marvell
                     Adam Healey, Broadcom
                               Mike Li, Intel
                             Rich Mellitz, Samtec
                          Adee Ran, Cisco
                                       1p0

## Page 2

Supporters and Contributions

Supporters
• Jim Weaver, Arista
• Rick Rabinovich, Keysight
• Jason Chan, Arista
• Howard Heck, Intel
• Tobey P.-R. Li, MediaTek





IEEE P802.3dj Task Force September 2023                                                                                                              2

## Page 3

Problem Statement

• Device packages are projected to consume a considerably larger portion
  of the die-to-die loss budget at 200 Gbps/lane
• There still is no consensus on the loss allocation for device packages after
  ~1.5 years of contributions, discussions, debates, etc.
• Two different (opposing) approaches:
   • Loss optimized: Concerns that a channel loss budget based on worst-case
     allocations for package losses overly constrains system design
       • E.g. https://www.ieee802.org/3/dj/public/23_0720/lim_3dj_02a_2307.pdf
   • Radix optimized: Concerns that low allocations for package loss overly constrain
    package design
       • E.g. https://www.ieee802.org/3/dj/public/23_07/benartsi_3dj_02_2307.pdf
• The lack of consensus on the package is holding up the baseline proposal
 development of electrical interfaces




IEEE P802.3dj Task Force September 2023                                                                                                              3

## Page 4

Proposed Path

• Define two classes of packages
   • Both the Class A “loss optimized” and Class B “radix optimized” approaches are
    supported
• Create two sets of transmitter and receiver specifications, one for each
 package class
   • TX Class A (common die model + Class A package)
   • TX Class B (common die model + Class B package)
   • RX Class A (common die model + Class A package)
   • RX Class B (common die model + Class B package)
   • Choose the reference package model that is applicable
• Package-to-Package (TP0-TP5) channel compliance using COM with a
  specific reference package on each end
• Apply to backplane PHYs, AUI C2C interfaces
   • Look at CR and C2M later


IEEE P802.3dj Task Force September 2023                                                                                                              4

## Page 5

Transmitter and Receiver Compliance Direction

• Define multiple reference package models differentiated at first order by a
 maximum insertion loss allocation e.g., ...

       Transmitter or receiver                  Maximum package IL allocation [1], dB
       Class A (e.g. “loss optimized”)              TBD = 6
       Class B (e.g. “radix optimized”)             TBD = 9
         [1] From TP0d to TP0 for transmitters and from TP5 to TP5d for receivers.
• All transmitters and receivers must meet Class B requirements. Some
 may meet Class A requirements.
• TX/RX compliance to Class A and/or Class B is demonstrated using
  existing compliance test methods with the reference package model that
  reflects the corresponding limit on insertion loss


                                                                      Note: values in magenta are placeholders, not a baseline proposal

IEEE P802.3dj Task Force September 2023                                                                                                              5

## Page 6

Some Future Work Items

• Test cases of different trace lengths for each package needs consideration
• A separate minimum package loss test case may also be included
• Package-to-package channel classification, if needed
• Parameters and values for Class A and Class B packages
• Consider package choices for CR and C2M interfaces





IEEE P802.3dj Task Force September 2023                                                                                                              6

## Page 7

Example KR Channel Matrix (IL <= 40 dB die-die)

                       Example compliance test requirements
                    Reference package models for COM        KR Channel lL
                                                                                      (ball-ball)                     Transmitter              Receiver                                                                                         Co-design of channel
                    Class A (6 dB)            Class A (6 dB)             28 dB            with targeted
                    Class A (6 dB)           Class B (9 dB)                              package and vice
                                                                25 dB                                                                                            versa                    Class B (9 dB)           Class A (6 dB)
                    Class B (9 dB)           Class B (9 dB)             22 dB

                    *C2C channel class loss will be adjusted after agreement on max bump-bump loss.

                           Example compatibility matrix
                                                              Receiver class                  KR Channel lL
                                    (ball-ball)                                                      Class A           Class B
                                     Class A          28, 25, 22 dB         25, 22 dB
               Transmitter class
                                     Class B            25, 22 dB           22 dB

                                                                     Note: values in magenta are placeholders, not a baseline proposal
IEEE P802.3dj Task Force September 2023                                                                                                              7

## Page 8

Summary

• To unblock progress towards baseline proposals on the electrical
  interfaces, we should go in the direction of:
   • Specifying two package classes
       • Each package class is optimized for a different approach
   • Creating two sets of transmitter and receiver specifications for backplane and AUI C2C,
    one for each package class
       • Choose the reference package model that is applicable
   • Channel compliance using COM with a specific reference package on each end
   • Apply to backplane PHYs, AUI C2C interfaces

• A straw poll and motion was requested





IEEE P802.3dj Task Force September 2023                                                                                                              8

## Page 9

BACKUP





IEEE P802.3dj Task Force September 2023                                                                                                              9

## Page 10

Reference: Proposed direction of CR TP0d-TP2/TP3





                                                       https://www.ieee802.org/3/dj/public/23_07/diminico_3dj_01b_2307.pdf


IEEE P802.3dj Task Force September 2023                                                                                                             10
