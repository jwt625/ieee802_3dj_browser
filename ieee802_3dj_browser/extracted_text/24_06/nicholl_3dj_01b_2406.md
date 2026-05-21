# Update

## Page 1

802.3dj D1.0
        Comment Resolution
              Logic Track




     Gary Nicholl (Cisco), 802.3dj Chair, Architecture and Logic Track





June 2024                                                       IEEE P802.3dj Task Force                                                                1

## Page 2

Introduction


    ●  This slide package was assembled by the 802.3dj editorial team to provide
      background and detailed resolutions to aid in comment resolution.





June 2024                                                       IEEE P802.3dj Task Force                                                                2

## Page 3

Clause 177, Inner FEC Sync
 Comment # 505





June 2024                                                       IEEE P802.3dj Task Force                                                                3

## Page 4

Change Figure 177-8 as follows:
 Clause 177, Inner FEC Sync                             all_synced*!fs_lock
 Comment # 505




Change the definition of variable “all_synced” in 177.6.2.1
as follows:



all_synced
     A Boolean variable that is set to true when sync_flow<x> is true for
           all eight flows AND inner FEC flow 0 is identified, and is set to
          false when sync_flow<x> is false for any x.





June 2024                                                       IEEE P802.3dj Task Force                                                                4

## Page 5

Clause 73, Priority Table
                                                     802.3df-2024
 Comment #149                                            (includes additions from 802.3ck)

            802.3-2022





June 2024                                                       IEEE P802.3dj Task Force                                                                5

## Page 6

Clause 73, Priority Table
 Comment #149

            802.3dj D1.0



                                                Add “highest priority” here.





June 2024                                                       IEEE P802.3dj Task Force                                                                6

## Page 7

Clause 177, State Diagram Conventions
 Comment #492





June 2024                                                       IEEE P802.3dj Task Force                                                                7

## Page 8

Clause 177, State Diagram Conventions
 Comment #492





June 2024                                                       IEEE P802.3dj Task Force                                                                8

## Page 9

Clause 177, State Diagram Conventions
 Comment #492





June 2024                                                       IEEE P802.3dj Task Force                                                                9

## Page 10

Clause 176 (SM-PMA), 200GbE/400GbE deskew
 Comment #368





                                                                        Comment #368 points out that Motion #10 was not correctly implemented in D1.0.

                                                                                                          Specifically deskew (alignment) was specified to 20-bit (RS symbol pair) boundaries as
                                                                                                      called out in the original baseline presentation (he_3dj_02a_2307) and not to codeword
                                                                                          boundaries as called out in Motion #10.

                                                                   A consensus presentation was put together to address this topic, clarify the intent of Motion
                                                                                #10 and propose a couple of options:

                                                                                               https://www.ieee802.org/3/dj/public/24_06/shrikhande_3dj_01_2406.pdf





June 2024                                                       IEEE P802.3dj Task Force                                                               10
