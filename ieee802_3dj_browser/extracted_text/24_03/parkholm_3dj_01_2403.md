# Consideration of Auto Negotiation in 5G wireless transport networks

## Page 1

Consideration of
Auto Negotiation in
5G wireless
transport networks
 Ulf Parkholm –Ericsson
 Antonio Tartaglia – Ericsson





                                                    Ulf Parkholm & Antonio Tartaglia    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force
| 2024-03-05 | Public | Page 1

## Page 2

Overview



 ●Distributed Radio Access Network
 ●Centralized Radio Access Network


 ●Considerations for Optical Auto Negotiation in RAN scenarios


 ●Breakout’s - For further consideration





| 2024-03-05 | Public | Page 2

## Page 3

Distributed Radio Access Network





               R
               U                                                                                                                                                   Core network


                                                                                                                                                                                                                                                           DU/CU
                                                                                                                                                         DU/CU                                X                                                                                                                                                                                                                                                           DU/CU

                                                                                                                                                                                                                                                           DU/CU
                                                                                                               X                         DU/CU

                                                                                                                                                                                                                                                          DU/CU
                                                                                                               X                                                                                                                                                                                                                                                           DU/CU

                                                                                                                                                         DU/CU                                                                                             DU/CU
                                                                                                               X
                                                                                                                                                                                                                                                          DU/CU





             R R R
            U U U




*No additional O&M interface,              Fronthaul                        Backhaul
                                   <300m (corner cases 1-2km) fiber                           1-15 km fiber (possibly up to 30 km in the future)all inline with mission mode
                                   25G – 100G optical modules, even higher bandwidths in the    Fiber a scarce resource, use of BiDi likely
data                                           future (50G-R1,100G-R1, 100G-R2, 200G-R4, 400G-R8 etc.)  25G – 100G optical modules, even higher bandwidths in the
                                                      Industrial temperature range                                     future (50G-R1,100G-R1, 100G-R2, 200G-R4, 400G-R8 etc.)
                                                                                                                           Industrial temperature range

## Page 4

Centralized Radio Access Network

                                                                                                                      Short reach connectivity, intra-rack                                R R R   R R R  Macro
                               U U U  U U U  Antenna site                                                             and inter-rack, 1-500 m
                                              CONV                                                                                                                                  Direct attach copper, Active optical
                                                                                                                     cables                         X
                                                                                                                      Short reach opto
                                                                                                                                           Industrial temperature range



                                                                                                                                         Hub site
                         10-100 antenna sites                                                                                                                                                     DU/CU
                                                                                                          X                                                                                                                                                                                                                                                 DU/CU

                                                                                                                                                                                                                                                 DU/CU
                                                                                                          X                         DU/CU

                                                                                                                                                                                                                                                 DU/CU
                                                                                                          X                                                                                                                                                                                                                                                 DU/CU

                                                                                                                                                                                                                                                 DU/CU
                                                                                                          X
                                                                                                                                                                                                                                                 DU/CU
                                       R R R    Street
                                      U U U   antenna site

                           X


                                                        Fronthaul
*No additional O&M interface,                    1-15 km fiber (possibly up to 30 km in the future)                                                                    Fiber a scarce resource, use of BiDi likely, or WDM (with colour
                                                 25G – 100G optical modules, even higher bandwidths in theall inline with mission mode
                                                                        future (50G-R1,100G-R1, 100G-R2, 200G-R4, 400G-R8, 400G-
data                                                     R2, 1.6T-R8 etc.)
                                                                            Industrial temperature range

## Page 5

Considerations for Optical Auto Negotiation in
RAN scenarios


Baseband, Radio and Transport equipment, generations loosely
corresponding with advances in Serdes and Optical technology advances


Platform HW and ASIC technology capability support needs to be wide and
flexible to cover both DRAN and CRAN scenarios, multi rate and technology
supporting a universal port


Brown field installation is the norm, maintaining generation interoperability
is key


Due to the many times difficult installation locations, e.g. mast tops,
roadless country. Avoiding or at minimum minimizing time spent on a site
visit is key

## Page 6

Optical Auto Negotiation-> Zero Touch

                                                                   brown_3dj_01a_2311  Simplifies installation in a none homogenous environment, where its
 not possible to duplicate same deployment scenario parameter every
 time


 Reduces need for strict cabling regimes as PHY type and technology
 as well as PHY mode’s is resolved by negotiation thus minimizes
 human error


 Based on deployment of CR and KR PHY types in legacy speeds,
  linkup are faster and more reliable using AN and LT due to the
 common understanding of peer-end and commonly enter “Start link
  operation”, would improve further with RTS as defined in,
 ran_3dj_elec_01_240229,

## Page 7

Breakout’s - For further consideration                                                             Brown_3dj_02_2401

OAN would allow for simplified deployment of breakout cables
 scenarios, by negotiating on a per lane basis

Same deployment
scenarios will need
                                                                                  Linksto provide both
                                      Host A                Optical                   Optical             Host BMulti lane high bit                             PCS              AN loop            PCS                                                         moduel               moduel
rate as well as                                                                 Links
fanout, from same                                                         AN loop
universal port


                                                                                                Optical                                             PCS                                  PCS     Host C                                                                                  Links        moduel
                                      Host A                Optical                                                         AN loop                                                         moduel
                                             PCS

                                                                                                Optical                                                                                  PCS     Host D                                                                               moduel

## Page 8

HostA          CO                                  HostB

                                                                  C0               Need to resolve different understanding
                                                                  of lane “0” on both ends where Auto
                                                 Neg can be performed



HostA          CO                                  HostC
                                                                  C0



                                              HostD


                                                                  C0

## Page 9

THANKS





| 2024-03-05 | Public | Page 9
