# Recommendation for Module Plug Board Losses

## Page 1

Recommendation for Module Plug Board Losses
                      Addressing comments: 118 and 128



                                      Ali Ghiasi – Ghiasi Quantum
                             Frank Chang – Source Photonics
                              Jim Theodoras – HG Genuine
                             Rangchen Yu – Innolight
                            David Cassan – Alphawave Semi
                           Vasu Parthasarathy – Broadcom
                                          Phil Sun – Credo
                                 Sridhar Ramesh - Maxlinear




                                   IEEE 802.3dj Task Force
                                      Interim Meeting
                               Hamburg, Germany


                               September 16, 2024

## Page 2

Overview

 C2M applications
  Advance module packaging
     – mSAP construction
     – Module DC blocks
     – Simulation of module plug board losses
  Bottom-up module plug board loss
 AUI C2M Application Reference Model
  Summary.





Plug loss, A. Ghiasi et. al.                                                    IEEE 802.3dj Task Force                                                            2

## Page 3

Module Loss

  Contribution addresses module/plug loss IlddM based on bottom-up analysis by
     considering following implementations
     – mSAP (modified Semi Additive Package) – Trend
     – Conventional small core-less package – let's not rule out 1st level package.



                                       Host PCB Plus Package                Module
                                  Host plus package IlddH up to TBD dB    Module IlddM up to TBD dB


                             Transmitter                                                                                                                      Receiver
                    Bump     TP0d                                                TP1d Bump
                Host                                                                                                            Module
            C2M                                                                                             C2M
              Component                                                                                                         Component
                             TP5d                              Receiver                                                     TP4d
                                                                                                                        Transmitter
                      Bump
                                 Bump-TP1d/TP4d Loss TBD dB                            Bump

                                                                 Connector
                                                                   Ildd up to 2.45 dB (with one via 3 dB)



Plug loss, A. Ghiasi et. al.                                                    IEEE 802.3dj Task Force                                                            3

## Page 4

mSAP is Mainstream for Optical Modules Today

 mSAP was developed in the last 7-10 years in support of smart phones and watches
 The primary reason optical modules are using advance mSAP packaging are:
     – Several 53 GBd and 113 GBd optical DSPs drive EML/laser directly from the DAC
              • A DSP DAC when driving few mm long transmission line doesn’t require double termination
              • Eliminating a driver saves power and cost
              •  Specially at 113 GBd integrated driver with die on board improves signal integrity and lower power
              at expense of complexity and mSAP lead time
     – Several 53 GBd optical DSP suppliers have had integrated TIA offering
              • Due to noise sensitivity the PD must be bumped or wire bounded on the same substrate/PCB
              • Integrating TIA can save power and cost but complicates PD integration
  Advance optical modules are using mSAP to save cost, power, and SI
     – At 106/113 GBd some CDR/DSP suppliers are only offering dies
     – With increase speed to 106/113 GBd most modules (if not all) will use mSAP to reduce
         transmission lines to save power
              • But we can’t rule out use of small core-less CDR package.



Plug loss, A. Ghiasi et. al.                                                    IEEE 802.3dj Task Force                                                            4

## Page 5

What is mSAP
mSAP borrows from both package substrate and PCB manufacturing, but the construction is
  more like PCB but uses package substrate additive metallization
    – Generally, mSAP can support non-advance bump pitch of 150/130 mm with ~ 1 mil linewidth
    – Generally, mSAP support core-less, multi-layer up to ~ 10 layers, ~1x laser via construction
    – Several material including ABF can be used for mSAP construction
Example process flow for standard subtractive PCB and mSAP shown below:

          Standard Subtractive PCB Process                       mSAP Process
           PCB Laminate with Cu Foil                                                                  Laminate with Thin Cu Foil


                  + Cu plating                                                                  + Dry Film Image


                  + Dry Film                                                                    + Cu Platting


                  + Cu Etching                                                                 + Dry Film Stripping


               + Dry Film Stripping                                                                  + Quick Cu Etch
Plug loss, A. Ghiasi et. al.                                                    IEEE 802.3dj Task Force                                                            5

## Page 6

Suitable DC Blocks for Optical Modules

  Following companies have ultra-broadband DC blocks with following loss property that may
    be suitable for optical module DC blocks
     – Vendor A offer RF/Microwave ceramic 0.1 mF in 0201 size with loss of <0.6 dB up to 60 GHz
     – Vendor B offers silicon 0.047 mF in 0201 with loss of 0.3 dB up to 60 GHz
     – Vendor C offer ceramic 0.1 mF in 0201 and 0402 size with loss of <0.5 dB up to 50 GHz
  Capacitors suppliers above offer specialized broadband DC blocks for optical modules
     – Based on the above 3 suppliers offering DC blocks estimated loss for 802.3dj PMDs is < 0.6 dB up to
         Nyquist frequency
     – Some of the capacitors offered operate up to 110 GHz
     – Recommend doubling low frequency corner frequency from current 50 kHz which require 0.1 mF
        and will limit supply option using smaller size caps.





Plug loss, A. Ghiasi et. al.                                                    IEEE 802.3dj Task Force                                                            6

## Page 7

mSAP Loss
Most module use 1 mm PCB except OSFP-XD that uses 1.2 mm plug PCB
    – Typical mSAP module traces constructions are ~3 mils wide
    – mSAP trace losses at 53 GHz would be similar to lim_3dj_02_2307 (Class A) skip layer losses 0.15
      dB/mm.





Plug loss, A. Ghiasi et. al.                                                    IEEE 802.3dj Task Force                                                            7

## Page 8

106 GBd Module Plug Implementation


 This mSAP example module plug board including DC block at 56 GHz for 113 GBd module has a
    loss of just 2.6 dB!





Plug loss, A. Ghiasi et. al.                                                    IEEE 802.3dj Task Force                                                            8

## Page 9

Bottom-Up Module Plug Losses
Most module use 1 mm PCB except OSFP-XD that uses 1.2 mm plug PCB
    – Typical module plug PCB/mSAP trace lengths expect to be < 20 mm
    – Proposing 3.8 dB for plug board which will support both mSAP and conventional PCB construction
    – Conventional construction and mSAP losses are about the same but conventional PCB will have
        additional degradation not reflected in the loss.


           Module Trace    Loss (Class A)   Loss (dB)   DC Block    Total Loss
            Ranges          (dB/mm)                  Loss (dB)      (dB)

            15 mm              0.15          2.25         0.5         2.8
                                                mSAP Construction
            20 mm              0.15           3.0          0.5         3.6

              22.0 mm            0.15           3.3          0.5         3.8


           Module Trace   PC Loss    Loss    DC Block    Loss (Class B)   CDR PKG   CDR PKG     Total
            Ranges          (dB/in)     (dB)     Loss (dB)     (dB/mm)     Trace (mm)   Loss (dB)   Loss (dB)

            15 mm            1.5       0.9        0.5          0.195          10         1.95       3.35
                                                                                      Conventional Construction
            20 mm            1.5       1.2        0.5          0.195          10         1.95       3.65

              23.0 mm          1.5      1.35        0.5          0.195          10         1.95        3.8



Plug loss, A. Ghiasi et. al.                                                    IEEE 802.3dj Task Force                                                            9

## Page 10

AUI C2M Application Reference Model

  Maximum module IlddM is 3.8 dB including DC blocks
  mSAP module construction – device attaches directly to the substrate trace without 1st level package
      –  Transmission line (PCB) model based on Class A package model, see Table 176E-5
                  •  Zp2=0, Zc2=NA
                  •  As long as channel S4P include module PCB then mSAP trace should nulled and device is cascaded directly to the S4P
  Conventional module construction – conventional HDI board with 1st level package
      –  Coreless package (4-10 mm) based on Class B package transmission line model, see Table 176E-5
                  •  Zp2,3,4=0, Zc2,3,4=NA
                  •  As long as channel S4P include module PCB then small core-less package should be cascaded without any added PCB to the S4P.

                                                                        Module
                                                                   Module IlddM up to 3.8 dB
                                            Host PCB Plus Package

                                   Transmitter                                                                                                                           Receiver
                         Bump     TP0d                                                TP1d Bump
                     Host                                                                                                                 Module
                C2M                                                                                                C2M
                   Component                                                                                                             Component
                                 TP5d                                   Receiver                                                     TP4d
                                                                                                                              Transmitter
                          Bump
                                    Bump-Bump Loss TBD dB                              Bump


                                                                      Connector
                                                                        Ildd up to 2.45 dB (with one via 3.0 dB)
Plug loss, A. Ghiasi et. al.                                                    IEEE 802.3dj Task Force                                                           10

## Page 11

Summary


Most common 106/113 GBd module implementation will mSAP without using 1st level
   CDR/DSP
This consensus proposal recommends allocating 3.8 dB loss for the plug board to support
    varity of advanced mSAP implementation as well as conventional implementations with 1st
    level package
    – The 3.8 dB plug board loss include DC blocks
    –  1st level package trace of 4-10 mm expect to cover 1x-16x module applications
The 3.8 dB module plug loss is equal to HCB loss of 3.8 dB
    – HCB loss equal to plug loss allow measuring at TP1d device bump equivalent directly
If we consider mSAP construction only that can can provide some relief
    – Considering the powerful C2M equalizer adopted not clear if there will be sufficient benefit not to
       support conventional module with 1st level package
    – Supporting a 1st level package expect to be sufficient to also support various SiPho implementation
       with EIC.


Plug loss, A. Ghiasi et. al.                                                    IEEE 802.3dj Task Force                                                           11
