# 200G/L Technical Feasibility

## Page 1

200G/L Technical Feasibility

                       Brian Welch (Cisco)

                Vasu Parthasarathy (Broadcom)





                             IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  1

## Page 2

Contributors and Supporters

• Dirk Lutz (Eoptolink)                  • Sridhar Ramesh (Maxlinear)
• Mark Gustlin (Cisco)
• Jim Theodoras (HG Genuine)
• Piers Dawe (Nvidia)
• John Johnson (Broadcom)
• Vishnu Balan (Nvidia)
• Zvi Rechtman (Nvidia)
• Craig Thompson (Nvidia)




                                          IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                   2

## Page 3

Intentions

• Intent of this presentation is to explore (and hopefully establish)
  technical feasibility for 200G/L IMDD at 500m and 2km.
    • Exploration includes technical feasibility of both FECo and FECi.

• 10km is not considered except as a point of comparison for 500m and
 2km.
    • Although it is likely that much of the work here would indirectly bolster
     confidence in 10km performance.





                                          IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                   3

## Page 4

Overview

• Chapter I: Comparisons between 200G/L proposals
    • How do the proposed requirements compare across different 200G/L IMDD
     proposals?

• Chapter II: History of 100G/L
    • What were expectations of 100G/L when we adopted baselines?
    • How did 100G/L mature as products came to market?

• Chapter III: 200G/L measurements and analyses
    • What do 200G/L measurements say today?
    • How does this compare to 100G/L at the same point in task force?


                                          IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                   4

## Page 5

Chapter I
Comparisons between 200G/L proposals





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                   5

## Page 6

Comparisons between 200G/L proposals

• Optical performance requirements, for transmitter and receiver,
  generally get more stringent for longer reach standards. This is a
  function of:
    • Increased fiber plant loss and penalties
    • Mux/Demux loss for multi-wavelength solutions

• Taken together, the difference in optical requirements for 10km, 2km,
 and 500m proposal is considerable.
    • Up to 4.6 dB difference in receiver sensitivity specifications
    • Up to 3.7 dB difference in transmitter OMA specifications



                                          IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                   6

## Page 7

FR4/LR4 assumes 2dB loss for CWDM/LWDM Mux and Demux
                                                                           Compares baseline proposals from September Task Force Meeting
  Comparisons between 200G/L proposals

                                      Sensivity ↔ OMA for Different PMD Types - Removing MUX/DEMUX Losses
                                                                                                                                                                                                    3.9
   4
                                                                                                                                              3.3      0.6 dB
   3
                                                      3.0 dB     OMA           3.7 dB   2                                                                                                                               TP2 = 1.9
                                                                                              TP2 = 1.3
                                                                                        0.9
   1       TP2:
                                  0.2
(dBm) 0
Min
- -1
OMA
    -2
↔
Min -3                                                                                          TP3 = -3.2-                                 -2.9
                                                                                             -3.5
    -4Sensivity
    -5
                   4.6 dB                            4.0 dB                                                   -5.2                                TP3 = -5.5    -6         Sensitivity
                                                                                         2.3 dB
    -7        TP3:
                                                                                                                                                                                                                  -7.5
    -8
                 800G-DR4DR4                            800G-DR4-2DR4-2                            800G-FR4FR4                             800G-LR4LR4
          Total Δ = 8.3 dB              Total Δ = 7 dB               Total Δ = 2.9 dB
                                                IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                   7

## Page 8

What does this show?


                                                                                                                                                                          3.9
                                 4
                                                                                                                                     3.3
                                                                                                                0.6 dB
                                 3                                  OMA                                     3.0 dB
                                 2              3.7 dB                                                                                     TP2 = 1.9
                                                                                                              TP2 = 1.3                                                                                                 0.9                                                                       (dBm) 1   TP2:
                                                            0.2
                                           Min 0

              -
                                           OMA -1
Approx FECo sensitivity ↔ -2
                                                                -2.9                                                         TP3 = -3.2assuming ~1.5dB reductionMin -3 in
              -                                                             -3.5
net coding gain                -4
                                         -5                                                                                                                                Sensitivity        4.6 dB                       4.0 dB                                -5.2                          TP3 = -5.5                                                                                                                                Sensivity                                         -6
                                                                                                        2.3 dB                                         -7    TP3:
          FECi sensitivity for LR4                                                                                                                              -7.5
                                         -8
                                          DR4                         DR4-2                        FR4                          LR4
                                  Total Δ = 8.3 dB        Total Δ = 7 dB          Total Δ = 2.9 dB
     1st order assessment: If LR4 links are feasible using FECi, then shorter distances with relaxed link budgets should be
    feasible with FECo.




                                                IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                   8

## Page 9

Comparisons between 200G/L proposals

• Presently, the same FECi is proposed for all 200G/L PMD types.
     • The FECi SD net coding gain has been indicated to be around 1.5 dB
      (parthasarathy_3dj_01_2303.pdf)

• For reaches less than 10km, the relative relaxation in the receiver sensitivity (Rx Sens.)
  and link budget exceeds the additional 1.5 dB coding gain of the FECi.

         800G-LR4 vs                 Rx Sens       Overall Link budget difference
                                        difference (dB)           (TP2-TP3) [dB]

                       800G-FR4       ~2.3                      2.9

                     800G-DR4-2       ~4.0                   7

                      800G-DR4       ~4.6                      8.3

• Technical feasibility for 800G-LR4 with FECi indicates technical feasibility probable for all
  other 200G/L PMD types likely with FECo


                                          IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                   9

## Page 10

Chapter II
History of 100G/L





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 10

## Page 11

History of 100G/L

• Baseline for 400GBASE-DR4 (first 100G/L standard) was adopted in July
 2015

• Prior to adoption measurement results had been shared in
 way_3bs_01a_0115.pdf and conroy_3bs_01b_0515.pdf

• Measurements showed ~ 2-3 dB of sensitivity margin, ~1 decade of BER
 margin (see next slide)
     • Margin measured to unstressed sensitivity value; stressed margin would be higher.

• Considerable improvements in sensitivity and BER were achieved with
  production modules (following slides).



                                          IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  11

## Page 12

Evolution of 100G/L: Pre-Standard (2015)




                             3dB                                                                               ~ 2dB
          ~





                                                                                                                                                      ~ 1 Decade                                 ~ 1 Decade





       way_3bs_01a_0115.pdf                                    conroy_3bs_01b_0515.pdf
                                          IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  12

## Page 13

Evolution of 100G/L: Early 400G-DR4 Production

                                                                  2x400G-DR4 (2022)                 400G-DR4 (2020)

    1.E-02                                                                                                       1.E-02         ~ 6 dB
                      ~ 3.5 dB

    1.E-03                                                                                                       1.E-03


    1.E-04                                                                                                       1.E-04

                                                                 > 2 Decade
    1.E-05                                                                                                       1.E-05

BER 1.E-06                                                                                                                                BER 1.E-06


    1.E-07Pre-FEC                                                                                                                        ~ 6 Decade                                                                                                                                                                                                                                                                                                                                       Pre-FEC 1.E-07


    1.E-08                                                                                                                1.E-08


    1.E-09                                                                                                                1.E-09


    1.E-10                                                                                                                1.E-10


    1.E-11                                                                                                                1.E-11
          -13 -12 -11 -10  -9  -8  -7  -6  -5  -4  -3  -2  -1  0   1   2   3   4   5   6   7   8                                                                                                                    -11 -10  -9   -8   -7   -6   -5   -4   -3   -2   -1  0   1   2   3   4   5   6   7   8
                                          Input RX OMAouter (dBm)                                                                                                                                                 Input RX OMAouter (dBm)

                                                   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  13

## Page 14

Evolution of 100G/L: Early 400G-FR4 Production

                  400G-FR4 (2021)                                    2x400G-FR4 (2023)
                     ~ 2.5 dB
                                                                                                     > 3 dB
   1.E-02                                                                                                    1.E-02


   1.E-03                                                                                                    1.E-03


   1.E-04                                                                                                    1.E-04

   1.E-05                                                 > 2 Decade      1.E-05

BER 1.E-06                                                                                                                            BER  1.E-06
                                                                                                                        > 4 Decade

   1.E-07                                                                                                    1.E-07Pre-FEC                                                                                                                                                                                                                                                                                                                      Pre-FEC


   1.E-08                                                                                                    1.E-08


   1.E-09                                                                                                    1.E-09


   1.E-10                                                                                                    1.E-10


   1.E-11                                                                                                    1.E-11
          -13 -12 -11 -10  -9  -8  -7  -6  -5  -4  -3  -2  -1  0  1  2  3  4  5  6  7  8                 -11 -10  -9   -8   -7   -6   -5   -4   -3   -2   -1  0   1   2   3   4   5   6   7   8
                                         Input RX OMAouter (dBm)                                                                               Input RX OMAouter (dBm)


                                                  IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  14

## Page 15

Data from LightCounting Sept 2023 Report
                                                                                                                                            Note: LightCounting reports do not break out 800G-
                                                                                                                DR8 and 800G-DR4 volumes separately. Here all 800G
                                                                                                                            module volume is assumed 800G-DR8.
   100G/L Technology & Market Evolution


250,000,000.00                                                                                                                                                                            < 100%    100%



                                                                                                                                                                         90%


                                                                                                                                                                               < 78%200,000,000.00                                                                                                                                                              80%



                                                                                                                                                                         70%
 Year
150,000,000.00                                                                                                                                                       < 57%                        60%
 per                                                                                                                                                                                                                                                                                                                                                                                                                                                                     Share
 Lanes                                                                                                                                                                       50%

                                                                                                                                                        < 40% 100G100,000,000.00                                                                                                                                                              40%          Cumulative
 Total
                Baseline Adopted         Gen1 Production          Gen2 Production                      < 26%                                           30%
             Margin ~ 2 dB / 1 dec                               DR4 Margin ~ 3 dB / 2 dec   DR4 Margin ~ 6 dB / 6 dec

 50,000,000.00                                                                                                                                                              20%
                                                                                                                                  < 14%

                                                                                                                       < 7%                                                               10%
                                                                                                            < 3%
                                                                                                 < 2%                                                    < 0%       < 0%       < 0%       < 1%
          0.00                                                                                                                                                     0%
                  2015       2016       2017       2018       2019       2020       2021       2022       2023       2024       2025       2026       2027       2028       2029       2030
                                    Already Shipped                       Projection                 Extrapolated
                                                     IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  15

## Page 16

Learnings from 100G/L

• At the time of first baseline adoption at 100G/L, there were few
 experimental results, and those that did exist showed little margin.

• Since that time margin has expanded rapidly, with over 6 dB & 6
 decades of margin in more recent 100G/L optical modules

• Majority of the 100G/L market yet to come





                                          IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  16

## Page 17

Chapter III
200G/L measurements and analyses





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 17

## Page 18

From li_3dj_01a_230206.pdf

  Evolution of 200G/L: Pre-Standard (Feb 2023)




•  Earliest results showed feasibility
•  Lab bench results consistent with
   pre-standard 100G/L experiments
•  Narrow margins to error floors





                                                  IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  18

## Page 19

Evolution of 200G/L: Updated Pre-Standard (Nov 2023)

Early results from production-grade module with 8x100G to 4x200G DSP. Based on Monolithic 5nm CMOS
(BCM85821* and BCM85822*)



                                      Optical                                                             Optical
     OnChip                                      OnChip
                                Loopback                                                  Loopback
      Patgen                                          Patgen
                        0 0                                 0 0
                                                           Hamming             1 1                        1 1
                      4 Lane x      2 2                        Code +     4 Lane x      2 2
                       212.5G      3 3                             Interleaver   226.875G      3 3





              Test Setup: FECo                                                        Test Setup: FECi
   *https://www.broadcom.com/company/news/product-releases/61436

                                                 IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  19

## Page 20

Evolution of 200G/L: Updated Pre-Standard (Nov 2023)

• https://www.broadcom.com/company/news/product-releases/61436
• Two separate module designs: Integrated Laser Driver (ILD) and External Laser Driver (ELD)
       •  EML based module
       •  Code/rate compliant to the IEEE standard
• Ten-minute evaluation in loopback condition at both 212.5 and 226.875Gbps
       •  To arrive at performance limits: a) No crosstalk (single lane traffic) b) Room temperature c) Default OMA d) 11 tap TXFIR optimized for BER
         (while still getting acceptable TDECQ) e) Optical side only (no electrical interface) f) Single module result (randomly picked)
                                 227
                                                    Hamming                      DeInterleaver                                                                                                            KP4
                                    212.5

     Module Type           Rate        PreHamming        preKP4 BER      Max KP4 correction
                                        BER

          ELD                212.5             n/a                8e-9                  3

          ELD              226.875          < 3e-6              1.5e-11                2

            ILD                212.5             n/a                2e-9                  2

            ILD              226.875           <3e-6              7e-12                 2




                                                IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  20

## Page 21

Evolution of 200G/L: Updated Pre-Standard (Nov 2023)


                                227
                                                  Hamming                      DeInterleaver                                                                                                          KP4
                                  212.5

Power evaluation
• pj/bit results were in line with design targets
• Per optical lane power comparison:      approximately 20% lower than                                            P212.5G                                     P226.875G

Investigated possible low latency modes with ELD


        Rate              preKP4 BER         Max KP4 correction     Max KP4 correction (CI bypass)

        212.5                 7.98e-9                    3                    NA

       226.875               1.46e-11                   2                         4*

  *Note – About 2.5-3x increase in KP4 corrected bins was observed at higher preKP4 BER’s (~e-6/e-7) when CI is bypassed



                                                IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  21

## Page 22

Detailed Test Results




          FECo with ELD                                                          FECo with ILD





             FECi with ELD                                                                    FECi with ILD





                                          IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  22

## Page 23

Provided by Dirk Lutz (Eoptolink)

  Transmitter Testing

             800G-DR4 (ILD)                                                 1.6T-DR8 (ELD)                  2x800G-FR4 (ELD)

(FECo)
212G


(FECi)
227G





                                               IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  23

## Page 24

800G DR4 self loopback                                                                                                                         Provided by Dirk Lutz (Eoptolink)


                                                                           800GAUI-8                                                                                          Pattern              OSFP
                                                                                                                                                           800G OSFP DR4
                                                                            Gen/Check             EVB+BERT
   Four Channel Testing





RS Bin 4




                                                           800G OSFP DR4 BER result with Inner-FEC            800G OSFP DR4 BER result without Inner-FEC





                                                     IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  24

## Page 25

Provided by Dirk Lutz (Eoptolink)
  Module in Switch Testing                      Only FECo performance available at time of publication

    800G OSFP DR4 test results on TH5 port with self-loopback and without inner FEC enable (212G):





MAX RS(544,514) = BIN4

                                                     IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  25

## Page 26

Data from LightCounting Sept 2023 Report
                                                                                                            Note: LightCounting reports do not break
                                                                                                          out 800G-DR8 and 800G-DR4 volumes
                                                                                                                        separately. Data here is compiled from
                                                                                                              1.6T module forecasts (and faster)  200G/L Market Evolution


  900,000.00                                                                                                                                                                          < 100%     100%



                                                                                                                                                                      90%  800,000.00


                                                                                                                                                                      80%
  700,000.00


                                                                                                                                                                      70%
  600,000.00                                                                                                                                                    < 67%

Lanes500,000.00       Early Testing (02/23)                                                                                                                               60%

                                                                                                                                                                      50%                                                                                                                                                                                                                                                                                                                                                                                                                                                            Share200G           Margin ~ 2 dB / 1 dec
Total400,000.00                  Pre-Production Module (11/23)                                                                                                                                                                      40%
                    DR4 Margin ~ 5/7 dec (FECo/FECi)                                                            < 37%
  300,000.00                   Max KP4 Bin ~ 3
                                                                                                                                                                      30%


  200,000.00
                                                                                                                                                                      20%


                                                                                                                   < 13%
  100,000.00                                                                                                                                                                      10%


                                                                                            < 3%
        0.00               < 0%                  < 0%                  < 1%                                                                                                0%
                     2023                  2024                  2025                  2026                  2027                  2028                  2029                  2030
                                                        Projection                            Extrapolated

                                                  IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  26

## Page 27

Summary





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 27

## Page 28

200G/L is Technically Feasible

• History of 100G/L suggests that rapid improvements happen in the early
 phases of a new speed transition

• Early production grade parts are back from fabrication and testing has begun
    • Performance is consistent with current baseline proposals.

• The initial results provide excellent confidence that 200G lanes are
  technically feasible with both FEC modes (FECi and FECo)
    • Initial testing of 800G-DR4 shows > 5 decades of BER margin (max KP4 BIN ≤ 4)
    • Testing continues, including on 800G-FR4 modules.




                                                  IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  28

## Page 29

END





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 29
