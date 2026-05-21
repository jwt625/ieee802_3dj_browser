# Consideration of a Auto Negotiation for Optical link training

## Page 1

Consideration of a
Auto Negotiation for
Optical link training


 Ulf Parkholm





                                                                                                                  Ulf Parkholm        IEEE P802.3dj Task Force
| 2023-11-06 | Open | Page 1 of 11

## Page 2

Overview



 ●Presentation of current and future Central Ran deployment for mobile
   transport
 ●Considerations for Optical Auto Negotiation





| 2023-11-06 | Open | Page 2 of 11

## Page 3

CRAN network

                                                                                                                                                               •   Short reach connectivity, intra-                              R R R   R R R  Macro
                             U U U  U U U  Antenna site                                                                           rack and inter-rack, 1-500 m
                                           CONV                                                                                                                                                               •    Direct attach copper, Active
                                                                                                                                           optical cables                        X
                                                                                                                                                               •   Short reach opto
                                                                                                                                                               •    Industrial temperature range



                                                                                                                                       Hub site
                       10-100 antenna sites                                                                                                                                                     DU/CU
                                                                                                         X                                                                                                                                                                                                                                              DU/CU

                                                                                                                                                                                                                                              DU/CU
                                                                                                         X                         DU/CU

                                                                                                                                                                                                                                              DU/CU
                                                                                                         X                                                                                                                                                                                                                                              DU/CU

                                                                                                                                                                                                                                              DU/CU
                                                                                                         X
                                                                                                                                                                                                                                              DU/CU
                                     R R R    Street
                                    U U U   antenna site

                          X


Source:
                                                                                          •   1-15 km fiber (possibly up to 30 km in the future)
Packet fronthaul design choices                      •   Fiber a scarce resource, use of BiDi likely                                                                                          •  25G – 100G optical modules, even higher bandwidths in the
                                                                             future (50G-R1,100G-R1, 100G-R2, 200G-R4, 400G-R8 etc.)
                                                                                          •    Industrial temperature range

## Page 4

Baseband, Transport equipment and Radios, generations loosely
corresponding with advances in Serdes and Optical technology
advances


Brown field installation is the norm, maintaining generation
interoperability is key


Due to the many times difficult installation locations, e.g. mast tops,
roadless country. Zero touch installation of especially radio
equipment is highly desired


A Baseband would be in control of handshaking the maximum
needed bit rate to a specific site or Radio

## Page 5

Auto Negotiation
                                                                 ghiasi_3dj_01a_2309

                                                             Propose to further investigate
                                                                 adding not just Link training but also
                                                               Auto Negotiation to optical links


                                                                         Building upon the proven
                                                                  combination of Auto Neg / Link
                                                                        Training provided in an CR/KR
                                                                             setting





| 2023-11-06 | Open | Page 5 of 11

## Page 6

●T1 through T6 update to
                                                reflect 1/8 of baud rate of
                                 100Gbps or 1/16 at of
                                 200Gbps


                            ●To allow for a common AN
                                        across 100Gbps and
                                 200Gbps





| 2023-11-06 | Open | Page 6 of 11

## Page 7

Option: Reinterpret existing
                                                                   technology in an optical
                                                                     context





                                                                         Option: Add new
                                                                   Technology applicable to
| 2023-11-06 | Open | Page 7 of 11                                                                            Optical technology

## Page 8

ghiasi_3dj_01a_2309





    -  Option-IV Based on proven DME Auto Negotiation in CL 136/162
         Provides a future proof method for negotiation of parameters such including iFEC
   control but not limited to

| 2023-11-06 | Open | Page 8 of 11

## Page 9

ghiasi_3dj_01a_2309





 ●Auto Negotiation following the same concept as presented in,
   ghiasi_3dj_01a_2309, supporting Optics-AN by segmenting the optical link
   as another CR/KR poit-to-point link


| 2023-11-06 | Open | Page 9 of 11

## Page 10

●Building upon the proven CR/KR standard Ethernet technology of Auto
   negotiation


  – Future proof method to allow for additional information to be negotiated
     between peer-ends, both applicable for host’s and Optics


  – Minimizes manual configuration errors


  – Adds another tool in the toolbox to debug falling links
     ●Error visibility and isolation, in between the Optical and PCS/MAC link
      up indication





| 2023-11-06 | Open | Page 10 of 11

## Page 11

THANKS





| 2023-11-06 | Open | Page 11 of 11
