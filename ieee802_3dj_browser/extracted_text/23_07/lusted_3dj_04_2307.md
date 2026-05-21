# 200G/lane AUI BER Targets inside Type 1 and Type 2 PHYs

## Page 1

200G/lane AUI BER Targets
inside Type 1 and Type 2 PHYs


       Kent Lusted, Intel Corporation, Electrical Track Chair
           Mark Nowell, Cisco, Optical Track Chair





                                                     IEEE P802.3dj Task Force, July 2023                                                       1

## Page 2

Introduction


   •  In May 2023, the 3dj Task Force
   adopted a DER_0 value of 2.67E-5
    for the high-loss AUIs within a PHY

   •  The medium-loss AUI BER allocation
   was left unresolved. This
    presentation looks at the options

   •  AUIs are optional instantiations

   •  Note: “BER” is loosely used in this
    contribution to represent “random
   BER” and recognize there is much                         https://www.ieee802.org/3/dj/public/23_05/motions_3cwdfdj_2305.pdf
    discussion on the topic



                                                               IEEE P802.3dj Task Force, July 2023                                                    2

## Page 3

Link Diagram Reference


                        Type 1                                                                  PMA  PMD                                    PMD  PMA



                        Type 2                                                               PMA    FEC_I  PMA  PMD                    PMD  PMA    FEC_I  PMA


                    AUIC2C              AUIC2M                                                AUIC2M               AUIC2C
MAC  PCS               IC           Module             Module               IC            PCS  MAC


                                                            BERPMD
                   BERC2C             BERC2M                                              BERC2M              BERC2C

                            BERHOST                                BERModule-module                             BERHOST


                                                                  BERP2P

                                                              The model above was provided for illustrative purposes to enable discussion. No formal budget has been adopted.

                                                                  IEEE P802.3dj Task Force, July 2023                                                    3

## Page 4

Interoperability Goals

To maximize broad market potential, we want to be able to mix and
interoperate:
  • 800 GbE hosts with 100G/lane-based AUIs to 800 GbE hosts with
   200G/lane-based AUIs
        • and of course 100G/lane AUI to 100G/lane AUI or 200G/lane AUI to
      200G/lane AUI
  • Any 800 GbE host being able to support 200G/lane-based PMDs or
   100G/lane-based PMDs

This was the case for 200 GbE and 400 GbE which has been
implemented with hosts with 50G/lane-based AUIs or 100G/lane-based
AUIs.





                                                               IEEE P802.3dj Task Force, July 2023                                                    4

## Page 5

Current status


With the adoption of DER_0 value of 2.67E-5 for the total allocation for
higher-loss 200G/lane-based AUIs within a PHY, we have full
interoperability with 100G/lane-based AUI hosts





                                                               IEEE P802.3dj Task Force, July 2023                                                    5

## Page 6

Interoperability Examples - 800G-DR4



                    High Loss                                                                                                High Loss
                                                    800G DR4                  800GAUI-4                                                                                          800GAUI-4
MAC  PCS                Module                        Module                 PCS  MAC

               DER_0 = 2.67E-5                                                      DER_0 = 2.67E-5

                            BERHOST                                BERModule-module                             BERHOST

                                                              BERP2P = 2.8E-4



                    High Loss
                                                    800G DR4                        800GAUI-8                  800GAUI-4
MAC  PCS                Module                        Module                 PCS  MAC
               DER_0 = 2.67E-5                                                      DER_0 = 2.67E-5

                            BERHOST                                BERModule-module                             BERHOST

                                                             BERP2P = 2.8E-4


                                                                   IEEE P802.3dj Task Force, July 2023                                                    6

## Page 7

FEC Bypass


 ●Per the straw poll in May
   2023, there is considerable
    interest in working towards
   a FEC bypass mode to
   support low-latency
   solutions
 ●Definition and specification
   of medium-loss AUIs also
   needs to consider this goal

                                                                                              https://www.ieee802.org/3/dj/public/23_05/motions_3cwdfdj_2305.pdf





                                                               IEEE P802.3dj Task Force, July 2023                                                    7

## Page 8

How about a Medium Loss 200G-based AUI?


  •  Potentially consistent with a co-packaged (CPO) or near-packaged
   optics (NPO) implementation
        •  Potential for reduced power host serdes
        •  Potential for reduced power module DSP (relaxed equalization)

  •  Definition of a medium loss 200G-based AUI, however, can not
   change the target DER_0 without creating a matrix of
   interoperability issues that would have to be worked through in
   detail





                                                               IEEE P802.3dj Task Force, July 2023                                                    8

## Page 9

Medium Loss AUI Considerations



                    High Loss                                                                       Med Loss
                                                    800G DR4                  800GAUI-4                                                                                          800GAUI-4
MAC  PCS                Module                        Module                 PCS  MAC

               DER_0 = 2.67E-5                                                      DER_0 = ?

                            BERHOST                                BERModule-module                             BERHOST


                                                              BERP2P = 2.8E-4



   ●Ensure interoperability with hosts implemented with 200G/lane high loss AUI
   ●Ensure interoperability with hosts implemented with 100G/lane AUIs (e.g.
      800G-AUI8)
   ●Impact to module/DSP design targets - one spec/solution independent of AUI
  ●FEC bypass mode
                                                                   IEEE P802.3dj Task Force, July 2023                                                    9

## Page 10

Keep it simple


As shown in nicholl_3dj_01_2307, maintaining a consistent AUI BER
target across 100G/lane and 200G/lane generations greatly simplifies
the goals of interoperability and reduces product implementation
variants and maximizes broad market potential





                                                               IEEE P802.3dj Task Force, July 2023                                                   10

## Page 11

Summary


Spanning generations of electrical interfaces and PMDs is important for:
 ●Maximizing broad market potential
 ●Simplifying interoperability
 ●Reducing product implementation variants

A different AUI BER target for med-loss 200G/lane AUIs has a lot of disadvantages
and complications. Is it worth it?

Furthermore, it is unclear of the value in defining a medium-loss AUI?
 ●If we do, we should align medium-loss 200G/lane AUI BER target to the
    established high-loss 200G/lane AUI BER target

Straw polls on these topics are planned

We must determine the BERHOST and BERMODULE now so both optics
and electrical move forward!

                                                               IEEE P802.3dj Task Force, July 2023                                                   11

## Page 12

Thanks!





                                                                                                                                    12

## Page 13

CPO/NPO & Medium Loss AUI




                               High Loss C2M
                               800GAUI-4                               Host ASIC: MAC, PCS, RS(544,514) FEC
    Front                                                                               AUI: 106.25 Gb/s
    panel                                                                     Module: CDR, Inner code BCH FEC, extender (optional)
Pluggable


                                                                         Option 1: BCH in Optics               Option 2: BCH in ASIC
                                                                         Host ASIC: MAC, PCS, RS(544,514) FEC  Host ASIC: MAC, PCS, RS(544,514)
   NPO                                                                      AUI: 106.25 Gb/s                       FEC, Inner code BCH FEC
                                                                     Module: CDR, Inner code BCH FEC,      AUI: ~113 Gb/s
                                                                           extender (optional)                  Module: CDR
                   Med Loss C2M
                          800GAUI-4


    CPO                                                                Host ASIC: MAC, PCS, RS(544,514) FEC, Inner code BCH FEC
                                                                               AUI: ~113 Gb/s
                                                                     Module: CDR

       ●  Interop required between all implementations
       ●  Does Medium Loss AUI need to be defined at two data rates?

                                                                         IEEE P802.3dj Task Force, July 2023                                                   13
