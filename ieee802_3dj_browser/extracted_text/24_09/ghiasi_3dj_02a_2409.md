# Normalized TDECQ Reference Equalizer Tap Limits

## Page 1

Normalized TDECQ Reference Equalizer Tap Limits
                       Addressing comments: 68, 79, and 96




                               Ali Ghiasi – Ghiasi Quantum/Marvell
                                       Eric Bernier – Huawei
                            Guangcan Mi – Huawei
                            Rangchen Yu - Innolight
                           Frank Chang – Source Photonics
                                   Chris Cole – Coherent
                                 Pavel Zivny – Tektronix



                                 IEEE 802.3dj Task Force
                                    Interim Meeting
                               Hamburg


                              September 16, 2024

## Page 2

List of Supporters


Roberto Rodes – Coherent.





A. Ghiasi, et. al.                                                         IEEE 802.3dj Task Force                                                            2

## Page 3

Overview


Currently adopted FECo tap limits
TECQ tap values for FECo and FECi transmitter
   – Absolute taps
   – Pre/post taps normalized to main
Current and proposed tap limits
Summary
Backup
   – Background on TDECQ equalizer
   –  Is there a benefit to control the tap weight so tightly
   – Typical C2M equalizer tap weights
   – TECQ FECo vs FECi data.





A. Ghiasi, et. al.                                                         IEEE 802.3dj Task Force                                                            3

## Page 4

Adopted 802.3dJ TDECQ Tap Weight

TDECQ tap weights were based on welch_3dj_01_2405 proposal with fixed 3 pre-cursors
   – Table below show tap weights adopted per comments 324 and 325 but taps C(±1) are TBD.





                                                TBD
                                                 TBD





A. Ghiasi, et. al.                                                         IEEE 802.3dj Task Force                                                            4

## Page 5

FECo and FECi TECQ Data (Absolute Values)
  Original tap positions and after aligning all the main to tap #5 (4 pre-cursors)
     – Main position for the data shown varied from tap #3 to tap #9
     – Forcing all transmitters to a fixed 3 pre-cursors will result in some TECQ penalty!

                     1.6                                                                                         1.6

                     1.4                                                                                         1.4

                     1.2                                                                                                                 1.2

                     1.0                                                                                                                 1.0

                     0.8
                                                                                                                 0.8Weight                  0.6                                                                                                                                                                                                        Weight                  0.6
Tap                     0.4                                                                          Tap                                                                                                                 0.4
                     0.2TECQ                                                                                                                                     TECQ                  0.2
                     0.0
  -4    -3    -2    -1   0    1    2    3    4    5    6    7    8    9   10   11                      0.0
                      -0.2                                                                                                  -4    -3    -2    -1   0    1    2    3    4    5    6    7    8    9   10   11
                                                                                                                        -0.2
                      -0.4
                                                                                                                        -0.4
                      -0.6
                                Taps #                                                                                                                        -0.6
       FECoA         FECoB         FECoC         FECoD          FECiA           FECiB           FECiC                                     Taps #
        FECiD          FECoE          FECoF         FECoG         FECoH          FECoI           FECoJ
                                                                                                            FECoA        FECoB        FECoC        FECoD         FECiA          FECiB          FECiC
                                                                                                                        FECiD         FECoE         FECoF        FECoG        FECoH         FECoI          FECoJ
          A. Ghiasi, et. al.                                                         IEEE 802.3dj Task Force                                                            5

## Page 6

FECo and FECi TECQ Data (Pre/Post Taps Normalized to Main)

Original tap positions and after aligning all the main to tap #5 (4 pre-cursors)
   – Main position for the data shown varied from tap #3 to tap #9
   – Forcing all transmitters to a fixed 3 pre-cursors will result in some TECQ penalty!





     A. Ghiasi, et. al.                                                         IEEE 802.3dj Task Force                                                            6

## Page 7

Minimum # of Pre-Cursor Taps
Two transmitters on previous page that # of pre-cursors were highest shown below
   – Even though FECoC TX optimized with 6 pre-cursors and FECiD TX with 8 pre-cursors a forced 3 tap
       pre-cursors should have negligible TDECQ penalty.

                                                          1.6

                                                          1.4

                                                          1.2

                                                          1.0

                                                          0.8
                                                                    Weight                        0.6
                                  Tap                                                          0.4
                                             TECQ                        0.2

                                                          0.0
                                    -4     -3     -2     -1    0     1     2     3     4     5     6     7     8     9    10    11
                                                              -0.2

                                                              -0.4

                                                              -0.6
                                                                 Taps #

                                                                          FECoC                                           FECiD

     A. Ghiasi, et. al.                                                         IEEE 802.3dj Task Force                                                            7

## Page 8

Current vs Proposed Tap Limit
Same FECo limit applies to FECi tap weight
    –  Given the capability of DSP and negligible cost there is no reason to tightly control the taps where good transmitter
      may fail and complicate the TDECQ procedure
    –  Current tap limits are for normalized to main=1 with 3 pre-cursors (** main tap aren’t normalized and show the range)
    –  Proposed tap limits are normalized illustration below is for 3 pre-cursors (see next page how the main tap varies).

                                                                                        802.3dj TDECQ Tap Limits with C(±1)=-0.4 for Illustration
                                                                                                     2.5                * These taps are currently TBD
                                                                                                     2.3
                                                                                                     2.1
               *                                                                            1.9
                                                                                                     1.7
               **          **           **           **               1.5
               *                                                                            1.3
                                                                                                     1.1
                                                                                                     0.9                                                                                                                                                                                                                   Weight                                                                                                     0.7
                                                                                                         Tap 0.5
                                                                                                     0.3
                                                                                                     0.1
                                                                                                            -0.1
                                                                                                            -0.3
                                                                                                            -0.5
                                                                                                            -0.7
                                                                                                            -0.9
                                                                                        1        3        5        7        9       11       13       15
                                                                                                        Tap
                  Blue indicate taps are the same
                  Keeping tail tap small does offer some power saving.                      Current FFE(-Limit)     Current FFE(+ Limit)     Proposed FFE(-Limit)     Proposed FFE(+ Limit)
     A. Ghiasi, et. al.                                                         IEEE 802.3dj Task Force                                                            8

## Page 9

Summary
Having some tap limits for DJ TDECQ equalizer would be an improvement over 802.3bs/cd where
   tap weight can be very large as long equalizer has unity gain
   – Previously only 802.3db limited tail taps C(7)≤±0.3, C(8)≤±0.2, C(9) ≤ ±0.1)
   – 802.3bs/cd/db all allow main tap to have limited float instead of having fix # of pre-cursors
Current TDECQ oscilloscope tap optimization doesn’t consider tap weights for convergence
   –  If tap weight are set very tight current ~ 3s TDECQ convergence time may significantly increase
Recommendations on tap weight for FECo and FECi
   – Reduce main tap range from 0.9-2.5 to 0.9-2.2
   – Relax tap weight per limits on page 12
   – Pre-cursors taps
           • Option I – stay with fixed 3 pre-cursors
           • Option II - Main tap position vary from tap #3 to tap #7 (as illustrated on page 12 and 13) allowing the equalizer
            to have 2 to 6 pre-cursors taps
Given similar DSP/Eq that will be used for both C2M and optical DSP/Eq there is room even for
   further tap weight relaxation
   – Given the DSP capability with somewhat relaxed tap limit then we wouldn’t need to have different tap
      weight limit for DR, FR, FR4, and LR4 PMDs – for BS/CD PMDs there were no limits on tap weights!

      A. Ghiasi, et. al.                                                         IEEE 802.3dj Task Force                                                            9

## Page 10

IEEE
                                                                                     802.3dj
                                                 Task
                                                             Force


           Thank you!





A. Ghiasi, et. al.                                                                                                                                                10

## Page 11

Backup slide


Normalized FFE taps results in OMA loss which may complicate the TDECQ procedure
   – As long as equalizer DC loss is constrained then it doesn’t matter for the hardware DSP/equalizer.





A. Ghiasi, et. al.                                                         IEEE 802.3dj Task Force                                                           11

## Page 12

802.3bs/cd and 802.3db Equalizers

TDECQ 50G/100G SMF and 50G MMF equalizers in the 802.3bs/cd is
   – 5 tap T-spaced (FFE), where the sum of the equalizer tap coefficients is equal to 1. Tap 1, tap 2, or
       tap 3, has the largest magnitude tap coefficient, which is constrained to be at least 0.8.
           •  Implies TDECQ equalizer having 0, 1, or 2 pre-cursor
           • With sum of tap coefficient=1 implies the FFE has no gain/loss
           • Any combination of pre or post tap weight that satisfy unity gain is acceptable.
TDECQ 100G MMF equalizers in the 802.3db
   – 9 tap T-spaced (FFE), where the arithmetic sum of the equalizer tap coefficients are equal to 1.
      Tap 1, tap 2, tap 3, or tap 4 has the largest magnitude tap coefficient, which is constrained to be
       at least 0.8. In addition 802.3db limits absolute value of C(7)<0.3, C(8)<0.2, and C(9)<0.1
           • Mandates TDECQ equalizer having 0, 1, or 2 pre-cursor
           • With sum of tap coefficient=1 implies the FFE has no DC gain/loss
           • Any combination of pre or post tap weight that satisfy unity gain is acceptable.




A. Ghiasi, et. al.                                                         IEEE 802.3dj Task Force                                                           12

## Page 13

Typical 802.3dj C2M FFE Taps

Channel for the example illustrated below is Kareti SL No 10 with 32 dB bump-bump loss
    – COM FFE uses normalized FFE taps and for this channel result in 12.57 dB of signal loss (unlike 802.3bs/cd/db TDECQ
        equalize that have unity gain)
    –  Similar SerDes/DSP expect to handle at least ± 0.8 for taps near the main
    –  To satisfy TDECQ equalizer unity gain as in 802.3bs/cd/db with strong 1st pre/post cursors the main tap typically ~1.6.
                                    C2M FFE/DFE Taps (FFE Gain=-12.57 dB)

                                      1.2

                                 1

                                      0.8

                                      0.6

                                      0.4

                                      0.2                                                                          Weight
                                 0
                                     Tap                                        -0.2

                                        -0.4

                                        -0.6

                                        -0.8

                                         -1
                                            -6      -4      -2     0     2     4     6     8     10    12    14    16    18
                                                                   Tap

                                                                                                  FFE      DFE
        A. Ghiasi, et. al.                                                         IEEE 802.3dj Task Force                                                           13

## Page 14

Current 802.3dj Tap Range

TDECQ pre/post cursors taps are relative main tap in percentage
   – For Main tap of 1.4 which is typical for the measured data in this contribution and a C(±1)=0.4 currently
     TBD some of the transmitter require tap C(1) >0.56 (40% of main).





    A. Ghiasi, et. al.                                                         IEEE 802.3dj Task Force                                                           14

## Page 15

Is there an Advantage to Tightly Limit the Taps

Having some tap limits on the tail taps does have small power advantage
   – Tap weight should be compared in the context of ADC resolution which is ~0.02
   – FFE tap limit should be determined based on worst case optics response given limited power
      advantage reducing tap weights!





                                                                    Smaller tail taps does have slight power advantage





A. Ghiasi, et. al.                                                         IEEE 802.3dj Task Force                                                           15

## Page 16

FECo vs FECi Tap Weight

  FECo and FECi equalizer tap weights are very similar and may have the same limit.

                              FECo                                                              FECi
                     1.6                                                                                          1.6

                     1.4                                                                                          1.4

                     1.2                                                                                          1.2

                     1.0                                                                                          1.0

                     0.8                                                                                          0.8
Weight                  0.6                                                                                                                                                     Weight                   0.6
Tap                                                                                                  Tap                     0.4                                                                                          0.4
TECQ                  0.2                                                                                                    TECQ                   0.2

                     0.0                                                                                          0.0
  -4    -3    -2    -1    0    1    2    3    4    5    6    7    8    9   10   11    -4    -3    -2    -1    0    1    2    3    4    5    6    7    8    9   10   11
                      -0.2                                                                                                -0.2

                      -0.4                                                                                                -0.4

                      -0.6                                                                                                -0.6
                                   Taps #
                                                                                                              Taps #

           FECoA   FECoB   FECoC   FECoD    FECoE    FECoF   FECoG   FECoH    FECoI    FECoJ                                                      FECiA    FECiB    FECiC    FECiD

         A. Ghiasi, et. al.                                                         IEEE 802.3dj Task Force                                                           16

## Page 17

How to Define TDECQ Equalizer with Varying Main Position

The # of pre-cursors for the data in this
   contribution varied from 2 to 8 taps
    –  IEEE 802.3bs/cd/db all allowed main tap
        position to vary
                                                                     *            **    –  Given IEEE 802.3dj TDECQ equalizer is only 15
        taps to better fit the data recommend main tap
        position to vary from tap 3 to 7 (2 to 6 pre-
         cursors)
                                                                                                *             **              • COM C2M analysis indicate 5-6 pre-cursors taps
              are needed
    –  Table illustrates main tap varying from tap #3 to
        tap #7
    – When main tap moves to left additional tail taps
         limits to ±0.1 and when main tap shifts to the
         right additional pre-cursors taps limited to ±0.15
    –   If preferred to go with fixed main position, for
       most of data in this contribution 3 fixed pre-
        cursors expect to have negligible TDECQ penalty.
                                                                    Highlighted cell indicate range of main tap.
                                                                      *C(-1)=-0.6 over range of main may have value of -0.48 to 1.32.
                                                                  **C(-1)=0.2 over range of main may have value of 0.16 to 0.44.
     A. Ghiasi, et. al.                                                         IEEE 802.3dj Task Force                                                           17
