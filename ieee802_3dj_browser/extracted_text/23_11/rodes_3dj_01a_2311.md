# Baseline proposal for 800GBASE-LR4

## Page 1

Baseline proposal for 800GBASE-LR4


Roberto Rodes, Coherent

Maxim Kuschnerov, Huawei

Frank Chang, Source Photonics

Rangchen (Ryan) Yu, SiFotonics

Mark Kimber, Semtech

Vipul Bhatt, Coherent

Xiang Liu, Huawei

Kazuhiko Naoe, Lumentum

John Johnson, Broadcom

Ernest Muhigana, Lumentum



                                                IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                 1
                                                                Ethernet Task Force

## Page 2

Content


Baseline proposal

Technical feasibility demonstrations





For previous discussion and analysis see: rodes_3dj_01a_2309





                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                     2
                                                                   Ethernet Task Force

## Page 3

Baseline Proposal for 800GBASE-LR4





                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                     3
                                                                   Ethernet Task Force

## Page 4

Location in Ethernet Stack





                                                                                                             RS(544,514)





                                                                                                Hamming(128,120)


200G/lane Optical PMD




                                    brown_3dj_optx_adhoc_01a_230222

                                                          IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                          4
                                                                          Ethernet Task Force

## Page 5

Transmitter Specifications

                                                   Description                                                800GBASE-LR4           Unit
  Signaling rate, each lane (range)                                                                             113.4375 ± 50 ppm       GBd
  Modulation format                                                                           PAM4
                                                                                                           1294.56 to 1296.59
                                                                                                           1299.05 to 1301.09
  Lane wavelengths (range)                                                                              nm
                                                                                                           1303.54 to 1305.63
                                                                                                           1308.09 to 1310.19
  Side-mode suppression ratio (SMSR), (min)                                                                      30               dB
   Total average launch power (max)                                                                                        11.5            dBm
  Average launch power, each lane (max)                                                                                        5.5            dBm
  Average launch power, each lane (min)                                                                                              -0.9            dBm
  Outer Optical Modulation Amplitude (OMAouter), each lane (max)                                                              5.7            dBm
  Outer Optical Modulation Amplitude (OMAouter), each lane (min)
          for TDECQ <1.4 dB                                                                                                     1.9            dBm
          for 1.4 dB ≤ TDECQ ≤ 3.9 dB                                                                          0.5+TDECQ         dBm
  Difference in launch power between any two lanes                                                                 3               dB
  Transmitter and dispersion eye closure for PAM4 (TDECQ), each lane (max) *                                                     3.9               dB
  Transmitter eye closure for PAM4 (TECQ), each lane (max)                                                                      3.2               dB
  |TDECQ-TECQ| (max)                                                                                                         2.5               dB
  Over/under-shoot (max)                                                                                     22           %
  Transmitter power excursion (max)                                                                                            3.1
  Extinction ratio, each lane (min)                                                                                               3.5               dB
  Transmitter transition time (max)                                                                              13                 ps
  Average launch power of OFF transmitter, each lane (max)                                                                   -16            dBm
  RIN15.6OMA (max)                                                                                                   -139              dB/Hz
  Optical return loss tolerance (max)                                                                                       15.6              dB
  Transmitter reflectance (max)                                                                                             -26               dB

  *Measured with 15-tap reference equalizer with SER = 9.6e-3 he_3dj_01a_2311

                                                   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                    5
                                                                  Ethernet Task Force

## Page 6

Receiver Specifications




                                                   Description                                                800GBASE-LR4           Unit
  Signaling rate, each lane (range)                                                                             113.4375 ± 50 ppm       GBd
  Modulation format                                                                           PAM4
  Lane wavelengths (range)                                                                                   1294.56 to 1296.59       nm
                                                                                                           1299.05 to 1301.09
                                                                                                           1303.54 to 1305.63
                                                                                                           1308.09 to 1310.19
  Damage threshold, each lane                                                                                                  6.5            dBm
  Average receive power, each lane (max)                                                                                        5.5            dBm
  Average receive power, each lane (min)                                                                                            -8            dBm
  Receive power (OMAouter), each lane (max)                                                                                   5.7            dBm
  Difference in receive power between any two lanes (OMAouter) (max)                                                          3.3               dB
  Receiver reflectance (max)                                                                                                -26               dB
  Receiver sensitivity (OMAouter), each lane (max)
   for TECQ <1.4 dB                                                                                                                     -5.5            dBm
   for 1.4 dB ≤ TECQ ≤ 3.9 dB                                                                                                       -6.9 + TECQ         dBm
  Stressed receiver sensitivity (OMAouter), each lane (max)                                                                          -3            dBm
  Conditions of stressed receiver sensitivity test:
         Stressed eye closure for PAM4 (SECQ), lane under test *                                                                 3.9               dB
       OMAouter of each aggressor lane                                                                                      0.3            dBm

  *Measured with 15-tap reference equalizer with SER = 9.6e-3





                                                   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                    6
                                                                  Ethernet Task Force

## Page 7

Link Budget





                    Parameter                         800GBASE-LR4         Unit
Power budget (for maximum TDECQ)                               11.3            dB
Operating Distance                                          10           km
Channel insertion loss                                                6.3             dB
Maximum discrete reflectance                                      -35             dB
Allocation for penalties (for maximum TDECQ) *                    5              dB





                                                          IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                          7
                                                                          Ethernet Task Force

## Page 8

Overview of Statistical Methodology for CD


Methodology to evaluate more realistic chromatic dispersion was presented here:
ferretti_3dj_optx_01b_230615

MonteCarlo computation is set up using M = 4 concatenations and cable length of LCab = 2.5 km for
a 10 km link, and a Q value of 10-4 which corresponds to a 99.99% confidence
                             𝑀
                𝐶𝐷𝑀𝜆= ෍ 𝐿𝐶𝑎𝑏𝐷𝑖𝜆，
                                             𝑖=1

Dispersion of each segment for a given 𝜆 is calculated using 3rd order Sellmeier equation

                                                        4
                                     𝜆𝑆0              𝐷𝜆=    1 −𝜆0
                                 4       𝜆


Specific values to be determined once ITU-T statistical data gets available




                                                      IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                      8
                                                                     Ethernet Task Force

## Page 9

Fiber optic cabling (channel) characteristics

                                                Description                                                800GBASE-LR4           Unit

Operating distance (max)                                                                                    10            Km
Channel insertion loss (max)                                                                                                  6.3               dB
Positive dispersion (max)                                                                             TBD             ps/nm
Negative dispersion (min)                                                                             TBD             ps/nm
DGDmax*                                                                                                 4                  ps

* kuschnerov_3dj_optx_01_230829


Transmitter compliance channel specifications

                                                               Dispersion
                                                                                                    Max mean
            Lane0                          Lane1                          Lane2                          Lane3
                                                                                                 DGD
  Minimum      Maximum      Minimum      Maximum      Minimum      Maximum      Minimum      Maximum

     TBD           TBD           TBD           TBD           TBD           TBD           TBD           TBD           0.8 ps

CD values to be specified once ITU-T statistical data gets available





                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                    9
                                                                   Ethernet Task Force

## Page 10

Module demonstration of Technical Feasibility at
ECOC 2023





                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                   10
                                                                   Ethernet Task Force

## Page 11

Transmitter demonstrations
                                                                             Tx after 10km SSMF


                                                      Lane0





                                                      Lane3



           liu_3dj_optx_01a_231019


Latest data in: chang_3dj_01a_2311


                                                         IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                       11
                                                                        Ethernet Task Force

## Page 12

Receiver demonstrations


    CWDM4 module over 6km SSMF

                                                                                                     Tx characteristics: TDECQ=2.83dB, Ceq=2.15dB, ER=4.1dB               Rx PBRS2^31 BER
                                                                                                 1271nm 106.25GBd

                                                                                                               1.00E-02

                              6 km                                                                   No fiber
                                        fiber
                                                                                                               1.00E-03                                6km SSMF
            800G     R                          T     800G
          FR4 OSFP   x                             x   FR4 OSFP
                         T                        R                                                                                                               1.00E-04
                             x                              x
         Evaluation                          Evaluation
         Board 1                         Board 2
                                                                                                               1.00E-05




                                                                                                               1.00E-06




                                                                                                               1.00E-07
           PAM4 Tx Optical Eye                                                                   -8      -7      -6      -5      -4      -3      -2      -1     0     1     2     3     4
                                                                                           OMA (dBm)

CWDM4 Lane0 (1271nm) measured after ~-20ps/nm similar to worst-case dispersion on 800G-LR4 LWDM
Slightly lower baudrate than 113.4375GBd, expected to add some penalty on sensitivity



                                                        IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                       12
                                                                        Ethernet Task Force

## Page 13

Link budget of demonstration


     Tx demonstration liu_3dj_optx_01a_231019



                           Rx demonstration




Caveats on demonstrations:
  Tx TDECQ with 10km SSMF (not worst-case CD)
  Rx waterfall at 106.25GBd



Even though there hasn’t been a full 800G-LR4 module demonstration yet,
latest demos presented during last ECOC from multiple companies show
technical feasibility of meeting proposed Tx and Rx specs





                                                          IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                         13
                                                                          Ethernet Task Force

## Page 14

Summary


Baseline proposal for 800GBASE-LR4 has been presented


Initial module results give confidence on technical feasibility of the
 proposed specs





                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                   14
                                                                   Ethernet Task Force
