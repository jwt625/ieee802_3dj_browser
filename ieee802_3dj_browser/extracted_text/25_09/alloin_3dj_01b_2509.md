# OMAouter definition ambiguity

## Page 1

OMAouter definition ambiguity
           Addressing comments #171, 172, 173, 181 of IEEE 802.3 dj draft 2.1


        Laurent Alloin, Amitkumar Mahadevan, Karen Liu
                  Nubis Communications





IEEE 802.3dj                                                                                                                                                                            1

## Page 2

Summary

        -  Addressing comments #171, 172, 173, 181 against IEEE 802.3 dj draft 2.1
        -  The comments (same but for multiple PMDs) are that more explicit
         specification is needed for OMA measurement used for TDECQ; the
       proposed solution is to measure at input of FFE
        -  This presentation digs further into the gap of OMA measurement for TDECQ
       and identifies a discrepancy in OMA definitions existing in the link budget
        calculation and the one used in the TDECQ / TECQ penalty estimate
        -  This discrepancy is shown to be able to cause significant variation in OMA-
      TDECQ that disappears if a consistent definition is used. The proposed
        solution in the original comment is one of these consistent definitions that
       would make OMA-TDECQ more consistent.





  IEEE 802.3dj                                                                                                                                                                            2

## Page 3

Outline

        -  IEEE definitions of OMAouter
          for ER
          for TDECQ estimate
        - Which OMA for OMA – TDECQ metric in link budget?
        -  Example of discrepancy between OMAouter
        -  Source of discrepancy:
                     -  Impact of FFE normalization
                     -  step response difference
                     -  OMAouter and signal variance difference
        -  Possible reconciliations
        -  Effect of DFE tap in TDECQ reference receiver
        - Summary / proposal





  IEEE 802.3dj                                                                                                                                                                            3

## Page 4

ER, OMA measurements



  OMAouter is measured
  “before the reference
  equalizer”





  IEEE 802.3dj                                                                                                                                                                            4

## Page 5

TDECQ measurement




  For TDECQ, OMAouter is
  measured “on the
  equalized signal”





  IEEE 802.3dj                                                                                                                                                                            5

## Page 6

Link budget: OMA-TDECQ


For Link budget calculation, it
is ambiguous whether the
OMAouter considered is
measured “before the
reference equalizer” or “on the
equalized signal”

Since OMAouter-TDECQ is
understood as the “usable”
OMA of the TX as seen by the
reference RX, both quantities
need to be defined
consistently.




     IEEE 802.3dj                                                                                                                                                                            6

## Page 7

Example of discrepancy between OMAouter
                                            Module                        #1         #2       #3
3 modules characterized with             Txpower                         4.17        4.10      4.05       dBm
different OMAouter/ER “before           OMAouter                       3.18        3.27      3.32       dBm
                                             ER                               3.66        3.81      3.91        dBthe reference equalizer” or “on
                                          TDECQ                           1.83        2.33      2.97         dBthe equalized signal”
                                            OMAouter-TDECQ                1.35        0.94      0.36       dBm
                                     OMAEq                          2.59        3.24      3.86       dBm⇒1 dBm of OMAouter-TDECQ
                                             EReq                            3.15        3.79      4.52         dB   difference, as currently
  defined                            OMAEq -TDECQ                   0.76        0.91      0.89       dBm
                                        TDECQmod                       2.42        2.35      2.43         dB⇒Consistent definitions lead to
   difference <0.2dBm                    OMAouter-TDECQmod            0.76        0.91      0.89       dBm
                                            Rxpower @ sensitivity             -4.96        -4.96      -4.96      dBm
                                          RX OMAouter @ sensitivity        -5.88        -5.80      -5.74      dBm⇒1.2dB of difference of TDECQ
⇒closer to 0.2dB after                    BER                           1.69E-04    1.52E-04  1.43E-04
  normalization to “un-         With 𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒=  𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜 defined at equalizer output,
                                and 𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑚𝑚𝑚𝑚𝑚𝑚= 𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇 w/ 𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒=  𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜  equalized OMAouter”
                                                        If 𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒=  𝐺𝐺  ∗𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜 , a scaled version of 𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜,⇒Similar sensitivity
                                                                                          𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒         𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒               𝐺𝐺∗𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜               𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜           𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜                                            in linear terms :                                          =                                                    =                                                                 =                                                                            =                                                                                         𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇                                                                                                                                                                                            𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑄𝑄𝑚𝑚𝑚𝑚𝑚𝑚                                                                                                    (                                                                                                                                                   𝐺𝐺∗𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜 ∗1                                                                                                                            (                                                                                                                                                                                            𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜 ∗1                                                                                 (                                                                                                                𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒 ∗1                                                                                            6          𝑄𝑄𝑡𝑡𝑅𝑅)        6         𝑄𝑄𝑡𝑡𝑅𝑅)               7    IEEE 802.3dj                                                               6      𝑄𝑄𝑡𝑡𝑅𝑅)

## Page 8

Source of discrepancy: impact of FFE normalization
                                               𝐺𝐺  ∗𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜 , a scaled version of 𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜,                           If 𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒=

                                       FFE                                                        𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒≠𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜                                                                                                         𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒= 𝐺𝐺∗𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜,
                               R                                                                        𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇

                     𝜎𝜎                                                                                                                            𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇 penalty  R is noise              to be added at input to FFE to achieve target BER wrt. 𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒 yielding

                                                                                                         𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒= 𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜,
𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜                              FFE/G
                                                                                                                                                                                                                    𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜   1
                                                                                                                  𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑚𝑚𝑚𝑚𝑚𝑚=        ∗                                                                                                              6            𝑄𝑄𝑡𝑡𝑅𝑅                               R
                                                                                                                          𝜎𝜎                                                                            to be added at input to FFE to   If FFE is normalized by G, such that now 𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒= 𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜, R is still noise
  achieve target BER wrt. 𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒= 𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜 , yielding 𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑚𝑚𝑚𝑚𝑚𝑚 penalty

                                                                                                                                                                                                                                  , 𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇),  With (𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒                    −𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇) = (𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜 − 𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑚𝑚𝑚𝑚𝑚𝑚) => normalization of FFE affects the pair (𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒
  but not their difference!
                 IEEE 802.3dj                                                                                                                                                                            8

## Page 9

FFE tap power normalized to unity?
      We let equalizer reconstruct the 𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒, and expect it to be a close version of 𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜,

                                                          𝐶𝐶𝑒𝑒𝑒𝑒= 0
                                          FFE”                                                        𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒′ ≅𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜                                                                                                                                   𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇
                               R

                           𝜎𝜎                                                                                                                                 𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇 penalty, but  R is still noise                  to be added at input to FFE to achieve target BER wrt. 𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒 yielding
  now 𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒 is the reconstructed OMA at the output of the equalizer truly representing the Transmitter and expected
    closer to 𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜 !
                                             Module                   #1          #2          #3
                                               Txpower                    4.17          4.10          4.05      dBm• OMAeq is the OMA of an
   equivalent ideal PAM4 TX, no BW       OMAouter                  3.18          3.27          3.32      dBm                                                                                                IEEE
   limitation (i.e. CEQ=0) that has          ER                          3.66          3.81          3.91       dB                                                                                                   802.3dj
                                           TDECQ                      1.83          2.33          2.97       dB  same variance as the TX for this                                                                                             Rev2.1                                             OMAouter-TDECQ           1.35          0.94          0.36      dBm   application
                                         TDECQmod                  2.42          2.35          2.43       dB                                                                                        Option B
                                            OMAouter-TDECQmod       0.76          0.91          0.89      dBm• OMAeq-TDECQ is the correct TX
                                       OMAEq                     2.67          2.68          2.67      dBm  performance metric
                                              EReq                       3.27          3.28          3.27       dB     Option                                           TDECQ                      1.68          1.63          1.72       dB
                 IEEE 802.3dj                                                                                                                                                                            9                                                                 D                                       OMAEq -TDECQ             0.98          1.05          0.95      dBm

## Page 10

Power normalization at input to FFE ?
  Let us normalize the power of the input to the equalizer to that of an ideal PAM4 signal of amplitude +/-1
  and variance 5/9 and let us consider the output target level of the equalizer to be +/- 1, +/-1/3
                                                                     𝐶𝐶𝑒𝑒𝑒𝑒≠0                        +1
                                                        Var = 5/9                                     +1/3                                   X               FFE””𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜                                                                                         -1/3
                                                                               +1
                                            fac
                                                                                  𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒 is the equivalent OMA of an ideal PAM4 of variance 5/9                                               𝑂𝑂𝑂𝑂𝑂𝑂𝑒𝑒𝑒𝑒≅𝑂𝑂𝑂𝑂𝑂𝑂𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜𝑜
                                                       𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇𝑇         referred back to the actual TX signal power, but w/o 𝐶𝐶𝑒𝑒𝑒𝑒
                                                     adjustment
• OMAeq is the OMA of an
   equivalent PAM4 TX with BW                                                                                                IEEE
   limitation (𝐶𝐶𝑒𝑒𝑒𝑒≠0) equivalent in                                                                                                   802.3dj
   variance and BW to the TX for this                                                                                             Rev2.1
   application
                                                                                        Option B
• OMAeq-TDECQ is still the correct
  TX performance metric
                                                                                        Option E
                 IEEE 802.3dj                                                                                                                                                                            10

## Page 11

Equalizer taps and tap limits

Note: All reference receiver 15 tap equalizer responses respect tap weight limit for all 3 modules, when
the sum of taps is normalized to unity (current scheme)




              Max tap limit


                 Min tap limit





          IEEE 802.3dj                                                                                                                                                                            11

## Page 12

Source of discrepancy: step response
3 modules differ in their underlying overall channel step response:
Un-equalized channel responses show similarity within 3 UI of step.
Equalized response shows already significant amplitude difference within the 3rd UI following the step



                        3UI
                                                                12                                  12                                                                    UI                                    UI

Notes:
•  2 and 3 UI after step is what is used for OMAouter measurement, with runs of 7 threes and 6 zeros
•  12 UI after step is what would be where to measure the settled OMAouter
•  The equalized step responses are shown with sum of FFE taps normalized to unity



         IEEE 802.3dj                                                                                                                                                                            12

## Page 13

Source of discrepancy: equalizer tap lengths
A discrepancy of equalized and un-equalized channel responses comes from the
inconsistency between the OMA pattern length and the number of taps of reference
equalizer.
It gets worse with the increase of taps of reference equalizer
Here, step responses differ following an increase of number of post-cursors:





Use of prior 400GBASE-DR4 5 taps reference equalizer was consistent with measurement of
raw waveform as currently defined in IEEE.
   IEEE 802.3dj                                                                                                                                                                            13

## Page 14

OMAouter and signal variance
      OMAouter is not “always” a good metric of the signal power associated with the link budget
       Below, OMAouter is measured at position 2/3 in runs 6/7 of prbs13Q after BT filter

OMAouter                                                                                                                                                                                                                                           OMAouter


     Mod #1: OMAouter: 3.10 dBm   Mod #2: 3.25 dBm                Mod # 3:3.35 dBm
       Signal power and OMAouter levels are consistent across modules
                                                   Module            #1       #2       #3   Notes:                                                    Txpower            4.10      4.10      4.10    dBm  OMAavg = L3avg –L0avg at middle of eye
   varS = variance of signal with R =1A/W             OMAouter(2/3)     3.10      3.25      3.35    dBm
   varSd = variance of signal at middle of eye        OMAavg            2.74      2.78      2.81    dBm
                                                           varSd               -95.9     -95.83     -95.68    dBm                   IEEE 802.3dj                                                                                                                                                                            14
                                                             varS                -96.5      -96.4     -96.24    dBm

## Page 15

OMAouter and signal variance
      OMAouter is not “always” a good metric of the signal power associated with the link budget
       Below, OMAouter is measured at position 12 on SSPRQ sequence after BT filter

OMAouter                                                                                                                                                                                                                                           OMAouter


     Mod #1: OMAouter: 2.36 dBm   Mod #2: 3.20 dBm                Mod # 3:3.74 dBm
       While Signal power levels are consistent across modules, estimated OMAouter levels are not !
   Notes:                                              Module             #1       #2       #3
  OMAavg = L3avg –L0avg at middle of eye             Txpower             4.10      4.10      4.10    dBm                                                           OMAouter(12)       2.36      3.20      3.74    dBm   varS = variance of signal with R =1A/W                                                  OMAavg             2.76      2.81      2.85    dBm   varSd = variance of signal at middle of eye                                                                 varSd               -96.49     -96.29     -96.05    dBm
                   IEEE 802.3dj                                                                                                                                                                            15
                                                                   varS                -97.02     -96.82     -96.57    dBm

## Page 16

Possible reconciliations
  A. Perform OMAouter measurement 12 UI after step on un-equalized signal in sequence of length
     15. Problem: PRBS13Q has length of 0s/1s of duration 6/7 only – SSPRQ has length of 0s/1s of
    duration 14 only
  B. Use OMAouter measured on the unequalized signal in TDECQ metric computation (formula 121-
     12).
  C. Use OMAeq –TDECQ, but be mindful that OMAeq by itself is not a good proxy for signal power in
    the link budget anymore!
  D. Report (OMAeq, TDECQ) normalizing equalizer taps power to unity, and use OMAeq as
     substitute to OMAouter in link budget
  E. Report (OMAeq, TDECQ) normalizing signal power at input of FFE, and use projected OMAeq
    w/o Ceq adjustment as substitute to OMAouter in link budget
 Options A, B, C assumes normalizing sum of FFE taps to unity, as in “current scheme”.
 Options D, E would normalize differently the FFE taps and is a more meaningful resolution.
                                              ≈ Option B approaches a similar result as Option E, provided OMAouter  OMAeq in option E.


  IEEE 802.3dj                                                                                                                                                                            16

## Page 17

Effect of DFE tap

 With inclusion of DFE in reference Rx equalizer, OMAouter used in TDECQ is altered after
  normalization of FFE to unity => TDECQ penalty therefore also needs adjustment to be in
  line with OMAouter for link budget computation, when using a DFE





                                 Module
                                  Txpower                    4.17      dBm

                                OMAouter                  3.23      dBm
                            OMAEq (FFE)                3.21      dBm
                            OMAEq (FFE+DFE)           2.64      dBm
  IEEE 802.3dj                                                                                                                                                                            17

## Page 18

Summary / proposal
   -  Currently, the TDECQ metric is associated with OMAouter being measured on the
    equalized signal, while OAMouter used in the link budget via the OMA-TDECQ
    performance metric is measured on the unequalized signal.
   -  With the extension to 15 tap reference equalizer (min 12 post-cursors), those two
    OMAouter quantities may differ significantly. Hence, the OMA-TDECQ is not longer
     consistent across different modules.
   -  Furthermore, inclusion of a DFE in the reference receiver also alters the OMAouter on
    the equalized signal used for the TDECQ penalty, thereby introducing a similar
     inconsistency in the link budget computation when using a DFE.
   -  The preferred solution is to report OMAouter and associated TDECQ metric at the output
     of the equalizer, normalizing equalizer taps power to unity, or normalizing the
     signal power at input of FFE, and use those two quantities in the link budget.
   -  The proposed solution in the original comment is one of these consistent definitions that
    would make OMA-TDECQ more consistent.


  IEEE 802.3dj                                                                                                                                                                            18

## Page 19

Thank you





IEEE 802.3dj                                                                                                                                                                            19
