# Logic Track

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

Clause 175





June 2024                                                       IEEE P802.3dj Task Force                                                                3

## Page 4

Clause 177, Inner FEC Sync
 Comment # 505





June 2024                                                       IEEE P802.3dj Task Force                                                                4

## Page 5

Change Figure 177-8 as follows:
 Clause 177, Inner FEC Sync                             all_synced*!fs_lock
 Comment # 505




Change the definition of variable “all_synced” in 177.6.2.1
as follows:



all_synced
     A Boolean variable that is set to true when sync_flow<x> is true for
           all eight flows AND inner FEC flow 0 is identified, and is set to
          false when sync_flow<x> is false for any x.





June 2024                                                       IEEE P802.3dj Task Force                                                                5
