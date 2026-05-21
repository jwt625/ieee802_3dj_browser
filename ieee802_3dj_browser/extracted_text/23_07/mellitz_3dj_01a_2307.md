# Next Steps for COM (Channel Operating Margin)

## Page 1

Next Steps for COM (Channel Operating Margin)


Richard Mellitz, Samtec
Kent Lusted, Intel
Matt Brown, Alphawave Semi
July, 2023





   IEEE P802.3dj Task Force

## Page 2

Supporters & Contributors


 C O N T R   I B U T O R S
                   •    Adam Healey, Broadcom
                   •     Adee Ran, Cisco
                   •     Matt Brown, Huawei

  Ayal Shoval, Synopsys                        Ralph Page, Samtec
   Chris DiMinico, M C Communications, LLC              Rick Rabinovich, Keysight
  Geoff Zhang, AMD                           Sakai Toshiaki, Socionext
  Howard Heck, Intel                         Samuel Kocsis, Amphenol
  Jason Chan, Arista                          Tom Palkert, Samtec & Macom
  John Calvin, Keysight                        Tony Chan Carusone, , Alphawave Semi
  Jim Weaver, Arista                          Upen Reddy Kareti, Cisco
   Liav Ben Artsi Marvell                         Valery Kugel, Juniper
  Megha Shanbhag, TE
  Mike Dudek, Marvell
  Wingrove, Mike, Ciena                                      Contributors
  Michael Klempa, Alphawave Semi                 Adam Healey, Broadcom
  Nathan Tracy, TE                           Adee Ran, Cisco
   Pavel, Zivny Tektronix
  PR Li, MediaTek
  Priyank Shukla, Synopsys


IEEE P802.3dj Task Force                                                                                                       2

## Page 3

Agenda

Preface
Review COM and Pulse Responses
COM Reference Model with RxFFEi
Discussion for RxFFE in Annex 93A (COM)
Optimization of RxFFE
Straw poll





 iRxFFE – Receiver Feed Forward Equalizer

IEEE P802.3dj Task Force                                                                                                       3

## Page 4

Preface


Numerous presentations (healey_3dj_01_2305,
  shakiba_3dj_01_230223, etc) discuss using MLSEii with COM
A common theme was that the use of MLSE in COM requires the
  addition a RxFFE
Inclusion of RxFFE into COM is a first step for specifying MLSE for COM
This contribution will focus on these first steps for the RXFFE
    • More details on the     implementation, assumptions, configuration, etc                          RXFFE
      will be provided in the near future


iiMLSE – Maximum Likelihood Sequence Estimation


IEEE P802.3dj Task Force                                                                                                       4

## Page 5

High level Review of COM


 T H E R E L AT I O N B E T W E E N C O M A N D P U L S E R E S P O N S E S  ( A N N E X 9 3 A )

COM (Channel Operating Margin) is computed from equalized pulse
  responses
    • And other parameters
    • Derived from differential channel s-parameters
Thru (ISI) channel response is h(0) (t) i.e., the pulse response, PR
    • The pulse response ℎ𝑘𝑡is derived from the voltage transfer function
   𝐻𝑘𝑓(see 93A.1.4) using Equation (93A-24)
          • ℎ𝑘𝑡= ׬ ∞𝑋𝑓𝐻𝑘𝑓  exp 𝑗2𝜋𝑓𝑡𝑑𝑡    (93A-24)               −∞
                 • Where: 𝑋𝑓= 𝐴𝑡𝑇𝑏𝑠𝑖𝑛𝑐𝑓𝑇𝑏, 𝑇𝑏= 1/𝑓𝑏and At is a path transmitter amplitude




IEEE 802.3dj Task Force                                                                                                         5

## Page 6

Example COM Reference Model with RXFFE

F O R C O N S I D E R AT I O N


 Input randomly chosen from                     Same as in Figure 93A-1
 L-level alphabet
         Pulse amplitude At                                                                                                Detected transmitted signal,
         Unit interval 1/fb                                                                                       compute error ratio


                                   TP0     TP5
       Hffe(f)      Rd            S(tp)             S(0)           S(rp)    Rd   +   +     Hr(f)       Hctf(f)   +     HRXFFE(f)      DETECT            +
                                             Victim                                                          Device
                        sTX0 from                           package                                 +       Jitter                   SNR_Tx                                                                                                                                                        (Add, srj)

                                  Die to die
                       Path                                                                                                    Sampling time
                        termination                                                                                                                                                           ts
                                                Crosstalk                                                                  Tentative: Rx
                                    TP0       TP5                                                      Implementation noise                                                                                   Input-referred noise
                                                                                                                           spectral density, h1                                                            S(0)                              spectral density, h0       Hffe(f)      Rd            S(tp)             S(0)           S(rp)    Rd                                          converted to sn1 at DETECT




                                       Package Board Interface

IEEE P802.3dj Task Force                                                                                                       6

## Page 7

Key Changes for RxFFE in Annex 93A
(COM)
 Consider an update to the COM reference model, figure 93A-1
    •  See slide 6
 Provide for implementation noise,                              h1
 Include another term, Hrxffe(f), the receiver FFE response, into the
    voltage transfer function, 𝐻(𝑘) 𝑓
    •   𝐻(𝑘) 𝑓=           𝐻𝑓𝑓𝑒𝑓𝐻t 𝑓𝐻21 𝑘𝑓𝐻𝑟𝑓𝐻𝑐𝑡𝑓𝑓𝐻𝑟𝑥𝑓𝑓𝑒𝑓
 Provide a receiver equalizer description like the transmitter
    equalizer in sub-section 93A.1.4.2 .
 Reuse the specified COM FOM for the determination of the
    variable equalizer parameters settings



IEEE P802.3dj Task Force                                                                                                       7

## Page 8

An Optimization of RxFFE

 Consider including     in FOM equation (93A-36)                     sN1
                                                         𝐴𝑠2
    •  𝐹𝑂𝑀= 10 𝑙𝑜𝑔10   2    2        2    2   2                          𝜎𝑇𝑋 +𝜎𝐼𝑆𝐼 +𝜎𝐽2+𝜎𝑋𝑇 +𝜎𝑁 +𝜎𝑁1
    •   This represents an aggregate of additional noise due to ADC and DSP
    •   Proposals are in development and forthcoming soon
Compute the pulse response 𝑘𝑡of signal path k for a given                    ℎ0
   c(–3), c(–2), c(–1), c(1), gDC, and gDC2 using the procedure defined in
  93A.1.5.
     •  If       is not called out in the referring section,         1          Rxffe                              𝐻𝑟𝑥𝑓𝑓𝑒𝑓=
     •  If       is called out in the referring section, FOM is computed using ℎ(𝑘) 𝑡          Rxffe
                                                           𝑇𝑏
           • While refining the sample point (𝑡𝑠) between ±                                                           2
           • For a specified number or pre and post cursor taps
     • Discussion and review are needed



IEEE P802.3dj Task Force                                                                                                       8

## Page 9

Summary


Several changes to COM are needed to support the RXFFE
  functionality
An example reference model for consideration was provided
Reviewed the key changes for COM to use an RXFFE
    • Providing a path forward to MLSE
Optimization steps, including the sample point, will be brought
  forward soon





IEEE P802.3dj Task Force                                                                                                       9

## Page 10

Thank You!





IEEE P802.3dj Task Force

## Page 11

Straw Poll

I would support the direction of the RXFFE changes to Annex 93A
(COM) on slides 6, 7, and 8
   a)  Yes
   b) No
   c)  NMI
   d)  Abstain





IEEE P802.3dj Task Force                                                                                                      11
