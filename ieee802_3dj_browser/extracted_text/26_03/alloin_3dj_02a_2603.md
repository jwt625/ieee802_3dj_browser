# DFE normalization in TDECQ penalty computation

## Page 1

DFE normalization in TDECQ penalty
              computation



      Laurent Alloin, Eric Maniloff, Amitkumar Mahadevan
                           Ciena





IEEE 802.3dj                                                                                                                                                                                                   1

## Page 2

Supporter list


- Ahmad El-Chayeb – Keysight Technologies
-  David Leyba – Keysight Technologies
-  Ryan Chodora – Keysight Technologies
-  Mike Dudek, Marvell
-  Pavel Zivny, Multilane





  IEEE 802.3dj                                                                                                                                                                                                   2

## Page 3

Summary

     -  DFE normalization was added in the IEEE 802.3 dj draft 2.2, after the addition of the DFE
      tap to the TDECQ reference equalizer was adopted along with its bmax limit, as part of
       draft 2.1. In light of the recent analysis of 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 and TDECQ results discussed in the
      lead to the adoption of draft 2.4, some inconsistencies and possible mis-interpretation of
     what the current normalization means were highlighted.

     -  The current presentation proposes to align the DFE normalization scheme to the DFE
      channel model used for DFE error propagation analysis :

           •   It avoids possible ambiguity in the specification
           •   It addresses the dependence of the normalized DFE tap magnitude to reflections
          impacting the ratio of 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 and OMA after the FFE, which was also a source of
         concern for the TDECQ report addressed in D2.4.
           •   It also corrects the pre-post coefficient difference limit equation.





  IEEE 802.3dj                                                                                                                                                                                                   3

## Page 4

Outline


-  Various OMA quantities at different reference point in the receiver/equalizer
-  Example of impact of a reflection on the normalized DFE tap value
-  Consequence for TDECQ computation
-  Alignment to DFE error propagation channel model
   https://www.ieee802.org/3/ck/public/18_09/zhang_3ck_01a_0918.pdf
-  Pre-post equalizer coefficient limit equation and results
-  Proposed editorial changes to draft D3.0
-  Conclusion and recommendation





  IEEE 802.3dj                                                                                                                                                                                                   4

## Page 5

Various OMA quantities @ reference receiver in D3.0


                                                     𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄 was clarified in D2.4
                      Reference Rx

                                                                     1% 𝑂𝑀𝐴𝑆𝐿𝐼𝐶𝐸𝑅                                                  A.                 B.          C.                                                                                                                           Pth3                        [+/-1,+/- 1/3]
  TX             BT filter              FFE         +                         Pth2        Slicer

                                                                                                                           Pth1
                             ෍𝑓𝑓𝑒= 1
                                                                                    𝑂𝑀𝐴𝑆𝐿𝐼𝐶𝐸𝑅
               𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 as measured on raw
             waveform per SC. 180.9.5                    𝑂𝑀𝐴𝐹𝐹𝐸                    * -B(1)
                                                                     DFE
  1.  Even with /because of σ 𝑓𝑓𝑒= 1, the OMA referenced
      at the input to the FFE is identical to its output:
     𝑂𝑀𝐴𝐹𝐹𝐸 . However, 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 as measured per SC
      180.9.5 ≠𝑂𝑀𝐴𝐹𝐹𝐸                        𝑂𝑀𝐴𝐹𝐹𝐸 goes up and down accordingly based
                                           on reflection type
  2.  𝑂𝑀𝐴𝐹𝐹𝐸 tracks the low frequency level signal and
     goes up and down based on reflection type , while
                                          normalized b = (B/ (𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 /2)) will vary     𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 tracks the rms level
                                              even though modules have same BW !
  3.  𝑂𝑀𝐴𝐹𝐹𝐸= 𝑂𝑀𝐴𝑆𝐿𝐼𝐶𝐸𝑅 / (1-b)  (see later slide)



  IEEE 802.3dj                                                                                                                                                                                                   5

## Page 6

Example of impact of a reflection

                                                                                                  Ceq                                                  AmpIn case of a destructive reflection 𝑂𝑀𝐴𝐹𝐹𝐸< 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟, as
𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 measured per SC 180.9.5 is equivalent to the OMA of a
transmitter without the impact of the reflection.                   𝑂𝑀𝐴𝐹𝐹𝐸 ≠𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟

                                                                                              freq However, the magnitude of B is proportional to 𝑂𝑀𝐴𝐹𝐹𝐸, while 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟remains
 independent of the impact of the reflection.

 By normalizing b to 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 in draft 2.2, as in b = B/(𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟/2)) we now report a
 normalized DFE tap b, which varies with the impact of the reflection.

 The normalized DFE tap b appears different for modules of same bandwidth but with
 different reflections
                                                                              refpoint                      Mod#1   Mod#2   Mod#3
                                                                 C    dfenormOMAslicer            0.44       0.46      0.46
  For 3 modules reported in                       BA    dfenormOMAffedfenormOMAouter (b)         0.310.27       0.310.31      0.310.35      When normalized to
                                                                                                                      𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟
                                                                 C    OMAslicer [dBm]              0.82       1.53      2.19  https://www.ieee802.org/3/dj/publi
  c/25_09/alloin_3dj_01b_2509.pdf                BA    OMAffeOMAouter[dBm][dBm]              2.463.08       3.243.24      3.883.34





            IEEE 802.3dj                                                                                                                                                                                                   6

## Page 7

Consequence for TDECQ computation

In case of a destructive reflection 𝑂𝑀𝐴𝐹𝐹𝐸< 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟, 𝑂𝑀𝐴𝐹𝐹𝐸 will be lower and normalized b will be
lower. If constructive interference 𝑂𝑀𝐴𝐹𝐹𝐸 will be higher and normalized b will be higher, which may
exceed the acceptable bmax limit.
                                                refpoint                      Mod#1   Mod#2   Mod#3
                                         C    dfenormOMAslicer            0.44       0.46      0.46
                                       B    dfenormOMAffe               0.31       0.31      0.31
                                                                                                                  Exceeds bmax limit = 0.3                                    A    dfenormOMAouter (b)         0.27       0.31      0.35
                                         C    OMAslicer [dBm]              0.82       1.53      2.19
                                       B    OMAffe [dBm]                2.46       3.24      3.88
                                    A    OMAouter [dBm]              3.08       3.24      3.34
                                             TECQ [dB]                     3.62       3.74      3.87Consequences:
                                             TECQ [dB] -bmax                       -        3.75      3.89
Mod #3 will be flagged as failing b <0.3
Mod #1 will be considered best in class                                                                                          Still acceptable in this example !
But all 3 modules offer same bandwidth !

Mod#3 will be reoptimized for max b limit = 0.3 and will likely be given a new higher TDECQ penalty,
even though it passed originally the bmax criteria if proper normalization to 𝑂𝑀𝐴𝑆𝐿𝐼𝐶𝐸𝑅 /2 had been
considered !



             IEEE 802.3dj                                                                                                                                                                                                   7

## Page 8

Align normalization to 1-tap DFE channel model

Be aware ! Current DFE normalization wrt. 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 is not aligned to normalized DFE tap b and its
associated acceptable bmax limit considered for error propagation.

forSeePAM4 Signaling Systems                                            PreliminaryPreliminaryStudies on DFE Error Propogation, Precoding, and their Impact on KP4 FEC Performance      Studies on DFE Error Propogation, Precoding, and their Impact on KP4 FEC Performance
https://www.ieee802.org/3/ck/public/18_09/zhang_3ck_01a_0918.pdffor PAM4 Signaling Systems
https://www.ieee802.org/3/ck/public/18_09/zhang_3ck_01a_0918.pdf
                                                                                      Slide 8





 In here, it is clearly shown that the assumed channel model is h0 + h1 D with h0 = 1
 where h0 is the amplitude of the main tap of the convolved TX + channel + RX FFE impulse response

 This model is identical to normalizing b to 𝑂𝑀𝐴𝑆𝐿𝐼𝐶𝐸𝑅/2
            IEEE 802.3dj                                                                                                                                                                                                   8

## Page 9

Align normalization to 1-tap DFE channel model

See Preliminary Studies on DFE Error Propogation, Precoding, and their Impact on KP4 FEC Performance
for PAM4 Signaling Systems
                                                                                              Slide 21https://www.ieee802.org/3/ck/public/18_09/zhang_3ck_01a_0918.pdf
    While we may think bmax = 0.3, leads to a probably of
    error propagation 𝑃𝐸𝑃≪0.1,
    normalizing b to 𝑂𝑀𝐴𝑂𝑢𝑡𝑒𝑟/2 effectively leads to an
    equivalent bmax = 0.4286 ~ 0.43 with 𝑃𝐸𝑃≫ 0.2
     in the 1-tap DFE error propagation model

   bmax = 0.43 = 0.3/(1-0.3)

    Follows the relationship : (𝑂𝑀𝐴𝐹𝐹𝐸 /𝑂𝑀𝐴𝑆𝐿𝐼𝐶𝐸𝑅) = b/ (1-b)
   when b is normalized to 𝑂𝑀𝐴𝐹𝐹𝐸 /2


     => bmax value of 0.3 may still be acceptable, but is effectively 0.43 in the error propagation model !





            IEEE 802.3dj                                                                                                                                                                                                   9

## Page 10

Pre-post equalizer coefficient difference limit
The pre-post equalizer coefficient difference limit equation was amended to reflect the addition of the
DFE in draft 2.2 to |w(1)/w(0) – b(1) – w(–1)/w(0)|                                                                1

                                                             w(-1)/w(0)   w(1)/w(0)



                                                             b >0
where w(i) are the FFE coefficients and b(1) is the normalized DFE tap wrt. 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟/2

However, for this equation to be correct, the DFE tap should be normalized wrt.𝑂𝑀𝐴𝑆𝐿𝐼𝐶𝐸𝑅/2 , as in the
following model:


                                                                   B.          C.   Optical                                          A.
   wvf               BT4 R/2               FFE         +          Slicer
                                              𝑛𝑜𝑡 𝑡𝑎𝑝 𝑐𝑜𝑛𝑠𝑡𝑟𝑎𝑖𝑛𝑡                                   Input to DFE:                                                                         𝑂𝑀𝐴𝑆𝐿𝐼𝐶𝐸𝑅 target = 2                                                                                                                     [+/- 1,+/- 1/3]

                                                   * -b(1)

             IEEE 802.3dj                                                                                                                                                                                                  10
                                                        DFE

## Page 11

Pre-post equalizer coefficient difference limit

If Pre-post equalizer coefficient limit equation: |w(1)/w(0) – b(1) – w(–1)/w(0)|, holds for b = B/(𝑂𝑀𝐴𝑆𝐿𝐼𝐶𝐸𝑅 /2)

Then the equation expressed in terms for b’ = B/(𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 /2) = b * (𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 / 𝑂𝑀𝐴𝑆𝐿𝐼𝐶𝐸𝑅)

b’= b * (𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 / 𝑂𝑀𝐴𝐹𝐹𝐸 ) * (𝑂𝑀𝐴𝐹𝐹𝐸 / 𝑂𝑀𝐴𝑆𝐿𝐼𝐶𝐸𝑅) = b/(1+b) * (𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 / 𝑂𝑀𝐴𝐹𝐹𝐸 )


      Error due to possible difference
                                      (1+b)     between 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 and 𝑂𝑀𝐴𝐹𝐹𝐸

There is a factor (1+b) related to the fact that b’ was derived wrt. to point A/B (before the DFE) instead of C
(after the DFE), along with an additional factor when the 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 != 𝑂𝑀𝐴𝐹𝐹𝐸 (difference of reference points
A and B).

Since b’ = b/(1+b) or b = b’/(1-b’), if b is referenced to 𝑂𝑀𝐴𝐹𝐹𝐸/2,

the limit eq should become : |w(1)/w(0) – (b(1)/(1-b(1)) – w(–1)/w(0)|

Also updated equation only holds with current normalization provided 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 = 𝑂𝑀𝐴𝐹𝐹𝐸 !



              IEEE 802.3dj                                                                                                                                                                                                  11

## Page 12

Results of pre-post coeff limit implementation

      When implemented with the proper DFE normalization, the pre-post equalizer coefficient
         limit equation tracks the delay of the signal sampled with a varying phase offset





Pre-post equalizer coefficient limit equation :           Pre-post equalizer coefficient limit equation :
|w(1)/w(0) – b(1) – w(–1)/w(0)| for b = B/(𝑂𝑀𝐴𝑆𝐿𝐼𝐶𝐸𝑅 /2)  |w(1)/w(0) – b’(1) – w(–1)/w(0)| for b’ = B/(𝑂𝑀𝐴𝐹𝐹𝐸/2)

FFE and DFE difference equations align                FFE and DFE difference equations deviate !





                 IEEE 802.3dj                                                                                                                                                                                                  12

## Page 13

Results of pre-post coeff limit implementation

     When implemented with the proper DFE normalization, the pre-post equalizer coefficient
        limit equation tracks the delay of the signal sampled with a varying phase offset





Pre-post equalizer coefficient limit equation : |w(1)/w(0) – b’(1) – w(–1)/w(0)| for b’ = B/(𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟/2)

FFE and DFE difference equations deviate !

Plus, it is now impacted by different reflections across modules !




             IEEE 802.3dj                                                                                                                                                                                                  13

## Page 14

Proposed edits to D3.0

        4. In Table 180-16, line 24, p482 : the DFE coefficient b(1) should be referenced to 𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄 /2
      measured at the output of the equalizer (FFE+DFE), not 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 /2.

        b(1) Maximum may need to be updated from 0.3 to 0.43


We do recommend
change to the current
DFE normalization, as
the current
normalization is not
accurate for its use in
the tap limit
equations  !



                                                                        => Changes !
        => Changes !             IEEE 802.3dj                                                                                                                                                                                                  14

## Page 15

Conclusion / Recommendation

 We recommend changing the DFE normalization for the TDECQ computation.

 It corrects ambiguities in the current specification, which may lead to different
 interpretations of the bmax value in terms of error propagation

 It addresses the issue for modules where 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 ≠ 𝑂𝑀𝐴𝐹𝐹𝐸 and it corrects the pre-post
 coefficient difference limit equation, which otherwise is an approximation.

 While the current DFE normalization and approximate Pre-post equalizer coefficient limit
 equation only impacts the TDECQ of modules “at the edges”, correcting the DFE
 normalization is desirable. The specification should be mathematically correct and
 unambiguous.

 Referencing the DFE at the output of the equalizer does not appear to present any specific
 problem in the TDECQ computation.

 If T&M manufacturers want to implement an alternate normalization scheme that enables a
 faster TDECQ computation, they can, provided that the approach yields similar results as the
 specification


  IEEE 802.3dj                                                                                                                                                                                                  15

## Page 16

Thank you





IEEE 802.3dj                                                                                                                                                                                                  16
