# AUI C2M Loss - Filling in the TBD

## Page 1

AUI C2M Loss - Filling in the
        TBD
Kent Lusted, Intel Corporation, IEEE P802.3dj Task Force Electrical
                          Track Chair





                                        IEEE P802.3dj Task Force, September 2024                                             1

## Page 2

Preface

• The AUI C2M ILdd value has been under study for a long, long,
 long time
• During D1.0 comment resolution, the CRG adopted many COM
 parameter values for AUI C2M analysis that set the reference
 receiver capability





                                                   IEEE P802.3dj Task Force, September 2024                                             2

## Page 3

AUI C2M In the Past

• In the not-so-distant past (3ck/3df), the AUI C2M ILdd number was
  relatively simple to specify
    • One host package class
    • Mostly PCB host routes
    • Explicit package and explicit
     host loss budgets
    • Module DSP had package





                                                   IEEE P802.3dj Task Force, September 2024                                             3

## Page 4

AUI C2M for 3dj

• Seems like AUI C2M is trickier to specify now
    • One host package class  Two host package classes (and a longer route
     of 45mm)
    • Mostly PCB host routes  High mix of PCB and in-box cables
    • Explicit package and explicit host loss budgets  Combined package and
     host loss budget
    • Module DSP had package  Mix of packaged and Package-less DSP in
    modules





                                                   IEEE P802.3dj Task Force, September 2024                                             4

## Page 5

Parameter Values in Recent Contributions


Contribution                  ILdd (die-die) Recommendation


kareti_3dj_elec_01a_2408       ~34 dB for PCB host
                            ~31 dB for cabled host

ghiasi_3dj_01_2407            30 dB
                            32 dB with extra care

noujeim_3dj_elec_01_240822    26 dB





                                                   IEEE P802.3dj Task Force, September 2024                                             5

## Page 6

General Agreement Points
                                                                      2.8 - 3.9 dB

                                                    2.8 - 3.8 dB





1.1 – 1.3 dB per inch
(Room Temp)



                                                               IEEE P802.3dj Task Force, September 2024                                             6

## Page 7

Current Disagreement Points
                                                          * Reach in inches?




* Class A and B Pkg?
* Pkg trace length?





                                                              IEEE P802.3dj Task Force, September 2024                                             7

## Page 8

Decision to Make

• Does the specification need to support the “full range” of host
 package losses with the “full range” of host PCB reaches?

• Contribution values
    • Host package losses: 2 dB (Class A, 8 mm) to 10 dB (Class B, 45 mm)
    • Host PCB reaches: 3, 5, 7, 9, 10 inches
          • Akinwale C2M contribution had [0.5, 13.0] inches





                                                   IEEE P802.3dj Task Force, September 2024                                             8

## Page 9

Direction Check

• Option #1: Any combination of package class & length with any
 host PCB length
    • Allow max loss package with max length PCB route
          • E.g. Class B 45mm Package (10 dB) + 10 inch trace (11-13 dB) = 21-23 dB host
          allocation
• Option #2: Constrained combinations of package class & length
 and host PCB length
    • E.g. Max loss package has reduced PCB route
    • E.g. Max PCB route has reduced package loss





                                                   IEEE P802.3dj Task Force, September 2024                                             9

## Page 10

Thanks!





                                                   IEEE P802.3dj Task Force, September 2024                                             10
