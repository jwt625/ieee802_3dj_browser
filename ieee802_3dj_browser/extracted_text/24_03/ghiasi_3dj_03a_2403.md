# nitial C2M Analysis on Select Channels with COM 4.3

## Page 1

Initial C2M Analysis on Select Channels with COM 4.3




                                               Ali Ghiasi
                                   Ghiasi Quantum LLC



                             IEEE 802.3dJ Task Force Meeting
                                     Denver, CO


                              March 11, 2024

## Page 2

Overview


 COM settings and configurations
 Highlights of Kareti and Weaver channels
 COM results at DER0=2E-5 with Eta0=1E-8 and 6E-9
     – Some results with DER0=2E-4
 COM results with increasing PCB loss
 Summary





Note of cautions: results provided here are based on just released COM 4.3 and C2M configuration is work in progress.





   A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            2

## Page 3

COM Key Settings


Analysis is preliminary based on recently released COM 4.3
   – COM configuration is preliminary
   –  After constraining the CTLE range the MMSE results are practically identical to LV-LMS, prior to constraining
      CTLE gDC MMSE had convergence issue and local search results were much worse than LV-LMS
   – MMSE local search compute time ~3-4/min per case, full search ~50 min per case
Key COM parameters
   – TX FFE configuration: 2 pre taps with one post, for configuration investigated pre/post taps were all 0
   – ASIC is 30 or 45 mm Package B (high loss)
   – CDR package 8 mm
   – Eta0=1E-8 and 6E-9 (considering CK Eta0=4.1E-8, dj C2M Eta0 shouldn’t be tighter than 1E-8)
   – DER0=2E-5, some results with 2E-4
   – gDC≤6 dB with g_DC_HP≤5 dB, total CTLE gain was ~ 6 dB
   – DFE max tap =0.75 (did not reach max except in case > 32 dB bump-bump loss after adding PCB loss)
   – RX FFE configuration: 5 pre taps and with total of (25, 30, 35, 40, 45, 50, 55, and 60) FFE taps.



     A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            3

## Page 4

COM Config File





A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            4

## Page 5

Channels for This Study


Kareti SL. No 8 and 10 channels             Weaver 9” OSFP channels vendor X and Y





                                                                          OSFP Vendor X



                                                                                SL. No 8
                                                                                SL. No 10





                                                                           OSFP Vendor Y





     A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            5

## Page 6

Highlighted Channel Parameters for This Study


Key difference between Kareti and Weaver channels are:
    – FOM ILD is much higher on Kareti channels
    – ICN is much higher on the Weaver OSFP vendor X channel.


 Channel                Trace     Channel IL (dB)    ICN (mV)   FOM ILD     ERL11     ERL22      IL b-b with PKG B 30     IL b-b with PKG B 45
                     Length (in)                                            mm+8mm CDR (dB)   mm+8mm CDR (dB)

  Kareti SL No 8      Unknown         17.9           1.37        0.147       16.8       15.9             26.4                   29.1


  Kareti SL No 10     Unknown         21.2           1.12        0.147       17.2       16.1             29.5                   32.2


 Weaver Vendor         9            15.7           1.83        0.080       21.5       15.3             24.5                   27.1
 “X” OSFP Tx7

 Weaver Vendor         9            16.1           1.03        0.074       21.8       15.8             24.6                   27.2
 “Y” OSFP Tx7





      A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                                                                                                                6

## Page 7

COM Results

Reducing Eta0 from 1E-8 to 6E-9 improves the COM by ~0.2 dB
Kareti SL No 8 with 45 mm package passes 3 dB COM for ≥ 45 taps, Kareti No 10 with 45 mm package
   doesn’t pass 3 dB COM even with 60 tap FFE
    –  Considering diminishing return increasing FFE taps, the higher loss Kareti channels require MLSE or terminating the FEC.

                   Kareti SL No. 8 and 10 Channels                           Weaver 9” OSFP Channels

     3.5                                                                                                                      4.5

     3.4

                                                                                                                      4.25
     3.3


     3.2
                                                                                                         4

     3.1

      3                                                                                                               3.75
     2.9                                                                                                                                                                   (dB)  (dB)
                                                                                                                             3.5
     2.8 COM                                                                                                                              COM
     2.7                                                                                                               3.25

     2.6
                                                                                                         3
     2.5


     2.4
                                                                                                                      2.75

     2.3

     2.2                                                                                                                      2.5
       25           30           35           40           45           50           55           60              25          30          35          40          45          50          55          60
                                           # of FFE Taps                                                                               # of FFE Taps

                  SL10 30 mm 1E-8      SL10 45 mm 1E-8      SL10 30 mm 6E-9      SL10 45 mm 6e-9      SL18 30 mm 1E-8      SL8 45 mm 1E-8
                                                                                                                                                                                             9in X 1E-8 30 mm      9in X 1E-8 45 mm      9in X 6E-9 30 mm      9in X 6E-9 45 mm
                  SL8 30 mm 6E-9       SL8 45 mm 6e-9       SL10 30 mm 1E-8      SL10 45 mm 1E-8      SL10 30 mm 6E-9      SL10 45 mm 6e-9
                  SL18 30 mm 1E-8      SL8 45 mm 1E-8       SL8 30 mm 6E-9       SL8 45 mm 6e-9                                                                                                  9in Y 1E-8 30 mm      9in Y 1E-8 45 mm      9in Y 6E-9 30 mm      9in Y 6E-9 45 mm

      A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                                                                                                                7

## Page 8

COM Results

Kareti channel COM results with addition of results for Kareti SL No 10 channel at DER0=2E-4
   – The more challenging Kareti channel SL No 10 now has COM > 4 dB even with 25 taps FFE!

                                              Kareti SL No. 8 and 10 Channels

                                                                       5




                                                                                    4.5




                                                                       4

                                                                                                                     (dB)
                                                                                    3.5
                                                                                       COM


                                                                       3




                                                                                    2.5




                                                                       2
                                                                          25           30           35           40           45           50           55           60
                                                                                                    # of FFE Taps


                                                                                                                  SL10 30 mm 1E-8                 SL10 45 mm 1E-8                 SL10 30 mm 6E-9                 SL10 45 mm 6e-9

                                                                                                                  SL10 30 mm 6E-9, DER0=2E-4      SL10 45 mm 6e-9, DER0=2E-4      SL18 30 mm 1E-8                 SL8 45 mm 1E-8

                                                                                                                 SL8 30 mm 6E-9                 SL8 45 mm 6e-9                  SL10 30 mm 1E-8                 SL10 45 mm 1E-8

                                                                                                                  SL10 30 mm 6E-9                 SL10 45 mm 6e-9                 SL10 30 mm 6E-9, DER0=2E-4      SL10 45 mm 6e-9, DER0=2E-4

                                                                                                                  SL18 30 mm 1E-8                 SL8 45 mm 1E-8                 SL8 30 mm 6E-9                 SL8 45 mm 6e-9

      A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                                                                                                                8

## Page 9

Impact of Increasing Channel Loss on COM
Use one of the best channel the Weaver 9” with vendor Y OSFP (lower ICN) to study loss impact
  on COM by adding (25, 50, 75, 100, and 125 mm) PCB loss to the channel
   – Results are for Eta0=1E-8 (with Eta0=6E-9 results will be better by ~0.15 dB).





                                                               4                                                                                                                   12




                                                                      3.75                                                                                                                   11




                                                                          3.5                                                                                                                   10




                                                                      3.25                                                                                                                  9

                                                                                                    (dB)                                                                                                                                                                                                                   (mV)                                                               3                                                                                                                  8
   Weaver 9” vendor X OSFP                    COM                                                                                                                                                               VEO
   Without any added PCB
                                                                      2.75                                                                                                                  7




                                                                          2.5                                                                                                                  6

  Kareti SL No. 8 and 10 Channels             2.25                                                                                                                  5
  Without any added PCB loss                                                                    DFE maxed at 0.75 for these case

                                                               2                                                                                                                  4
                                                                 26          27          28          29          30          31          32          33          34          35
                                                                                   Bump-Bump Loss (dB)

                                                                                              9" Y COM 40 Taps     9" Y COM 60 Taps      SL.10 COM 60 Taps     SL.8 COM 60 Taps

                                                                                              9" X COM 60 Taps     9" Y VEO 40 Taps      9" Y VEO 60 Taps       SL.8 COM 60 Taps
      A. Ghiasi                                                                                                                                                9                                                                             IEEE 802.3dJ Task Force

## Page 10

Summary

Some preliminary results from COM 4.3 with MMSE evaluating two sets of dj submitted C2M channels
   targeting 102.4T switches
   – Some results maybe slightly pessimistic (~0.1 dB) compared to be released COM 4.4
   – For the above channels TX FFE taps were all zero for nFFE+1TDFE receiver
C2M operating at DER0 of 2E-5 compared to KR at DER0 of 2E-4 adds about 2 dB of COM penalty
   – As the loss increases > 30 dB there is just not enough signal at the more strengthen C2M BER
   –  Increasing FFE taps beyond 40 taps adds cost with diminishing return for C2M
Solution space for practical FFE/DFE equalizers that operates at C2M DER0 of 2E-5 with > 30 dB of loss
   are limited
   – Even Weaver OSFP vendor Y OSFP (ILD=0.074, ICN=1.03 mV) with added PCB loss starting failing ~32 dB
   – Weaver 9” channels with Package B (9.5 dB) has bump-bump loss of 27.2 dB, so is there a reason to go
      beyond 30 dB loss considering option of not connecting longest package trace to longest PCB trace
Segmented FEC at DER0=2E-4 can offer 2+ dB of COM gain and will support 36+ dB bump-bump loss
It was brought up channel with skew may benefit increasing receiver pre-cursors from 5 to 6 taps
   –  Brief analysis of Weaver channels with 6 pre-cursors show negligible improvement <~0.02 dB
   –  Brief analysis of Kareti channels with 6 pre-cursors show ~0.25 dB COM improvement for 25 tap FFE and
       ~0.35 dB for 60 taps FFE receiver.





   A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                                                                                                             10
