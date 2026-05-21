# Partitioning AUI C2M and C2C BERs

## Page 1

Partitioning AUI C2M and C2C BERs


                  Ali Ghiasi – Ghiasi Quantum/Marvell
                   David Cassan – Alphawave
                  Henry Wong – Alphawave
                     Jamal Riani – Marvell
                    Sridhar Ramesh – Maxlinear

                   IEEE P802.3dj Interim Meeting
                        San Antonio

                   May 15, 2023

## Page 2

Background on Med and High Loss AUIs
During October session there was strong support to define Med and High Loss AUI considering
   splintering C2M application with assumption that there will significant power saving
   – https://www.ieee802.org/3/df/public/22_10/motions_3df_221004.pdf





A. Ghiasi, et. al.                                                              IEEE 802.3dj Task Force                                                               2

## Page 3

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





A. Ghiasi, et. al.                                                              IEEE 802.3dj Task Force                                                            3

## Page 4

Ghiasi AUI Bottom-Up Analysis

Starting point for 200G
   AUIs/C2Ms:
    –  AUI Type I supporting 11”
        conventional PCB
               •  TP0-TP1a loss increased from 16
           dB@100G to ~22 dB
               •  Bump-bump loss ~35 dB
    –  AUI Type II cabled host
               •  TP0-TP1a loss 13.0 dB
               •  Bump-bump loss ~26.0 dB
    –  AUI conventional NIC supporting
        5” PCB
               •  TP0-TP1a loss 14 dB
               •  Bump-bump loss ~22 dB
    –  AUI Type III cabled substrate (CPC)
               •  TP0-TP1a loss ~13 dB
               •  Bump-bump loss ~26 dB
    –  AUI Type V NPO
               •  Bump-TP1a loss ~15.5 dB                                                                                                    High Loss AUI             Mid-Loss AUI               XSR+
               •  Bump-bump loss ~18 dB.
       A. Ghiasi & et al.                                                  IEEE 802.3dj Task Force – Jan. 2023                                                       4

## Page 5

AUI Medium/High Loss COM Analysis
li_3dj_01a_2303 COM analysis indicates
    – Med loss equalizer 8 DFE is inadequate ( optional FLT is 3 banks of 3 with 80 UI span is needed even for 22 dB AUIs)
    –  High loss equalizer 24 DFE + 6 banks of 3 DFEs with span of 80 UIs
    – Evan at DER of 5E-5 to support channel up to 22 dB require floating taps due to channel reflections
    –  High loss AUIs without MLSE pass all channels up to ~34 dB, but MLSE may be need for margin!





      A. Ghiasi, et. al.                                                         IEEE 802.3dj Task Force                                                            5

## Page 6

How to Partition and Split AUI Application
li_3dj_01a_2303 data indicate assumed type I equalizer is under-powered for medium loss AUI
lusted_3dj_elec_01_230504 suggest categorizing AUI equalizer from mild to spicy
   – Given DSP implementation type II and type III equalizers are not that different given both have 80 UI span
   – The Spicy type IV equalizer is not that different than type II/III given that MLSE can be turned on/off
   – Only type-I (mild) equalizer justifies defining a 2nd AUI C2M application incompatible with high loss AUI!





        A. Ghiasi, et. al.                                                         IEEE 802.3dj Task Force                                                            6

## Page 7

802.3bs FEC Architecture
802.3bs analysis by Anslow stole 0.1 dBo to support 4 AUIs 2x(C2C+C2M) sub-links operating
   1E-5 BER with end-end RS(544,514) FEC
    – There is also strong support to support 4 AUI sublinks also in the 802.3dj
    – C2C links not having pluggable connector expect to operate with better BER than C2M AUIs
    – We adopted optical PMDs/FEC based on 0.1 dBo allocation for AUIs in the 802.3bs and we didn’t define 100G IO till
       802.3ck!
    Host ASIC        CDR          Module               Module         CDR          Host ASIC
                                                                       Optical
                                                                                                                               PCS MAC     MAC     PMA            PMA PMA               PMA PMD                        PMD PMA               PMA PMA             PMA                     PCS/FEC
             AUI-C2C       AUI-C2M                              AUI-C2M       AUI-C2C





       A. Ghiasi, et. al.                                                         IEEE 802.3df Task Force                                                            7

## Page 8

Concatenated FEC Scheme Supporting 4 AUI Sublinks
Patra_3dj_01a_2305 updated analysis including burst with several interleavers for 5E-5 AUI PHY
  BER calculates 200G/400G and 800G/1.6TbE PMD BERs
   – To support AUI PHY BER of 5E-5 with 6-way interleaver the PMD BER is 2.4E-3
    – With 5E-5 allocated to AUI PHY, figure below show a possible BER split between C2C and C2M.
                   CDR                                                                      CDR                                              Optical Module        Optical Channel        Optical Module
              C2C        C2M       PHY/                                                                     C2M         C2C   PHY/                 PMA/                                                                 PMA/ MAC   KP                  PMA      SFEC    PMD           PMD      SFEC    PMA                       KP   MAC                PMA                                                            PMA        FEC                                                                                                                FEC

            BER: < 1e-5     BER: < 4e-5                          BER: ≤2.4E-3                            BER: < 4e-5     BER: < 1e-5

  Implementation *        AUI PHY BER       200G/400G PMD BER     800G/1.6TbE BER

  SFEC no Inter- leaver      5E-5                1.4E-3                  1.4E-3

  SFEC+6-way Conv.        5E-5                2.4E-3                  2.4E-3

  SFEC+12-Way Con        5E-5                3.3E-3                  3.3E-3

 * For additional FEC implementation options see Patra_3dj_01a_2305

      A. Ghiasi, et. al.                                                         IEEE 802.3dj Task Force
                                                                                                                                                      8

## Page 9

Summary

The electrical adhoc has significant work ahead of them
   – Identify and validate the acceptable C2M channels
   – Continue investigation of C2M medium and high loss AUI even our initial assumption that medium
       (mild) equalizer will not work on of the channels
   – There is strong support in the task force to support C2C+C2M per host PHY with the end-end FEC
   – Even if we have medium and high loss AUIs there is no reason to have different pre-FEC BER
   –  If there isn’t substantial power saving between medium and high loss AUIs then we should not create
      two categories of incompatible C2M interface
   – Perhaps the difference between Med/higher power AUI ports is the MLSE which can be turned on/off
      based per channel as needed
Proposed SFEC (128,120) recommend to allocate 5E-5 per host PHY and let the optical PMDs
   complete their baseline
   – The electrical adhoc can take the 5E-5 decide how to divide between C2C and C2M
   – Starting point could be by allocating pre-FEC BER of 4E-5 for C2M and 1E-5 to C2C.


    A. Ghiasi, et. al.                                                         IEEE 802.3dj Task Force                                                            9
