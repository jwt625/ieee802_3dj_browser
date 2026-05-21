# The Merits of Common AUI Application

## Page 1

The Merits of Common AUI Application


                     Ali Ghiasi – Ghiasi Quantum/Marvell
                    Henry Wong – Alphawave
                     David Cassan – Alphawave




                         IEEE 802.3dj Task Force
                           Plenary Meeting
                                   Berlin

                                July 10, 2023

## Page 2

Supporters

 Adee Ran – Cisco
  Pirooz Tooyserkani – Cisco
 Kent Lusted – Intel
  Rick Rabinovich –Keysight Technology
  Arash Farhoodfar – Marvell
 Mike Dudek – Marvell
 Tobey Li – MediaTek.





AUI, A. Ghiasi et. al.                                                                                                                               2                                                                        IEEE 802.3dj July 2023 Plenary

## Page 3

Overview

  Background medium loss and high loss AUI
     – Based on promise that medium loss have will have much simpler and lower power
     – Does the data support to define medium loss AUI?
 Need to engineer PCB-PKG to meet the max CR/KR loss ≤ 40 dB
     – Moderate AUI host-PKG engineering better than assuming worst-worst PCB-PKG combinations
 The benefit of common AUI with max bump-bump loss ≤32 dB
  Summary.





AUI, A. Ghiasi et. al.                                                                                                                               3                                                                        IEEE 802.3dj July 2023 Plenary

## Page 4

Background on Med and High Loss AUIs
During October session there was strong support to define Med and High Loss AUI considering
   splintering C2M application with assumption that there will significant power saving
   – https://www.ieee802.org/3/df/public/22_10/motions_3df_221004.pdf





 AUI, A. Ghiasi et. al.                                                   IEEE 802.3dj Task Force – July 2023                                                          4

## Page 5

Background on Med and High Loss AUIs, cont.

  During Nov. 2022 several contribution investigated various implementation of Med/High
     loss AUIs
     – Lusted explored higher loss AUI
               • https://www.ieee802.org/3/df/public/22_11/lusted_3df_02_2211.pdf
     – Lusted explored Med loss AUI
               • https://www.ieee802.org/3/df/public/22_11/lusted_3df_03a_2211.pdf
     – Ghiasi and et. al. bottom-up analysis of medium and high Loss AUIs
               • https://www.ieee802.org/3/dj/public/23_01/23_0116/ghiasi_3dj_02a_230116.pdf
     – li_3dj_01a_2303 COM analysis show that ~50% of medium loss AUIs fails with assumed less capable
        8 tap DFE equalizer
               • More capable equalizer 24 tap DFE +6x2 banks of FLT with 80 UI operates with margin on channel up to
            ~35 dB.





AUI, A. Ghiasi et. al.                                                   IEEE 802.3dj Task Force – July 2023                                                       5

## Page 6

AUI Medium/High Loss COM Analysis
li_3dj_01a_2303 COM analysis indicates
    – Med loss equalizer 8 DFE is inadequate ( optional FLT is 3 banks of 3 with 80 UI span is needed even for 22 dB AUIs)
    –  High loss equalizer 24 DFE + 6 banks of 3 DFEs with span of 80 UIs
    – Evan at DER of 5E-5 to support channel up to 22 dB require floating taps due to channel reflections
    –  High loss AUIs without MLSE pass all channels up to ~34 dB, but MLSE may be need for margin!





  AUI, A. Ghiasi et. al.                                                   IEEE 802.3dj Task Force – July 2023                                                       6

## Page 7

How to Partition and Split AUI Application
li_3dj_01a_2303 data indicate assumed type I equalizer is under-powered for medium loss AUI
lusted_3dj_01_2307 suggest categorizing AUI equalizer from mild to spicy
    –  For DSP implementation taps are implemented as FFE what drives the power is the span of the equalizer and is not
        clear that type I and II will have that different a power dissipation
    – Type III is with the addition of the MLSE with added power penalty that should be avoided even for high loss AUI due
        to module PD!





    AUI, A. Ghiasi et. al.                                                   IEEE 802.3dj Task Force – July 2023                                                       7

## Page 8

AUI Bottom-Up Analysis

Not allowed host PCB-PKG
   combinations are based on
   ghiasi_3dj_03_230116.xlsx
   bottom-Up Analysis by also
   including worst/nominal losses
    –  Updated spreadsheet increases
        connector loss and plug
       board/HCB to better align with
       Daminico_3dj_01_2307
    – A modest amount of PCB-PKG
        engineering allows meeting
      bump-bump loss ≤32 dB
    –  With CDR PKG loss accounting for
       ~ 2.5 dB
    –  Proposed common AUI
        application for all front pluggable
       TP0b-TP1a loss ≤29.5 dB
    –  The above recommendation
        exclude XSR+/NPO where the
        equalizer potentially can be lower                                                                                                                                               XSR+       power and simpler.                                                            Common AUI Application
   AUI, A. Ghiasi et. al.                                                   IEEE 802.3dj Task Force – July 2023                                                       8

## Page 9

Existing 12.8T OCP Designs
OCP reference design based on 32xQSFP-DD modules traces vary from ~1.9-9.5”
    –  Loss already managed by connecting middle port to ASIC far side lanes and furthest ports to nearest ASIC lanes
    –  To managed 200G max channel loss to ≤32 dB some degree of package-PCB trade off maybe required for some designs
    –  http://files.opencompute.org/oc/public.php?service=files&t=961a5462ded325f40d065a4f3b5eb637 .
                                                                                      Layer 9                           Layer 7





    AUI, A. Ghiasi et. al.                                                         IEEE 802.3dj Task Force                                                            9

## Page 10

Modest Engineering Package-PCB Losses
CR/KR applications require significant package-PCB engineering to meet ≤40 dB
   – Requiring a modest engineering of AUI channels for max bump-bump loss of ≤32 dB is not
       unreasonable!





                                                                                    These Combinations of
                                                                                       Host PCB-PKG not allowed





AUI, A. Ghiasi et. al.                                                   IEEE 802.3dj Task Force – July 2023                                                       10

## Page 11

Why Task Force Should Consider Defining a Common AUI?
  The premise of defining Medium and High loss C2M AUIs where:
     – The high loss AUI ~34-36 dB require 60+ taps equalizer with MLSE
               • KR/CR links require significant PCB-PKG engineering to meet ≤40 dB loss
               • A modest engineering where we are not assuming worst-worst pair combination allow limiting C2M
           max loss ≤32
               • With 33-36 dB channel removed the high loss equalizer become more like medium loss equalizer
     –  It was assumed medium loss AUI will have just 2-3x number of taps compared to 100G C2M AUI
               • On representative channel 8-12 taps equalizer is nonstarter
               •  Due to higher reflection the medium loss channel equalizer may require 60+ tap equalizer and
                potentially MLSE
 By limiting high loss channel to 32 dB and given reflective nature of medium loss channels
     the solution equalizer ends up to be similar
     – One can’t justify defining two incompatible C2M AUIs for just a modest power benefit at best
     –  It has been 9+ month since we started investigating two C2M AUI applications with hope of
          defining Med-power/loss and High-power/loss AUIs.


AUI, A. Ghiasi et. al.                                                   IEEE 802.3dj Task Force – July 2023                                                       11

## Page 12

AUI C2C Application Reference Model
 AUI C2C total loss for DJ will be changed from TP0-TP5 to bump-bump
     – Recommend to use TP0b for Tx bump
     – Recommend to use TP5b for Rx bump
     – C2C max bump-bump loss ≤ 32 dB at 53.125 GHz




                                                                       Bump – TP5b                                    Bump - TP0b




                                    Bump – TP5b                                                                      Bump-TP0b





AUI, A. Ghiasi et. al.                                                   IEEE 802.3dj Task Force – July 2023                                                       12

## Page 13

AUI C2M Application Reference Model
 AUI C2M total loss for DJ proposed to be from TP0b(bump) -TP1a
     – Recommend to use TP0b for Tx bump
     – Recommend to use TP5b for Rx bump
     – C2M max TP0b -TP1a (TP4a-TP5b) loss ≤ 29.5 dB at 53.125 GHz
     – Max host + package losses including two vias ≤ 24.5 dB (rounded up).


                                                                                      3 dB
                                  TP0b                                                                                       TP1a
                                                     24.5 dB includes 2 Vias


                                      TP5b                                       TP4a

                                                                               2.1 dB Excluding Via (with one via loss 2.9 dB)





AUI, A. Ghiasi et. al.                                                   IEEE 802.3dj Task Force – July 2023                                                       13

## Page 14

Summary


Proposed AUI C2C and C2M both have max bump-bump loss of 32 dB and will be based on common
   SerDes Technology
    – Normative loss specifications for C2C will be from TP0b(bump)-TP5b
    – Normative loss specifications for C2M will be from TP0b(bump)-TP1a (TP4a-TP5b)
The Task Force has done excellent job investigating the merits of medium and high loss C2M AUIs
    – However, the finding to date have not corroborated reducing complexity and power for medium loss AUI due
        to reflective nature of these channels
    – Without significant power saving and benefits the task force should not define two incompatible C2M AUIs
CR/KR links will require significant host-PKG engineering to meet bump-bump loss of ≤40 dB
    –  It is not unreasonable to ask a moderate amount of host-PKG engineering also for the AUIs instead of
       assuming worst-worst PCB-PKG combinations
    –  Limiting AUI C2M max bump-bump loss to 32 dB (informative) or 29.5 dB from TP0b-TP1a addresses
         originally envisioned high loss AUI application due to modest PKG-PCB engineering
    – Proposed common 32 dB AUI SerDes expect to be have similar complexity/power to what is need to support
       the task force medium loss AUI (~20-25 dB) channels.


AUI, A. Ghiasi et. al.                                                                                                                              14                                                                        IEEE 802.3dj July 2023 Plenary

## Page 15

Recommend Task Force Consider Adopting Following Items
                    Toward AUI Baseline

 FEC definition per ran_3dj_02_2305.pdf with DER0=2.67E-4 per PHY with division
    between C2C and C2M TBD per May-2023 motion
 Recommend the task force to adopt a single AUI C2C with a loss ≤ 32 dB with equalizer
    TBD
  Task force adopts single AUI C2M with bump-bump loss ≤ 32 dB (informative given that
    module and host are separable interfaces ) – we should at least decide on C2M bump-
    bump loss in Berlin
     – Option- I Follow 802.3ck architecture but with further optimization to follow
               • Task force adopts single AUI C2M with a TP0b(bump)-TP1a (TP4a-TP5b) loss ≤ 29.5 dB (assume 2.5 dB
           CDR package loss) with equalizer TBD
               • Recommend task force to adopt host PCB/PKG informative loss ≤24.5 dB
     – Option – II Defer host and module loss breakdown in Berlin
               • One further optimization is to allow trade-off HCB-CDR package losses to allow increasing host PCB/PKG
                loss from 24.5 dB by 1-1.5 dB.


AUI, A. Ghiasi et. al.                                                                                                                              15                                                                        IEEE 802.3dj July 2023 Plenary
