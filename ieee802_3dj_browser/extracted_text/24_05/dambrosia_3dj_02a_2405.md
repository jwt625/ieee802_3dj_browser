# Revisiting Nomenclature - 200GBASE-FR1

## Page 1

Revisiting Nomenclature - 200GBASE-FR1
(Support of Comment #311)

IEEE P802.3dj Task Force
IEEE 802.3 May 2024 Session



 John D’Ambrosia,
 Futurewei, U.S. Subsidiary of Huawei

 Gary Nicholl, Cisco

 Matt Brown, Alphawave Semi

## Page 2

Supporters

  John Johnson, Broadcom
  Kent Lusted, Intel
  Guangcan Mi, Huawei
  Xiang He, Huawei





May 2024         IEEE 802.3 May 2024 Session - IEEE P802.3dj Task Force                                                 Page 2

## Page 3

Introduction

  Comment #XXX
    With the adoption of the objective to do 500m over 4 WDM lanes on a
    single mode fiber and its nomenclature 800GBASE-FR4-500, "FR" is no
    longer limited to just represent 2km (e.g. FR-500). This introduces an
    inconsistency for 200GBASE-FR1 and 200GBASE-DR1 (DR1 is not FR1-
    500).  In addition, when looking at 2km for 1,2,4,8 fibers- a confusing
    "family" of PHYs emerges (200GBASE-FR1, 400GBASE-DR2-2, 800GBASE-
    DR4-2, and 1.6TBASE-DR8-2)

    Proposed Remedy: Rename 200GBASE-FR1 to 200GBASE-DR1-2





May 2024         IEEE 802.3 May 2024 Session - IEEE P802.3dj Task Force                                                 Page 3

## Page 4

Historical Overview
   14 April 2022 - Initial Proposal -
    https://www.ieee802.org/3/df/public/adhoc/optics/0422_OPTX/lusted_3df_optx_01_220414.pdf
     – Summary of 500m / 2km SMF objectives (Page 3 of noted proposal above, shown next slide)
     – “Quandry” discussed @ 14 Apr 2022 Optical Ad Hoc
             For some people, “DR” means 500m. For others, “DR” means parallel fiber solutions
             For some people, “FR” means 2km. For others, “FR” means duplex solutions
      –  Straw Poll #1 I would support the proposed nomenclature for parallel 500m and duplex 2km SMF listed on
         lusted_3df_optx_01_220414, slide 8
          Results: Y: 64 N: 0
      –  Straw Poll #2 For the 2km parallel SMF nomenclature, I would support the direction of: A. use “DR”, such as
       shown in Example A listed on lusted_3df_optx_01_220414, slide 11 B. use “FR”, such as shown in Example B
           listed on lusted_3df_optx_01_220414, slide 11
          Results: A: 44 B: 12
      –  Straw Poll #3 For the length (“LEN”) representation for the “DR” PMDs shown on lusted_3df_optx_01_220414,
           slide 11, I prefer the format: A. units in meters, e.g. “2000” B. units in km, e.g. “2” C. units in km plus showing
           units, e.g. “2km”
          Results: A: 5 B: 36 C: 22
  •  28 April 2022 - Follow-up Proposal –
    https://www.ieee802.org/3/df/public/adhoc/optics/0422_OPTX/lusted_3df_optx_01a_220428.pdf
      –  Straw Poll #1 •I would support the proposed nomenclature for the 500m and 2km SMF solutions listed on
         lusted_3df_optx_01_220428, slide 3
          Results: Y: 41 N: 8



May 2024         IEEE 802.3 May 2024 Session - IEEE P802.3dj Task Force                                                 Page 4

## Page 5

Influence of Objectives on Nomenclature ?




                                                        At the time of TF decision – there
                                              was no 800GBASE-FR4-500





https://www.ieee802.org/3/df/public/adhoc/optics/0422_OPTX/lusted_3df_
optx_01_220414.pdf

    May 2024         IEEE 802.3 May 2024 Session - IEEE P802.3dj Task Force                                                 Page 5

## Page 6

Consideration with Updated [200Gb/s based] Objectives



  Ethernet                                                 SMF               SMF              SMF             SMF             SMF                 AUI          Backplane        Cu Cable   Rate                                                         500m                2km                10km              20km              40km

             200GAUI-1
200 Gb/s       C2C      200GBASE-KR1    200GBASE-CR1      200GBASE-DR1        200GBASE-FR1
             C2M

             400GAUI-2400 Gb/s              C2C      400GBASE-KR2    400GBASE-CR2      400GBASE-DR2       400GBASE-DR2-2
             C2M

             800GAUI-4                                                        1.800GBASE-DR4         1. 800GBASE-DR4-2              C2C      800GBASE-KR4    800GBASE-CR4                                              800GBASE-LR4                                                         2.800GBASE-FR4-500    2. 800GBASE-FR4             C2M

800 Gb/s

                                                                                                   800GBASE-LR1     800GBASE-ER1-20     800GBASE-ER1



             1.6TAUI-8
1.6 Tb/s        C2C       1.6TBASE-KR8    1.6TBASE-CR8       1.6TBASE-DR8        1.6TBASE-DR8-2
             C2M


     800GBASE-FR4-500 added @ Nov 2023 Plenary



       May 2024         IEEE 802.3 May 2024 Session - IEEE P802.3dj Task Force                                                 Page 6

## Page 7

Review of IEEE P802.3dj D1.0 (Just some examples)

   Clause 182 Title –
     182. Physical Medium Dependent (PMD) sublayer and medium, type 200GBASE-FR1, 400GBASE-DR2-2, 800GBASE-
    DR4-2, and 1.6TBASE-DR8-2





May 2024         IEEE 802.3 May 2024 Session - IEEE P802.3dj Task Force                                                 Page 7

## Page 8

Summary

  Adding a “Reach” suffix in nomenclature is now common
   – DRx and DRx-2
   – FR4 and FR4-500
  With the adoption of 800GBASE -FR4-500 the originally
  adopted nomenclature for the 500m/2km objectives is
  not consistent
  IEEE P802.3dj D1.0 aligns 200GBASE-FR1 with the “-DR”
  family – not the “FR” family.

  Recommendation - Rename 200GBASE-FR1 to
  200GBASE-DR1-2




May 2024         IEEE 802.3 May 2024 Session - IEEE P802.3dj Task Force                                                 Page 8

## Page 9

Summary of Relevant Observations

       •  While discussing nomenclature and seeking support for this presentation, an
      interesting thread emerged between individuals going beyond the original
     comment, but still relevant.
           • 8 parallel fibers, each 2km, means a module implementation can support
                      • 1x1.6TBASE-DR8-2,
                      • 2x800GBASE-DR4-2,
                      • 4x400GBASE-DR2-2,
                      •  or 8x200GBASE-FR1
           •  Specifications between DRn-2 and FR1 are different, and the implementation
        needs to consider this pending what mode it is supporting
       • We are writing a standard that should be implementation independent – we
     need to figure out the minimal amount of additional text necessary to address
       this [and other?] scenarios
       •  There may be aspects to the standard where additional text may be helpful, but
      implementation is beyond the scope the standard




    May 2024         IEEE 802.3 May 2024 Session - IEEE P802.3dj Task Force                                                 Page 9
