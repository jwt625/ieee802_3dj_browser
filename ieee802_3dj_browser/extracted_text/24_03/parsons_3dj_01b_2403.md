# Realistic cable lengths and chromatic dispersion values for channel modeling

## Page 1

Realistic cable lengths and
chromatic dispersion values for
      channel modeling

                              Earl Parsons
                    CommScope


                   IEEE 802.3dj Plenary Meeting
                      March 2024

## Page 2

Supporters and their affiliation

• Jose Castro, Panduit
• Roberto Rodes, Coherent
• Chris Cole, Coherent
• Vince Ferretti, Corning





                                                       IEEE 802.3dj Task Force, Mar 2024 Plenary Meeting                                             2

## Page 3

Currently working towards a Monte Carlo
simulation of dispersion in 2 km and 10 km links

• Parameters to consider:
    • Zero dispersion wavelength and slope
    • Number of segments and segment lengths
• We may also consider
    • Total length distributions
    • Center wavelength distributions
• Best to use real world data when available
• This contribution will share examples of cable lengths and dispersion
 parameters





                                                       IEEE 802.3dj Task Force, Mar 2024 Plenary Meeting                                             3

## Page 4

Data center links use multiple cables with
different lengths and dispersion values





                                                       IEEE 802.3dj Task Force, Mar 2024 Plenary Meeting          kolesar_3bs_01_0514      4

## Page 5

Two cases to consider for FR links (2 km)

 • Campus link – length dominated    • In-building link – two or more
  by single cable between            long cables with comparable
  buildings                           lengths

Building 1                                 Building 2        Leaf Switch                            Spine Switch
  3 m  100 m         1200 m               100 m  3 m                 3 m  10 m     500 m      500 m       10 m  3 m
                  1400 m




                  2900 m
                  3200 m



                    Need more data on segment lengths and total lengths
                                                        IEEE 802.3dj Task Force, Mar 2024 Plenary Meeting                                             5

## Page 6

For LR links (10 km) need to consider max
cable length available

• High fiber count cables require large spool (> 2m diameter)
    • Limited by what can fit on a truck
• Examples:
    • 288 fiber cable, stranded loose tube, limited to 3 km per spool
    • 3456 fiber cable, rollable ribbon, limited to 2 km per spool
• Expect at least 4 different fibers in an LR (10 km) link

• Note: fusion splice within a single cable not allowed by standards





                                                       IEEE 802.3dj Task Force, Mar 2024 Plenary Meeting                                             6

## Page 7

Real world dispersion data
(presented Feb 27, 2024 Ad Hoc)

• Analyzed zero dispersion wavelength and zero dispersion slope
• Values reported by fiber manufacturers
• 4 different manufacturers included
• Single fiber spools, not ribbon
• G.652.D/G.657.A1 – compliant with both
• Fibers shipped 2023
• >10k fiber spools per manufacturer





                                                       IEEE 802.3dj Task Force, Mar 2024 Plenary Meeting                                             7

## Page 8

Rounding issue





•  Some variation between manufacturers
•  Subset of values allowed by standard used
•  One manufacturer rounded reported slopeIEEE 802.3djvaluesTask Force,– willMarsend2024 PlenaryupdateMeeting                                             8

## Page 9

Real world dispersion data - update

• Removed manufacturer with rounding issue
• Added 2 more manufacturers, 5 manufacturers total
• Collected data 2014-2023, 10 years total
• > 1.6 million fibers
• Look at zero dispersion wavelength, slope, and dispersion over 2 km
  for different wavelengths





                                                       IEEE 802.3dj Task Force, Mar 2024 Plenary Meeting                                             9

## Page 10

Fibers found with wide range of wavelength
and slope values





                                                       IEEE 802.3dj Task Force, Mar 2024 Plenary Meeting                                             10

## Page 11

Vast majority of fibers are found in a narrow
  wavelength and slope range





Use these fibers to calculate accumulated dispersion
over 2 km at relevant Q values



                                                               IEEE 802.3dj Task Force, Mar 2024 Plenary Meeting                                             11

## Page 12

Case 1:
1294.53 and 1310.19 nm over 2 km single fiber




                                                      D (ps/nm)
                                                           1294.53 nm           D (ps/(nm*km))
                                       @ 2 km

                                                          99.99%        -4.76           -2.38

                                                          99.9%        -4.53           -2.27

                                                   99%         -4.28           -2.14

                                                      D (ps/nm)
                                                           1310.19 nm          D (ps/(nm*km))
                                       @ 2 km

                                                          99.99%        0.95           0.48

                                                          99.9%        0.74           0.37

                                                   99%         0.38           0.19



                                                       IEEE 802.3dj Task Force, Mar 2024 Plenary Meeting                                             12

## Page 13

Case 2:
1264.5 and 1337.5 nm over 2 km single fiber




                                                     D (ps/nm)
                                                           1264.5 nm           D (ps/(nm*km))
                                      @ 2 km

                                                        99.99%       -10.46          -5.23

                                                         99.9%        -10.19           -5.1

                                                  99%         -9.92           -4.96

                                                     D (ps/nm)
                                                           1337.5 nm           D (ps/(nm*km))
                                      @ 2 km

                                                        99.99%        5.63           2.82

                                                         99.9%        5.41           2.55

                                                  99%         4.97           2.49



                                                       IEEE 802.3dj Task Force, Mar 2024 Plenary Meeting                                             13

## Page 14

This data set shows less dispersion over 2 km
at 99.99% than ITU-T results





                                                       IEEE 802.3dj Task Force, Mar 2024 Plenary Meeting                                             14

## Page 15

Conclusions

• Working towards Monte Carlo model of accumulated dispersion
• Example lengths for FR and LR links shown
    • Need more data
• Dispersion values shown from 1.6 million fibers from 5 manufacturers
 over 10 years
    • Most zero dispersion wavelength and slope values in narrow range
    • 99.99% accumulated dispersion less than ITU-T results
• Will continue to develop this model through offline consensus
  building and ad hoc meetings





                                                       IEEE 802.3dj Task Force, Mar 2024 Plenary Meeting                                             15
