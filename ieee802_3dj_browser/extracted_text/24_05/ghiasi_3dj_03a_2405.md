# The Need for Pre-Coder for Optical PMDs

## Page 1

The Need for Pre-Coder for Optical PMDs




                      Jamal Riani – Marvell
                       Lenin Patra – Marvell
                    Ali Ghiasi - Ghiasi Quantum/Marvell



                   IEEE 802.3dJ Task Force Meeting
                        Annapolis, Maryland


                    May 13, 2024

## Page 2

Overview


Pre-coder implementation for FECi
Benefit of pre-coder with FECi PMDs
Recommendations
Addressing D1.0 comments.





Ghiasi et. al.                                                            IEEE 802.3dJ Task Force                                                            2

## Page 3

Contributors


Zvi Rechtman – Nvidia
Xiang He – Huawei





A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            3

## Page 4

Pre-Coder with Concatenated FEC PMDs
Pre-coder implementation for concatenated FEC is similar to FECo implementation
   – riani_3dj_01a_2303 showed pre-coder implementation and impact of burst error on FECi PMDs
        for ideal slicer with a=0, pre-coder with DFE, SOVA receiver.




                    Convolutional         Circular Shift        Inner                                                           Noise
                      Interleaver            of D[0]         Code                                                    (AWGN)
                                                        Hamming
                    Convolutional         Circular Shift        Inner                                                                                              Interl.                                     Channel
                      Interleaver            of D[1]         Code                                                    +                                                    .                         Round-                    1/(1+D)              1+αD
                                                                    Robin 2b                  Precoder
                                                    .                                                                               Channel Model                                                                 from each
                                                    .                             VL.
                    Convolutional         Circular Shift        Inner
                      Interleaver            of D[7]         Code

                                                                                                                                        Slicer
                                                                                                                  (α=0)       1                                                        Conv.               Inv. Circ.          Chase/Hard
                                                                  DeInt.                Shift           Decoding
                                     RSInput                 .                                           .                          1+D     DFE    2
                                     Symbol                                                            De-interleave              mod4
                        Analytical                                      .                                           .                                            Error                                             hamming                RSFER
                                             distribution               .                                           .  codewords                    3                                                                                                     SOVA                                            collection
                                                        Conv.               Inv. Circ.          Chase/Hard
                                                                  DeInt.                Shift           Decoding
                                                                                                          RxModel

  Ghiasi et. al.                                                            IEEE 802.3dJ Task Force                                                            4

## Page 5

FECi PMDs Benefit from Pre-Coder


riani_3dj_01a_2303 results shows even for
   the case of optimum CI dmin=12 there is
   ~0.8 dB of SNR penalty
   – On FECi PMDs either the pre-coder is enabled
       across the board or needs to be controlled
      with OLT
Two major reason driving a> 0.5 are:
   – TIA/VGA/ADC cascaded BW may only be in
      the mid 30 GHz
   – Reducing receive noise BW with strong DFE
     may improve sensitive if burst errors are
       mitigated with pre-coder.





     Ghiasi et. al.                                                            IEEE 802.3dJ Task Force                                                            5

## Page 6

FECo PMDs Benefit from Pre-Coder


he_3dj_02a_2307 two-part link simulation
   for 4 RS code words the PMD showed no
  SNR benefit from pre-coder
   – Considering some early deployment that
       actually see benefit from pre-coder, I reached
      out to He regarding result in the
      he_3dj_02a_2307
   – He has confirmed that error extension on
       optical PMD were not included in analysis and
        result in he_3dj_02a_2307 and shown here
   – He has confirmed ~0.7 dB burst penalty when
       error extension on optical PMD is included
      which is similar to Riani results for FECi
       riani_3dj_01a_2303.



     Ghiasi et. al.                                                            IEEE 802.3dJ Task Force                                                            6

## Page 7

Add Pre-Coder Option for FECi and FECo Optical PMDs


See comments submitted by Ghiasi on D1.0
   – Insert text for pre-coder support for FECi in 177.4.7.2
   – Pre-coder provide significant benefit for FECi PMDs, therefore pre-coder should be on all time or
       controlled with OLT for FECi PMDs
           • Clause 182 – FR1 and DR2-2 FECi PMDs
           • Clause 183 – FR4 and LR4 FECi PMDs.
   – Pre-coder provide significant benefit for FECo PMDs, therefore pre-coder should be on all time or
       controlled with OLT for FECo PMDs
           • Clause 180 – DRx FECo PMDs
           • Clause 181 – FR4-500 FECo PMD
If we decide to to enable pre-coder on all the time, then pre-FEC BER would need to be
   adjusted up.





Ghiasi et. al.                                                            IEEE 802.3dJ Task Force                                                            7

## Page 8

Summary


Pre-coder can provide significant benefit for FECi and FECo PMDs and is necessary for
   both FECi and FECo PMDs considering large burst penalty
   – Unless pre-coder is controlled with link training OLT then pre-coder should be enabled for all FECi
      and FECo PMDs
   – The drawback of enabling pre-coder all the time is that require slightly adjusting up the pre-FEC
      BER and as shown by riani_3dj_01a_2303 SVOA receiver show no benefit from pre-coder
The best option to mitigate larger burst error ~0.7-0.8 dB is to use pre-coder
   – The best way to avoid penalizing some receiver implantations and/or adjusting pre-FEC BER is to
       control the pre-coder through OLT.





Ghiasi et. al.                                                            IEEE 802.3dJ Task Force                                                            8

## Page 9

D1.0 Comments Addressed by the Contribution


Comment 145 – CL 181.4 insert new pre-coder section
Comment 146 – CL 180.4 insert new pre-coder section
Comment 147 – CL 182.4 insert new pre-coder section
Comment 148 – CL 183.4 insert new pre-coder section
Comment 582 – CL 177.4.7.2 insert pre-coder text
   – Pre-coder implementation with concatenated FEC should be defined in the CL 177.4.7.2
   –  FECi PMD clauses 182 and 183 should point to CL 177.4.7.2 pre-coder.





A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            9
