# Updating the RINxOMA measurement method

## Page 1

Updating the RINXOMA
      measurement method
     Support for D1.0 comments #13-16, 518

                         John Johnson, Broadcom

                                 Piers Dawe, Nvidia
                        May 13, 2024





5/13/2024                                 P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_03a_2405                                     1

## Page 2

Supporters

• Greg LeCheminant, Keysight
• Guangcan Mi, Huawei
• Pavel Zivny, Tektronix
• Mark Kimber, Semtech
• Brian Welch, Cisco
• Ernest Muhigana, Lumentum
• Roberto Rodes, Coherent
• Ryan Yu, Innolight
• Nobuhiko Kikuchi, Hitachi




5/13/2024                                 P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_03a_2405                                     2

## Page 3

P802.3dj D1.0 comments on RINxxOMA
measurement





Comments #14, 15 and 16 are similar for clauses 181.8.11,
182.8.11 and 183.8.11.

•  While the commenters come at it from different directions, the problem is clear:
   The legacy RINxxOMA test methodology that has been in use since 10GbE is no longer
       supportable at 200G per lane and must be updated.
•  This contribution proposes a solution that addresses the concerns of both commenters.


 5/13/2024                                 P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_03a_2405                                     3

## Page 4

Problems with legacy RINXOMA measurement

• 50G and 100G PAM4, and prior, PMDs have specified the                                           RINXOMA
 measurement method of 52.9.6 (10GBASE-L), and this was continued in
  P802.3dj D1.0.
• The method of 52.9.6 specifies the use of a square wave signal and an RF
 power meter with 3dB bandwidth approximately equal to the signaling rate
• This method needs to be updated for 200G/L for several reasons:
     • The required O/E convertors, RF detectors and amplifiers with 3dB bandwidth > 112
    GHz are not readily available.
     • Some modules’ transmitters can’t be easily operated without modulation.
     • The RIN peak frequency for DMLs scales with the signaling rate, but DMLs were not
      widely adopted at 100G/L and will not be used at 200G/L.
     • The RIN peak frequency for CW lasers used for 200G/L is only ~10GHz. Specifying
      averaging out to the signal rate underestimates average RINXOMA.
     • Most (all) users have migrated to measuring          using noise histogram                                     RINXOMA
     measurements on the same oscilloscopes used for measuring PAM4 TDECQ.





5/13/2024                                 P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_03a_2405                                     4

## Page 5

D1.0 RINXXOMA measurement (Cl. 180 shown)

180.8.11 Relative intensity noise (RINxxOMA)
RINxxOMA, with “xx” referring to the value for optical return loss
tolerance in Table 180–7, shall be as defined by the measurement
methodology of 52.9.6 with the following exceptions:
— The optical return loss is equal to the value for Optical return loss
   tolerance in Table 180–7.
— Each lane may be tested individually with the sum of the optical
  power from all of the lanes not under test being below –30 dBm.
— The upper –3 dB limit of the measurement apparatus is to be
   approximately equal to the signaling rate (i.e., 106.3 GHz).
— The test pattern is according to Table 180–14.




5/13/2024                                 P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_03a_2405                                     5

## Page 6

52.9.6 RINXOMA measurement method





5/13/2024                                 P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_03a_2405                                     6

## Page 7

Proposed oscilloscope-based RINxxOMA
measurement
 • Use the same oscilloscope-
  based reference receiver as
  used for TDECQ measurement
  with xx dB applied back
  reflection at worst case
  polarization
 • Measure the RMS noise power
                                                                                                                                                   P3  of the 0 and 3 levels before                                                                                       N3
  equalization using the same                                                                           2 UI
  pattern and sampling locations
  as for OMAouter


                                                                                         2 UI
                      𝑁3 + 𝑁0 2/4                          P0                 N0
  𝑅𝐼𝑁𝑥𝑥𝑂𝑀𝐴= 10 log10                    𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟2 𝐵



For further reference on RINxOMA measurements, see: https://www.keysight.com/us/en/assets/7018-08468/application-notes/5989-5959.pdf

 5/13/2024                                 P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_03a_2405                                     7

## Page 8

Proposed text (with editorial license)

180.8.11 Relative intensity noise (RINxxOMA)
RINxxOMA, with “xx” referring to the value for optical return loss tolerance in Table 180–7, shall be
within the limit given in Table 180-7 when measured using the test pattern and sampling range
specified for OMAouter measurement in 180.8.4, but with applied xx dB optical reflection and the
reference receiver specified for TDECQ measurement in 180.8.5. The noise is measured before the
reference equalizer.
RINXXOMA is calculated as:

                                           𝑁3 + 𝑁0 2/4
                  𝑅𝐼𝑁𝑥𝑥𝑂𝑀𝐴= 10 log10                                       𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟2 𝐵
where:
•          = Relative Intensity Noise referred to optical modulation amplitude, measured with xx  RINxxOMA
  dB optical reflection,
•    = Optical noise power of the 3 level,  N3
•    = Optical noise power of the 0 level,  N0
• B = Low-pass bandwidth of filter of the reference receiver (Hz).



5/13/2024                                 P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_03a_2405                                     8

## Page 9

Additional editorial instructions

• Update the test pattern for RINxxOMA in Table 180-13 to be “4 or 6”,
 the same as OMAouter.
• Modify Figure 180-11 with noise as shown on slide 7. Change the
  description to:
    • Example power levels P0 and P3 for OMAouter measurement, and noise
      levels N0 and N3 for RINxxOMA measurement, from PRBS13Q test pattern.





5/13/2024                                 P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_03a_2405                                     9

## Page 10

Conclusion

• The proposed text on slide 8 is intended to satisfy P802.3dj D1.0
 comments #13-16 and #518 covering the following clauses, with
  editorial license:
    • 180.8.11
    • 181.8.11
    • 182.8.11
    • 183.8.11
• The authors believe that the proposed changes will improve
  standardization of RINxxOMA measurement for 200G/L PMDs across
 the industry, and will dissuade users from using alternate, non-
 standard test methods to get around the inherent limitations of the
 method of 52.9.6.





5/13/2024                                 P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_03a_2405                                    10

## Page 11

Thank You





5/13/2024                                 P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_03a_2405                                    11
