# 800G-FR4 without Inner FEC - Market Needs

## Page 1

800G-FR4 without inner FEC
        - Market Needs

                        Brian Welch (Cisco)
                    Rob Stone (Meta)
                         Karl Muth (Broadcom)
                          Zvi Rechtman (Nvidia)





                                       IEEE P802.3dj 200Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                          1
                                                       Ethernet Task Force

## Page 2

Supporters

• Jeff Rahn (Meta)
• Eugene Opsasnick (Broadcom)
• Prasad Venugopal (Broadcom)
• Upen Reddy Kareti (Cisco)
• Mark Kimber (Semtech)
• Rangchen Yu (SiFotonics)
• Ed Ulrichs (Intel)
• Karen Liu (Nubis Communications)




                                                    IEEE P802.3dj 200Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                    2
                                                                   Ethernet Task Force

## Page 3

800G-FR4 without inner FEC

• Latency Benefit: FR4 optics currently used for short reach applications
    • Intra Data-Hall average reach < 100m

• Architecture Benefit: FR4 optics in CPO/LPO utilize host side SERDES
    • Host not expected/required to have inner FEC

• Power Benefit: 800G-FR4 in high density systems
    • Pluggable and CPO/LPO systems





                                                    IEEE P802.3dj 200Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                    3
                                                                   Ethernet Task Force

## Page 4

Latency Benefit

• Historical ethernet model would have people use different PMD types
  for different reaches:
    • Example: MMF for short reach and SMF for long reach

• Contemporary usage in web-scale applications tend to be much more
 homogenous, with different DCs using either all parallel SMF or all
 duplex SMF

• Consequently, duplex SMR (FR4) links are routinely used for short
 reach interconnects



                                                    IEEE P802.3dj 200Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                    4
                                                                   Ethernet Task Force

## Page 5

SMF Datacenter Link Lengths


                  Outside Hall Fiber Link Lengths

    0.03                                                       1

   0.025                                                                           0.8  Count
Count  0.02
                                                                           0.6
   0.015
                                                                           0.4    0.01                                                                                                                                                                                                                                                                                                         CumulativeNormalized                                                                        0.2   0.005

      0                                                       0
    0                                                                                                                                                                                                                                                                                                                                            Normalized                200 400 600 800 1000 1200 1400 1600 1800 2000 2200 2400 2600 2800 3000 3200 3400 3600 3800 4000
                                   Link Length (m)

                   Inside-Data Hall Fiber Link Lengths

    0.4                                                                       1.2
   0.35                                                                1      Count
    0.3Count                                                                           0.8   0.25
    0.2                                                                       0.6   0.15                                                                                                                                                                                                                                                                                                                          Cumulative                                                                              0.4Normalized  0.1
                                                                              0.2   0.05
     0                                                          0    0                                                                                                                                                                                                                                                                                                    Normalized           20 40 60 80                                       200G-FR4  / 400G-FR4 / duplex SMF on all intra-DC optical                                100 120 140 160 180 200 220 240 260 280 300 320 340 360 380 400 420
                                                              interconnects
                                    Link Length (m)

66% of links (inside + outside hall) < 100m length       IEEE 802.3df

                                                                                                                                     5

## Page 6

Architecture Benefit

• Contemporary applications of linear pluggable optics (LPO) and co-
 packaged optics (CPO) use the host-side SERDES/DSP for PAM4
 decoding.

• 200G/L host-side SERDES not expected to have inner FEC
    • No AUI of Copper PMDs being defined based on inner FEC
    • Higher overhead of inner FEC would yield higher channel losses over AUI

• 200G/L LPO and CPO architectures will likely require operation
 without inner FEC.


                                                    IEEE P802.3dj 200Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                    6
                                                                   Ethernet Task Force

## Page 7

Both use host integrated SERDES
CPO Today

  25.6T CPO Switch: 64x400G-FR4                      51.2T CPO Switch: 128x400G-FR4





        https://blogs.cisco.com/sp/co-packaged-optics-and-an-open-ecosystem              www.Broadcom.com/info/optics/cpo

                                                    IEEE P802.3dj 200Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                    7
                                                                   Ethernet Task Force

## Page 8

Power Benefit

• Pluggable Optics: Moderate (but non-trivial) reduction in
 optics/system power when operating without inner_FEC ~ 5-10%
    • https://www.ieee802.org/3/dj/public/23_07/welch_3dj_04a_2307.pdf

• CPO/LPO: Considerable reduction on optics/system power by
 enabling CPO/LPO architectures > 50%
    • Elimination of up to two ADC+DSP interfaces from link architecture





                                                    IEEE P802.3dj 200Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                    8
                                                                   Ethernet Task Force

## Page 9

Power Benefit

   450%



                                                                                                                                                     406%
   400%                                                       200GPL                              386%

                                                                                                                                                     366%
   350%



   300%

                                                                                Over 50% power savings
   250%                                                           234%Normalized             100GPL                                                              possible with CPO/LPO

                                                                                                                                                 193%Power- 200%


                                                                                                                                                 183%Optics
   150%
                                                                  117%


   100%                       100%                                117%
                                                                                                    Note: Additional CPO/LPO savings expected from
                          50%
                                                                                       power delivery and cooling   50%
                          50%


    0%
        12.8                     25.6                     38.4                     51.2                   64                      76.8                     89.6                    102.4                   115.2

                                                                                        Switch Throughput (Tbs)


                                 Pluggable - Mode_FECi             Pluggable - Mode_FECo - High             Pluggable - Mode_FECo - Low           CPO/LPO - High           CPO/LPO - Low

                                                         IEEE P802.3dj 200Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                        9
                                                                        Ethernet Task Force

## Page 10

Summary

• 800G-FR4 has a need to operate without an inner FEC for certain
 markets.

• This solution would yield latency, power, and integration benefits
 compared to 800G-FR4 solutions that use an inner FEC





                                                    IEEE P802.3dj 200Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                   10
                                                                   Ethernet Task Force

## Page 11

Thank You





                                                    IEEE P802.3dj 200Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                   11
                                                                   Ethernet Task Force
