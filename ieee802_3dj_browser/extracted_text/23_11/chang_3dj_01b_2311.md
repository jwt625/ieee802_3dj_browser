# Considering technical feasibility study of various 200G/L PMDs - Nov 2023 Update

## Page 1

Considering Technical Feasibility Study of Various
    200G/L PMDs - November 2023 update



Frank Chang, Source Photonics

Greg Le Cheminant, Keysight

Xiang Liu, Qirui Fan, Huawei

Roberto Rodes, Coherent


IEEE November 2023 Plenary Meeting


                                    Acknowledgment:

       We wish to thank Charlie Sun and Eric Mak (Source), Paul Brooks (Viavi), Fred Tang
           and Vasu Parthasarathy (Broadcom) for help on TDECQ, and RX measurements



                                                IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                 1
                                                                Ethernet Task Force

## Page 2

Introduction

• This presentation aims to establish technical feasibility for 200G/L IMDD at 2km and 10km

      •  Conduct various test validation based on real 800G pluggable modules implementing 200G/L EML optics

      •  In particular, this set of test results validate support the 800G-LR4 baseline described in rodes_3dj_01_2309 and the DGD
        tolerance reported in kuschnerov_3dj_optx_01_230829 and Liu_3bj_optx_01a_231019.

This presentation recaps the ECOC demo results with Liu_3bj_optx_01a_231019, and updates on the
  progress since the last meeting

    Recap ECOC demo results with more TECQ/TDECQ and more fiber tests

                Fiber dispersion tests with various fiber spools covering nominal 2km, 10.5km, 12.3km

    Test validations of DGD tolerance using

     Exploring FEC modes & linear reference equalizer

We propose to support specifications baseline for 800GBASE-FR4 2km and 800GBASE-LR4 10km with
  further refinements based on contributions from the Task Force



                                                  IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                   2
                                                                  Ethernet Task Force

## Page 3

800G-LR4 OSFP Transceivers at ECOC 2023


          800G-LR4 OSFP on-site demo test platform


                     113.4Gbaud (226.8Gb/s per channel)                                                           800G-LR4 Optical Spectrum
                         Transmitter Power:
                   ~11dBm total (or ~5dBm/channel)





                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                           3

## Page 4

800G-LR4 Test Setup at ECOC 2023





                                      IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                           4

## Page 5

800G OSFP LR4 LWDM Optical Spectra





                                                                800G LR4 LWDM





                                                                800G FR4 CWDM





                                     IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                           5

## Page 6

ECOC Live Demo (L3) @ ECOC 2023




 Pattern: SSPRQ

 TDECQ = 0.84dB

 FFE: 11 taps

 SER: 9.7E-3





                                  IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                           6
Slide no. 6

## Page 7

800G OSFP TECQ vs Ref Rx Equalizers at ECOC 2023


                                                   Measured TECQ on EML-based 800G-LR4 module @
                                                     113.4GBd and BER = 4.85e-3





                                      IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                           7

## Page 8

800G TECQ vs Ref Rx Equalizers @ 113.4GBd



                TECQ vs Rx FFE Taps(226G_SER=4.8E-4)

         4.5




         4.0




         3.5



                                                                                  CH1
         3.0
                                                                                  CH2                TECQ(dB)
                                                                                  CH3

                                                                                  CH4         2.5




         2.0




         1.5
           5            10            15            20            25            30

                                      Ref Equaizer FFE taps


    Note: FlexDCA FW V7.5 LSNR setting used for new LSNR (low signal to noise) feature in the
    advanced session of the TDECQ reference Rx.

                                      IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                           8

## Page 9

800G TECQ vs Ref Rx Equalizers @ 106.25GBd





                                      IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                           9

## Page 10

800G-LR4 “TDECQ-TECQ” as a Function of DGD @ 113GBd


           Measured with the 800G-LR4 pluggable         Previous results (kuschnerov_3dj_optx_01_230829)


                                   17-tap FFE                                         5-tap FFE
                           SER=9.7E-3
     at
           (dB)
                           TDECQ-TECQ



       The test results validate the DGD tolerance reported in kuschnerov_3dj_optx_01_230829.



                                        IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                          10

## Page 11

800G-LR4 “TDECQ-TECQ” – repeat DGD for 15-taps @ 113GBd





                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                          11

## Page 12

800G LR4 EML Typical Performance: AOP launching powers

Sample #1: TEC temp = 53C, EA = 0V

                        Lane 0 (mW)             Lane 1 (mW)          Lane 2 (mW)           Lane 3 (mW)
                              Ibias = 50mA                Ibias = 40mA             Ibias = 40mA              Ibias = 40mA
   After coupling              4.85                       4.5                     4.3                      4.9

   After UV Cure              4.45                       4.3                  4                       4.6

    Before Bake               2.78                       4.3                   3.18                     3.6

     Ater Bake                4.45                       4.2                  4                       4.6


Sample #2: TEC temp = 53C, EA = 0V

                        Lane 0 (mW)             Lane 1 (mW)          Lane 2 (mW)           Lane 3 (mW)
                              Ibias = 50mA                Ibias = 50mA             Ibias = 50mA              Ibias = 50mA
   After coupling
   After UV Cure                5.1                        5.4                  6                       6.8
    Before Bake              5                       5.18                     5.6                      6.5
     Ater Bake                                                                     5.6                      6.5                              5.06                       5.2


                                  IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                          12

## Page 13

800G OSFP LR4 Typical Performance @ B2B 113.4GBd





  L1                                           L2





   L3                                           L4





            Note: FlexDCA FW V7.5 LSNR setting used for new LSNR (low signal to noise) feature in the
            advanced session IEEEof theP802.3djTDECQ200 referenceGb/s, 400 Gb/s,Rx.800 Gb/s, and 1.6 Tb/s Ethernet Task Force                          13

## Page 14

800G OSFP LR4 Typical Performance @10.5km 113.4GBd





L1                                           L2





                                             L4 L3





                                  IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                          14

## Page 15

800G OSFP LR4 Typical Performance: B2B vs 10.5km 113.4GBd

   At BTB

    Lane        Wavelength (nm)    TECQ (dB)       Ceq (dB)        ER (dB)        RLM

    #1          1296                 1.49             0.36             4.632            0.946

    #2          1300                 1.21             0.28             4.299            0.985

    #3          1304                 1.27             0.32             4.437            0.970

    #4          1309                 1.22             0.21             4.659            0.973

   After 10km fiber

    Lane        Wavelength (nm)    TDECQ (dB)      Ceq (dB)        ER (dB)        RLM

    #1          1296                 1.80             0.19             4.702            0.920

    #2          1300                 0.97              -0.03            4.258            0.924

    #3          1304                 1.08             0.15             4.573            0.942

    #4          1309                 1.29             0.31             4.690            0.980


                                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                         15
                                                                          Ethernet Task Force

## Page 16

800G OSFP LR4 TECQ vs FFE tap number, L=0km (BTB) 106GBd





                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                          16

## Page 17

800G OSFP LR4 TECQ vs FFE tap number, L~10.5km 106GBd





                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                          17

## Page 18

Study on FEC Reqs for 106.25 vs. 113.4GBd, L=0km (BTB)




                               212G, BTB





                                                       FECi is                               226G, BTB           TDECQ ~ 4dB
                                            @SER=4.8E-4.  required.

                                       TDECQ~2dB
                                            @SER=9.7E-3.





                                      IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                          18

## Page 19

Study on FEC Reqs for 106.25 vs. 113.4GBd, L~10km




                          212G, 10km




                          226G, 10km
                                                  FECi is                                   TDECQ ~ 4dB
                                                                       required.                                           @SER=4.8E-4.

                                        TDECQ~2.3dB
                                           @SER=9.7E-3.

                                                                                                                     •  LWDM Lane0 (1295nm) measured after ~-
                                                                              20ps/nm equivalent to worst-case dispersion on
                                                                         800G-FR4 CWDM (1271nm)

## Page 20

Study of Worst-case fibers for L~10km fiber spools


              Originally worst-case fiber
                                                   10km spool#2
              for testing 400G LR8 10km
                                                                ~10.5km             (Lambda0 ~1320nm)




           10km spool#1

                ~10.5km



                                                   10km spool#3

                                                                 ~10.1km





                                      IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                          20

## Page 21

Study on worst case fibers @ 113.4GBd, L~12.3km

 Beyond IEEE802.3 worst-case fiber characteristics





                                      IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                          21

## Page 22

Validation on Key 800G-LR4 Baseline Specs


                                                     Baseline[1]              Test            Remark

            Transmitter Power/Channel         -0.9~5.5 dBm         ~5 dBm             Pass

                  Extinction ratio                 ≥3.5 dB              ~4.2 dB             Pass

                     OMAouter                  1.9~5.7 dBm          ~4.5 dBm            Pass

          TDECQ @SER=9.7E-3              ≤3.2 dB              ~2.3 dB                 Pass[2]

        TDECQ-TECQ (after 10.5km)[2]          ≤2.5 dB              ~1.3 dB                 Pass[2]

        TDECQ-TECQ at DGD=4 ps[3]         ≤0.7dB             <0.7dB             Pass


               [1]: rodes_3dj_01_2309;
               [2]: Measured near the worst-case CDQ limit specified as in [1].
               [3]: Assuming, conservatively, 2 extreme fiber DGD sections (e.g., out of M=4 sections).

        The test results support the 800G-LR4 baseline described in rodes_3dj_01_2309.

                                      IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                          22

## Page 23

Investigating Rx Performance
(Continued)





                                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                      23
                                                                      Ethernet Task Force

## Page 24

Investigating 800G LR4 (LWDM) BER Floor Performance





Ref. TX
Rx Sens
@ 106.25GBd





                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                          24

## Page 25

Investigating 800G LR4 (LWDM) BER Floor Performance


   Typical Rx sens curve as example, work still in progress





    Ref. TX
   Rx Sens
  @ 106.25GBd





                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                          25

## Page 26

Investigating 800G LR4 (LWDM) BER Floor Performance





Self loopback
@ 113.4GBd
With Tx/Rx Xtalk





                                        IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                          26

## Page 27

Investigating 800G LR4 (LWDM) BER Floor Performance





Self loopback
@ 113.4GBd
(single lane
with no xtalk)





                                        IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                          27

## Page 28

Investigating 800G FR4 (CWDM4) BER Floor Performance





 Self loopback
@ 107.91GBd
 With Tx/Rx xtalk





  SNR ~ 20.5dB
  Expect ~ 1E-7




                                         IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                          28

## Page 29

Conclusions

   Based on real 800G-LR4 pluggable modules, we have conducted the
          first test validation on the transmitter power, extinction ratio, OMA,
     TECQ, TDECQ with DGD and worst case fibers.

   The first set of test results validate the DGD tolerance reported in
       kuschnerov_3dj_optx_01_230829, and support the 800G-LR4 baseline
       described in rodes_3dj_01_2309.

    It is also found that FECo only is insufficient, so FECi is required for
        either 2km or 10km by similarity in terms of dispersion tolerance.
            Pre FEC BER threshold makes major differences in estimating TDECQ.

                 Thankyou!


                                      IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                          29

## Page 30

Backup slides:
Baseline Proposal for 800GBASE-LR4
by rodes_3dj_01_2311





                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                   30
                                                                   Ethernet Task Force

## Page 31

Transmit Characteristics

Description                                                         800G-LR4 proposal    Unit

Signaling rate, each lane (range)                                          113.4375          GBd                                                                          Receive Characteristics

Modulation format                                         PAM4                                                                                                                         Description                                                     800G-LR4 proposal     Unit

                                                                       1294.6 to 1296.6
                                                                                                                                   Signaling rate, each lane (range)                                      113.4375           GBd
                                                                       1299.1 to 1301.1
Lane wavelengths (range)                                                 nm
                                                                       1303.6 to 1305.6                          Modulation format                                      PAM4
                                                                       1308.1 to 1310.1
                                                                                                            Lane wavelengths (range)                                            1294.6 to 1296.6     nm
Side-mode suppression ratio (SMSR), (min)                               30                dB                                                                                     1299.1 to 1301.1
                                                                                                                                                                                   1303.6 to 1305.6
Total average launch power (max)                                            11.5             dBm
                                                                                                                                                                                   1308.1 to 1310.1
Average launch power, each lane (max)                                         5.5             dBm
                                                                                              Damage threshold, each lane                                              6.5              dBm
Average launch power, each lane (min)                                            -0.9             dBm
                                                                                                              Average receive power, each lane (max)                                   5.5              dBm
Outer Optical Modulation Amplitude (OMAouter), each lane (max)              5.7             dBm
                                                                                                              Average receive power, each lane (min)                                     -8               dBm
Outer Optical Modulation Amplitude (OMAouter), each lane (min)
for TDECQ <1.4 dB                                                             1.9             dBm                 Receive power (OMAouter), each lane (max)                               5.7              dBm
for 1.4 dB ≤ TDECQ ≤ 3.9 dB                                           0.5+TDECQ        dBm
                                                                                                                           Difference in receive power between any two lanes (OMAouter) (max)      3.3                 dB
Difference in launch power between any two lanes                         3                 dB
                                                                                                                        Receiver reflectance (max)                                              -26                 dB
Transmitter and dispersion eye closure for PAM4 (TDECQ), each lane (max) *     3.9                dB
                                                                                                                        Receiver sensitivity (OMAouter), each lane (max)
Transmitter eye closure for PAM4 (TECQ), each lane (max)                       3.2                dB                                                                                                                                    for TECQ <1.4 dB                                                             -5.5              dBm
                                                                                                                                    for 1.4 dB ≤ TECQ ≤ 3.9 dB                                                    -6.9 + TECQ         dBm|TDECQ-TECQ| (max)                                                          2.5                dB

Over/under-shoot (max)                                              22            %                    Stressed receiver sensitivity (OMAouter), each lane (max)                   -3               dBm

Transmitter power excursion (max)                                             3.1                                         Conditions of stressed receiver sensitivity test:

Extinction ratio, each lane (min)                                                3.5                dB                    Stressed eye closure for PAM4 (SECQ), lane under test *                    3.9                 dB

Transmitter transition time (max)                                       13                   ps                OMAouter of each aggressor lane                                         1.3              dBm

Average launch power of OFF transmitter, each lane (max)                      -16             dBm            *Measured with a 17-tap FFE reference equalizer

                                                                                  dB/H
RIN15.6OMA (max)                                                         -139                                                                                                            z

Optical return loss tolerance (max)                                           15.6               dB

Transmitter reflectance (max)                                                -26                dB
*Measured with a 17-tap FFE reference equalizer                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s                                                                                                                                         31
                                                                          Ethernet Task Force

## Page 32

Link Power Budget
                                                                                                                               800G-LR4Tx & Rx specs                                                                Parameter                                            Unit
                                                                                                                                           proposal

                                                                                Power budget (for maximum TDECQ)                  11.3         dB

                                                                                                    Operating Distance                        10        km

                                                                                             Channel insertion loss                           6.3          dB

                                                                        Maximum discrete reflectance                      -35          dB

                                                                                                Allocation for penalties (for maximum TDECQ) *             5          dB

                                                                     *DGD=0.7dB and MPI= 0.4dB , kuschnerov_3dj_optx_01_230829 ,kuschnerov_3df_02a_221012

                                                               Transmitter compliance channel specifications

                                                                                                                  Dispersion
                                                                                                            Max mean DGD
                                                                             Minimum*            Maximum*

                                                                                                     -19.88 ps/nm               +3.22 ps/nm                0.8 ps

                                                                                  * For maximum and minimum wavelengths allowed by the wavelength plan.

                                                                 Fiber optic cabling (channel) characteristics

                                                                                                      Description             800GBASE-LR4      Unit

                                                                                       Channel insertion loss (max)             6.3               dB

                                                                                                          Positive dispersion (max)              3.22              ps/nm

                                                                                             Negative dispersion (min)             -19.88             ps/nm

                                                                            DGDmax                    4                   ps


                                                          IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                         32
                                                                          Ethernet Task Force

## Page 33

CDq min/max proposal

              liu_3dj_01a_2307                                     kuschnerov_3df_02_221012





We propose to use CDminQ= -19.88ps/nm and CDmaxQ = 3.32ps/nm. This corresponds to fiber segmentation M=4
and correlation between the different segment.
This CDq range is expected have < 2dB penalty in Rx Sensitivity even with a linear receiver



                                                         IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                       33
                                                                        Ethernet Task Force
