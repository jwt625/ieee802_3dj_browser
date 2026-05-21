# Ceq report in TDECQ penalty computation

## Page 1

𝐶𝑒𝑞 report in TDECQ penalty computation



      Laurent Alloin, Eric Maniloff, Amitkumar Mahadevan
                           Ciena





IEEE 802.3dj                                                                                                                                                                                                   1

## Page 2

Supporter List


•  Pavel Zivny, Lumilens





    IEEE 802.3dj                                                                                                                                                                                                   2

## Page 3

Summary
-  DFE was added in the IEEE 802.3 dj draft 2.0, as part of the TDECQ reference equalizer, thereby
  impacting the interpretation of 𝐶𝑒𝑞, as a bandwidth limitation metric of the transmitter. Also
  considering the recent analysis of 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 and TDECQ results discussed in the lead to the
  adoption of draft 2.4, it is preferable to align the report of 𝐶𝑒𝑞 to the same reference as the one
  used for the TDECQ report (i.e. 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 ), such that the quantity TDECQ – 𝐶𝑒𝑞retains a meaningful
   interpretation, such as that of un-equalizable impairment term.

-  The current presentation proposes to align the report of the 𝐶𝑒𝑞 to the 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 reference and to
  consider in its report the inclusion of the DFE in the reference receiver.
      •  𝑪𝒆𝒒, currently defined as the noise enhancement factor of the FFE, of which the sum of all taps
         is normalized to unity, is kept unchanged for the computation of the histograms in the TDECQ
       calculation
      • A new 𝑪𝒆𝒒_𝑫𝑭𝑬 term is added as a report of the penalty of equalizable ISI with a reference DFE
       receiver. This term can be subtracted from the TDECQ metric referenced to 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 to yield
      the quantity TDECQ – 𝐶𝑒𝑞_𝐷𝐹𝐸
      • A new 𝑪𝒆𝒒_𝑭𝑭𝑬 term is also introduced as the noise enhancement penalty of the FFE portion of
      the reference equalizer
      • A new 𝑪𝒆𝒒_𝑻𝑿𝑩𝑾 term is also introduced as the equivalent bandwidth limitation metric identical
       to that previously considered for an FFE receiver, and which can now be used for
       characterizing or constraining the transmitter bandwidth.
            IEEE 802.3dj                                                                                                                                                                                                   3

## Page 4

Outline


-  Definition of various OMA quantities at different reference points in the receiver/equalizer
-  Example of impact of a reflection on the 𝐶𝑒𝑞 report (FFE only)
-  Consequence for TDECQ- 𝐶𝑒𝑞 computation (FFE only)
-  𝐶𝑒𝑞 evolution with DFE tap introduction
-  Proposed editorial changes to draft D3.0
-  Conclusion and recommendation





  IEEE 802.3dj                                                                                                                                                                                                   4

## Page 5

Various OMA quantities @ reference receiver in D3.0


                                                                𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄 was clarified in D2.4
                                  Reference Rx

[+/-1,+/- 1/3]                                                                              1% 𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄                                                                A.                 B.          C.                                                                                                                                            Pth3
           TX             BT filter              FFE         +                         Pth2        Slicer

                                                                                                                                            Pth1
                                     ෍𝑓𝑓𝑒= 1

                           𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 as measured on raw
                        waveform per SC. 180.9.5                    𝑂𝑀𝐴𝐹𝐹𝐸  𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄                                                                                                                                            ([+/- 1,+/- 1/3] *
                                                                * -b(1)      𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄/2) ]
         1.  𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 as measured per SC 180.9.5 ≠𝑂𝑀𝐴𝐹𝐹𝐸                          DFE

            2.  𝑂𝑀𝐴𝐹𝐹𝐸 tracks the low frequency level signal and
            goes up and down based on reflection type , while      𝑂𝑀𝐴𝐹𝐹𝐸 goes up and down accordingly based
             𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 tracks more an averaged level               on reflection type

            3.  𝑂𝑀𝐴𝐹𝐹𝐸=𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄∗ (1+b)





                   IEEE 802.3dj                                                                                                                                                                                                   5

## Page 6

Example of impact of a reflection –FFE only

                                                                                                                        𝐶𝑒𝑞?                                                  AmpIn case of a destructive reflection 𝑂𝑀𝐴𝐹𝐹𝐸< 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟, as
𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 measured per SC 180.9.5 is equivalent to the OMA of a
transmitter without the impact of the reflection.                   𝑂𝑀𝐴𝐹𝐹𝐸 ≠𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟

                                                                                              freq However, 𝐶𝑒𝑞 is assessed with respect to 𝑂𝑀𝐴𝐹𝐹𝐸, while the TDECQ penalty is referenced to
 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 to remain independent of the impact of the reflection.


                                            2
                               𝐻𝑒𝑞(𝑓)

        ෍𝑓𝑓𝑒= 1

                                                      freq

 The 𝐶𝑒𝑞 value appears different for modules of same bandwidth but with different reflections

 When considering TDECQ – 𝐶𝑒𝑞, both quantities need to be referenced to the same 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟
 level. Since 𝑂𝑀𝐴𝐹𝐹𝐸 varies with the type of reflection (constructive vs destructive), while
 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 is independent of the reflection, TDECQ – 𝐶𝑒𝑞 may not be correct for modules that have
 a same bandwidth and a same 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟.
            IEEE 802.3dj                                                                                                                                                                                                   6

## Page 7

Consequence for TDECQ-CEQ computation – FFE only

  In case of a destructive reflection 𝑂𝑀𝐴𝐹𝐹𝐸< 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟,𝐶𝑒𝑞will be lower. If constructive interference
 𝑂𝑀𝐴𝐹𝐹𝐸 will be higher and𝐶𝑒𝑞will be higher, thereby suggesting that the modulators have different
  bandwidth (i.e. different OMA @ Nyquist)

                                             refpoint  FFE only             Mod#1   Mod#2   Mod#3
For 3 modules reported in           C    OMAtdecq[dBm]            2.47      3.25      3.93
                                     B    OMAffe [dBm]              2.47      3.25      3.93
https://www.ieee802.org/3                                  A    OMAouter [dBm]           3.12      3.23      3.29
                                                                                                                                  Inconsistent BW metric/dj/public/25_09/alloin_3dj_                                            Ceq [dB]                    0.61      1.38      2.06
                                                                                                                               Consistent BW metric01b_2509.pdf                                Ceq_FFE [dB]               1.25      1.36      1.42
                                          TECQ [dB]                  2.67      2.74      2.86
                                          TECQ [dB] -Ceq [dB]         2.06      1.37      0.80
Consequences:                          TECQ [dB] -Ceq_FFE [dB]     1.41      1.39      1.44

Mod #3 will be flagged as undershooting                                                              Inconsistent un-equalizable terms
Mod #1 will be flagged for overshooting
 But all 3 modules offer very similar bandwidth !

Whereas 𝑪𝒆𝒒_𝑭𝑭𝑬[dB]= 𝑪𝒆𝒒 [dB ]+ (𝑶𝑴𝑨𝒐𝒖𝒕𝒆𝒓-𝑶𝑴𝑨𝑻𝑫𝑬𝑪𝑸) [dB] shows that all 3 modules are similar. Hence,
TDECQ - 𝐶𝑒𝑞_𝐹𝐹𝐸 estimates are now consistent, while TDECQ- 𝐶𝑒𝑞 estimates are not
                 IEEE 802.3dj                                                                                                                                                                                                   7

## Page 8

CEQ evolution with DFE tap
In the following model, where the DFE tap b is normalized wrt.𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄/2 , as proposed in
https://www.ieee802.org/3/dj/public/26_03/alloin_3dj_02a_2603.pdf


  Optical                                         A.                        B.          C.
  wvf               BT4 R/2              FFE         +          Slicer

                             ෍𝑓𝑓𝑒= 1              𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄
                𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 as measured on raw
                                                                                              Input to DFE:               waveform per SC. 180.9.5              𝑂𝑀𝐴𝐹𝐹𝐸
                                                   * -b(1)           ([+/- 1,+/- 1/3] * 𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄/2)
𝑪𝒆𝒒_𝑫𝑭𝑬[dB]
       = 𝑪𝒆𝒒[dB ]+ (𝑶𝑴𝑨𝒐𝒖𝒕𝒆𝒓- 𝑶𝑴𝑨𝑻𝑫𝑬𝑪𝑸) [dB]               DFE
        = 𝐶𝑒𝑞 [dB ]+ (𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟- 𝑂𝑀𝐴𝐹𝐹𝐸+ 𝑂𝑀𝐴𝐹𝐹𝐸-𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄) [dB]
        = 𝐶𝑒𝑞_𝐹𝐹𝐸 [dB ]+ (𝑂𝑀𝐴𝐹𝐹𝐸-𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄) [dB]

From the relationship : (𝑂𝑀𝐴𝐹𝐹𝐸lin /𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄𝑙𝑖𝑛) = (1+b)  when b is normalized to 𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄/2
=> 𝐶𝑒𝑞_𝐷𝐹𝐸 [dB]= 𝐶𝑒𝑞_𝐹𝐹𝐸 [dB ]+10*log10(1+b) [dB]

While 𝐶𝑒𝑞_𝐷𝐹𝐸 can now be used in TDECQ - 𝐶𝑒𝑞_𝐷𝐹𝐸 to derive an un-equalizable impairment quantity,
𝑪𝒆𝒒_𝑭𝑭𝑬[dB] = 𝑪𝒆𝒒_𝑫𝑭𝑬 [dB ] -10*log10(1+b) [dB] still can be used as a the FFE noise enhancement penalty.


         IEEE 802.3dj                                                                                                                                                                                                   8

## Page 9

Comparison of CEQ_FFE for FFE and FFE+DFE

  In case of a destructive reflection 𝑂𝑀𝐴𝐹𝐹𝐸< 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟,𝐶𝑒𝑞will be lower. If constructive interference
  𝑂𝑀𝐴𝐹𝐹𝐸 will be higher and𝐶𝑒𝑞will be higher, thereby suggesting that the modulators have different
  bandwidth (i.e. different OMA @ Nyquist)

                                                          refpoint  FFE +DFE            Mod#1   Mod#2   Mod#3
                                                 C     dfe [b]                     0.20      0.21      0.22
                                                 C    OMAtdecq[dBm]            1.64      2.38      3.05
                                              B    OMAffe [dBm]              2.47      3.24      3.93
                                           A    OMAouter [dBm]           3.12      3.23      3.29
                                                      Ceq [dB]                     -0.39      0.33      0.98
                                                       Ceq_DFE [dB]               1.09      1.18      1.22
                                                         Ceq_FFE [dB]               0.28      0.34      0.38
                                              TXBW [dB]                  1.27      1.37      1.43          Consistent BW
Consequences:                                    TECQ [dB]                  2.40      2.48      2.51          metric
                                                    TECQ [dB] -Ceq [dB]         2.78      2.16      1.53
Mod #3 will be flagged as OK                     TECQ [dB] -Ceq_DFE [dB]    1.31      1.31      1.29
Mod #1 will be flagged for overshooting         TECQ [dB] -Ceq_FFE [dB]     2.11      2.14      2.13
But all 3 modules offer same bandwidth !                                                                Consistent un-equalizable terms

Whereas 𝐶𝑒𝑞_𝐷𝐹𝐸 [dB]= 𝐶𝑒𝑞 [dB ]+ (𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟-𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄) [dB] shows that all 3 modules are similar. Hence,
TDECQ-𝐶𝑒𝑞_𝐷𝐹𝐸 estimates are now consistent

                 IEEE 802.3dj                                                                                                                                                                                                   9

## Page 10

Restoring TX bandwidth metric

The 𝐶𝑒𝑞_𝐹𝐹𝐸 quantity derived from a FFE only receiver is a proxy for a TX bandwidth metric, 𝐶𝑒𝑞_𝑇𝑋𝐵𝑊

It can be recalculated based on the 𝐶𝑒𝑞_𝐹𝐹𝐸 value derived from the FFE+DFE reference receiver:

𝑪𝒆𝒒_𝑻𝑿𝑩𝑾 = 𝐶𝑒𝑞_𝐹𝐹𝐸 [dB] +10*log10(1/(1-b)) = 𝑪𝒆𝒒_𝑭𝑭𝑬 [dB] -10*log10(1-b)

𝐶𝑒𝑞_𝑇𝑋𝐵𝑊= 10𝑙𝑜𝑔10(𝐶𝑒𝑞) + 10𝑙𝑜𝑔10(𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟) – 10𝑙𝑜𝑔10 𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄  -10*log10(1+b) +10*log10(1/(1-b))


                  This term accounts for
                   possible mismatch between                                               The term -10*log10(1+b)
                 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 and + 𝑂𝑀𝐴𝐹𝐹𝐸                                                   account for the reduction
                because FFE normalization                                                          of OMA due to the DFE
            σ 𝑓𝑓𝑒= 1                                                     tap b
                                              The term +10*log10(1/(1-b)) in 𝐶𝑒𝑞_𝑇𝑋𝐵𝑊 is the
                                                bandwidth loss of the partial equalization 1+ α D
                                                  channel at high frequency with respect to the full
                                                        equalization channel.

            IEEE 802.3dj                                                                                                                                                                                                  10

## Page 11

Proposed edits to D3.0




Appending to TDECQ definition in line 39 thru. 48, p483, the following new metric definitions

“𝐶𝑒𝑞_𝐷𝐹𝐸 [dB]= 10𝑙𝑜𝑔10(𝐶𝑒𝑞) + 10𝑙𝑜𝑔10(𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟) – 10𝑙𝑜𝑔10 𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄

represents the equalizable ISI penalty associated with the reference DFE receiver, which can be subtracted
from TDECQ

𝐶𝑒𝑞_𝐹𝐹𝐸 [dB] = 𝐶𝑒𝑞_𝐷𝐹𝐸 -10*log10(1+b) where b is the normalized DFE coefficient defined in Table 180-16
represents the Noise enhancement penalty associated due to the FFE portion of the reference receiver

𝐶𝑒𝑞_𝑇𝑋𝐵𝑊[dB] = 𝐶𝑒𝑞_𝐹𝐹𝐸 [dB] -10*log10(1-b)
represents the intrinsic bandwidth limiting metric of the transmitter”





  IEEE 802.3dj                                                                                                                                                                                                  11

## Page 12

Conclusion / Recommendation

We recommend adding three quantities 𝑪𝒆𝒒_𝑭𝑭𝑬 , 𝑪𝒆𝒒_𝑫𝑭𝑬 and 𝑪𝒆𝒒_𝑻𝑿𝑩𝑾 to complement the 𝑪𝒆𝒒
value currently used in the TDECQ computation.

𝑪𝒆𝒒_𝑫𝑭𝑬 addresses an erroneous interpretation of the 𝐶𝑒𝑞 value for modules where 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 ≠
𝑂𝑀𝐴𝐹𝐹𝐸 and it allows the quantity to become consistent with the TDECQ report, such that the
quantity (TDECQ - 𝐶𝑒𝑞_𝐷𝐹𝐸 ) can be derived that represents an un-equalizable impairment term.

𝑪𝒆𝒒_𝑭𝑭𝑬 which is directly related to 𝐶𝑒𝑞_𝐷𝐹𝐸 through the DFE tap value b (normalized to
𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄 /2), is the equivalent noise enhancement of the FFE portion of the reference
equalizer.

𝑪𝒆𝒒_𝑻𝑿𝑩𝑾 is a TX bandwidth metric, independent of the receiver type and identical to the one
derived using an FFE only reference receiver, which can be now considered for characterizing
and constraining transmitter overshoot and undershoot.

Formalizing those three quantities would help avoid ambiguities in interpreting the metric
(TDECQ- 𝐶𝑒𝑞) for modules where 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 ≠ 𝑂𝑀𝐴𝐹𝐹𝐸 , as well as reinstating the original 𝐶𝑒𝑞
report as a transmitter bandwidth metric prior to the introduction of the DFE tap in the
reference equalizer.

   IEEE 802.3dj                                                                                                                                                                                                  12

## Page 13

Thank you





IEEE 802.3dj                                                                                                                                                                                                  13
