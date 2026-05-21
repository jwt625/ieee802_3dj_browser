# Updates to 800GBASE-LR1 and 800GBASE-ER1 Rx Optical Power Specifications

## Page 1

Updates to 800GBASE-LR1 and 800GBASE-ER1 Rx Optical Power
Specifications


Addressing comments 108, 109, 110, 111, 113, 114



Eric Maniloff - Ciena

IEEE P802.3dj





March 2025, Atlanta GA, USA





                                                                                                                 IEEE 802.3dj

## Page 2

Comment addressed

     A group of related comments was submitted covering updates to the optical power specs





                                                                                                                                                                                                          2
                                                                                                        IEEE P802.3dj

## Page 3

Overview



•  Both 800GBASE-LR1 and 800GBASE-ER1 include Rx specs for Average Receive Power (min)
      •  This is the minimum Rx power at TP3, and includes allocations for link impairments


•  Both specs should have Receiver Sensitivity specifications as well
      •  Rx Sensitivity is defined without link impairments


•  This contribution includes
      •  Receiver Sensitivity specifications for Clauses 185 and 187
      •  Definitions for Receiver Sensitivity
      •  Updated definitions for Average Receive Power to clarify


•  Note: The definitions were updated after the initial version of this contribution was submitted.





                                                                                                                                                                                                          3
                                                                                                        IEEE P802.3dj

## Page 4

Receive Power Specifications



•  Clause 154 (100GBASE-ZR, 802.3ct) includes both amplified (DWDM) and unamplified (Power
   limited) applications


•  For the unamplified application, two optical power specifications are defined
      •  Average Optical Power (min) – The minimum power to meet the BER requitements at TP3,
       including attenuation and link impairments - Normative
      •  Receiver Sensitivity (max) – The optical power required to meet the BER requirements without any
        optical impairments - Informative


•  Currently 800GBASE-LR1, 800GBASE-ER1, and 800GBASE-ER1-20 specify the Rx Average
  Receive power at TP3


•  Adding a sensitivity spec will help clarify the optical specifications
      •  The sensitivity spec will equal the Average receive power – the Penalty Allocations





                                                                                                                                                                                                          4
                                                                                                        IEEE P802.3dj

## Page 5

More on 100GBASE-ZR1 (802.3ct)





•  Information on the Rx optical specs in 802.3ct is available in
•
   https://www.ieee802.org/3/ct/public/tf_interim/20_1203/stassar_3ct_02b_201203.pdf




                                                                                                                                                                                                          5
                                                                                                        IEEE P802.3dj

## Page 6

Sensitivity Definition in 802.3 Clause 154



•  Definitions from in-force Clause 154:


         154.9.14 Receiver sensitivity


         Receiver sensitivity is defined as the minimum value of average receive power at TP3 to achieve the
          specified maximum BER in 154.1.1. This is to be met with a transmitter with worst-case values of error
          vector magnitude, optical return loss at TP2, connector degradations, and OSNR. This does not have to be
        met in the presence of impairments caused by the DWDM black link, such as dispersion or reflections from
          the optical path. These effects are specified separately in the allocation of maximum optical path power
           penalty.





                                                                                                                                                                                                          6
                                                                                                        IEEE P802.3dj

## Page 7

800GBASE-LR1


a. Tx



b. Rx



c. Link





d. Add:
e. Receiver Sensitivity (Average Power, max)
    For ETCC ≤ 1 dB       -18 dBm
    For 1< ETCC ≤ 3.4 dB  -19 + ETCC dBm




                                                                                                                                                                                                          7
                                                                                                        IEEE P802.3dj

## Page 8

Sensitivity Definition, Clause 185



•  Receiver sensitivity is defined as the minimum value of average receive power to achieve the specified
  maximum FLR in Clause 185-2. Receiver sensitivity does not have to be met in the presence of link
   impairments captured in the penalty allocations in Table 185-7


•  The conformance test signal meets the requirements for an 800GBASE-LR1 transmitter followed by an
   attenuator.


•  The ETCC of the transmitter is measured according to Clause 185.9. The ETCC is then used to
   calculate the Receiver Sensitivity specified in Table 185-6.





                                                                                                                                                                                                          8
                                                                                                        IEEE P802.3dj

## Page 9

Average Receiver Power definition, 800GBASE-LR1



•  Average receive power should specify that it is measured at TP3, and includes optical link impairments.


•  Updated Definition


•  The average receive power defines the range of average receiver input power at TP3 over which the
  frame loss ratio requirement in 185.2 has to be met.


•  The conformance test signal meets the requirements for an 800GBASE-LR1 transmitter, followed by
   optical impairments as specified in Table 185-6 and Table 185-8.


•  The ETCC of the transmitter is measured according to Clause 185.9. The ETCC is then used to
   calculate the minimum Average Receive Power requirement specified in Table 185-6.


•  This power may be measured per IEC 61280-1-3.





                                                                                                                                                                                                          9
                                                                                                        IEEE P802.3dj

## Page 10

800GBASE-ER1



•  Tx



• Rx



•  Link





  Add:
           Receiver Sensitivity (Average Power, max)

          800GBASE-ER1-20: -18.5dBm    |  800GBASE-ER1: -19 dBm
                                                                                                                                                                                                     10
                                                                                                        IEEE P802.3dj

## Page 11

Sensitivity Definition, Clause 187



•  Receiver sensitivity is defined as the minimum value of average receive power to achieve the specified
  maximum FLR in Clause 187-2. Receiver sensitivity does not have to be met in the presence of link
   impairments captured in the penalty allocations in Table 187-7


•  The conformance test signal meets the requirements for an 800GBASE-ER1 transmitter followed by an
   attenuator, including the maximum ETCC specified in Table 187-5.





                                                                                                                                                                                                     11
                                                                                                        IEEE P802.3dj

## Page 12

Average Receiver Power definition, 800GBASE-ER1-20 and 800GBASE-
ER1

•  Average receive power should specify that it is measured at TP3, and includes optical link impairments.


•  Updated Definition


•  The average receive power defines the range of average receiver input power at TP3 over which the
  frame loss ratio requirement in 187.2 has to be met.


•  The conformance test signal meets the requirements for an 800GBASE-ER1 transmitter, including the
  maximum ETCC specified in Table 187-5, followed by optical impairments as specified in Table 185-6
  and Table 185-8.


•  This power may be measured per IEC 61280-1-3.





                                                                                                                                                                                                     12
                                                                                                        IEEE P802.3dj

## Page 13

Summary



•  This contribution includes
      •  Receiver Sensitivity specifications for Clauses 185 and 187
      •  Definitions for Receiver Sensitivity
      •  Updated definitions for Average Receive Power to clarify their meaning





                                                                                                                                                                                                     13
                                                                                                        IEEE P802.3dj

## Page 14

Thanks!





                                                                                                                                                                                                   14
                                                                                                     IEEE P802.3dj
