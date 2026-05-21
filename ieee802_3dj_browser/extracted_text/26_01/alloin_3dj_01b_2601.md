# Discrepancy in OMAouter and TDECQ penalty computation for link budget

## Page 1

Discrepancy in OMAouter and TDECQ
     penalty computation for link budget
                  Addressing comments #1, 4 of IEEE 802.3 dj draft 2.3


      Laurent Alloin, Eric Maniloff, Amitkumar Mahadevan
                           Ciena





IEEE 802.3dj                                                                                                                                                                                                         1

## Page 2

Supporter list


-  Mike Dudek, Marvell
-  Roberto Rodes, Coherent
-  John Johnson, Broadcom
-  Guangcan Mi, Huawei
-  Piers Dave, Nvidia
-  Gary Landry, Texas Instruments
- Ahmad El-Chayeb, Keysight Technologies
-  Ali Ghiasi, Ghiasi Quantum





  IEEE 802.3dj                                                                                                                                                                                                         2

## Page 3

Summary
      -  Addressing specifically comments #1, 4 against IEEE 802.3 dj draft 2.3, as well as #158,
      #50, #157, #52

      -  The presentation resolves the link budget inconsistency for transmitters presenting an
      𝑂𝑀𝐴!"#$% measured per SC 180.9.5, which differs from the 𝑂𝑀𝐴&'()* measured “at the
       receiver equalizer output”, and used as the reference amplitude for the computation of
      the transmitter penalty (𝑇𝐷𝐸𝐶𝑄 and 𝑇𝐷𝐸𝐶𝑄)(+). It also clarifies the different OMA
       quantities considered at different points of the reference receiver, and suggests
      corresponding editorial changes to reconcile those quantities defined at their respective
      reference points.

      -  This presentation digs further into the discrepancy in OMA definitions existing in the link
      budget calculation and the one used in the TDECQ / TECQ penalty estimate, as reported
       originally in https://www.ieee802.org/3/dj/public/25_09/alloin_3dj_01b_2509.pdf

      -  The proposed solution is to use 𝑂𝑀𝐴!"#$% measured at the output of the reference
       receiver (as per SC 180.9.5) as the reference level for the computation of the transmitter
      penalty (𝑇𝐷𝐸𝐶𝑄 and 𝑇𝐷𝐸𝐶𝑄)(+). Additional editorial changes are presented to address
     comments #46.

  IEEE 802.3dj-   It considers comments #62 & #94 as an alternative approach                                                                      3

## Page 4

Outline


-  Various OMA quantities at different reference point in the receiver/equalizer
-  IEEE definitions of 𝑂𝑀𝐴!"#$%
    for ER, RINxOMA, overshoot
    for TDECQ estimate
    Which OMA for OMA – TDECQ metric in link budget?
- TECQ interpretation
-  𝑂𝑀𝐴!"#$% measurement interpretation
-  Results for 3 modules reported in
   https://www.ieee802.org/3/dj/public/25_09/alloin_3dj_01b_2509.pdf
-  Proposed editorial changes
- Summary of proposal of comments #1, #4 and recommendation
-  Alternative approach via comments #62, #94





  IEEE 802.3dj                                                                                                                                                                                                         4

## Page 5

Various OMA quantities @ reference receiver in D2.3



                                                                        Note: current D2.3 is ambiguous about
                                                      𝑂𝑀𝐴'(%$)?  where 𝑂𝑀𝐴'(%$)  is defined @ A, B, C
                      Reference Rx

                                                                      1% 𝑂𝑀𝐴!"#$%&                                                   A.                 B.          C.                                                                                                                            Pth3                          [+/-1,+/- 1/3]
  TX             BT filter              FFE         +                         Pth2        Slicer

                                                                                                                           Pth1
                   $ 𝑓𝑓𝑒= 1
                                                                                    𝑂𝑀𝐴!"#$%&
               𝑂𝑀𝐴*+,-. as measured on raw
             waveform per SC. 180.9.5                    𝑂𝑀𝐴//%                     * -B(1)
                                                                     DFE
    Notes:
                 1) With the use of a DFE, 𝑂𝑀𝐴'(%$) @ B ≠ 𝑂𝑀𝐴'(%$) @ C                                                                                 B = unnormalized
              With a DFE = 0, 𝑂𝑀𝐴'(%$) @ B = 𝑂𝑀𝐴'(%$) @ C                                                                                      DFE coefficient

                 2) With ∑𝑓𝑓𝑒= 1 , 𝑂𝑀𝐴'(%$) @ A = 𝑂𝑀𝐴'(%$) @ B

                 3) But in some cases, measured 𝑂𝑀𝐴*+,-. per SC. 180.9.5 ≠ 𝑂𝑀𝐴'(%$) @ A


  IEEE 802.3dj                                                                                                                                                                                                         5

## Page 6

ER, OMA measurements




𝑂𝑀𝐴!"#$% is measured
“before the reference
equalizer”





      IEEE 802.3dj                                                                                                                                                                                                         6

## Page 7

TDECQ measurement





 For the TDECQ report, 𝑂𝑀𝐴&'()* is
 used and measured “at the output
 of the reference equalizer”





  IEEE 802.3dj                                                                                                                                                                                                         7

## Page 8

Link budget: OMA-TDECQ




For Link budget calculation, it
is ambiguous whether the
𝑂𝑀𝐴!"#$% considered is
measured “before the
reference equalizer” or “on
the equalized signal”


Since 𝑂𝑀𝐴!"#$% -TDECQ is
understood as the “usable”
OMA of the TX as seen by the
reference RX, both quantities
need to be defined
consistently.





     IEEE 802.3dj                                                                                                                                                                                                         8

## Page 9

TECQ interpretation

                                     Example of a bandwidth limited transmitter:
    Amp                Ceq
                                        Green: BW limited signal with Ceq ≠0 and TECQ ≠0
𝑂𝑀𝐴&'()* = 𝑂𝑀𝐴!"#$%                                            Blue: ideal reference PAM4 signal, against which the
                                           transmitter TECQ penalty is assessed
                         freq
  Here, without any reflections affecting the low frequency, with dfe =0:
  𝑂𝑀𝐴&'()* measured at the equalizer output = 𝑂𝑀𝐴!"#$% measured at the equalizer input, TECQ is correct!

  What happens when reflections impact the low frequency (here destructively) , with dfe =0 ?

    Amp                                        Red: BW limited signal with with Ceq ≠0 and TECQ ≠0, but
                           Ceq                                            also impacted by reflections
𝑂𝑀𝐴&'()* ≠𝑂𝑀𝐴!"#$%
                                     𝑂𝑀𝐴&'()* ≠𝑂𝑀𝐴!"#$%
                         freq
                                 TECQ is assessed against an ideal PAM4 signal of smaller
                IEEE 802.3dj                               amplitude, yielding low TECQ => TECQ, CEQ are incorrect!        9

## Page 10

𝑂𝑀𝐴!"#$% measurement interpretation

                                                                    Module impulse responseConvolving impulse response with zero
mean random preceding symbol
                                                                          Flip it in timepatterns of SSPRQ equates to zeroing      One Mask
out pre- and post-cursors of the                                                              Reflection tail
impulse response thereby eliminating
impact of the reflections !

                  Zero out                             Zero out
                   postcursors > 3                         precursors > 3, if
                                                    any


                                                                       Step response


                                                                       𝑂𝑀𝐴!"#$%    𝑂𝑀𝐴&'()*



                                               Integrate

               IEEE 802.3dj                                                                                                                                                                                                       10

## Page 11

𝑂𝑀𝐴!"#$% measurement interpretation (cont.)
 The transfer function derived from the windowed impulse response properly reflects the module
 transfer function without the impact of the long tail reflections


  The Low frequency quantity reflects the ‘true’
  𝑂𝑀𝐴!"#$% estimate representative of the actual
  waveform without the impact of the reflections.
  The windowed impulse response also preserves
  the BW limitation expected from the actual
  module



    Amp                                                            Ceq                                 Amp                           Ceq                              ⇒ 𝑂𝑀𝐴!"#$% as per SC
                                                                                    180.9.5 is a better
𝑂𝑀𝐴&'()* ≠𝑂𝑀𝐴!"#$%                                    𝑂𝑀𝐴&'()* ≠𝑂𝑀𝐴!"#$%                 reference for TDECQ then
                                                                     𝑂𝑀𝐴&'()*
                         freq                                                                    freq

                IEEE 802.3dj                                                                                                                                                                                                       11

## Page 12

𝑂𝑀𝐴!"#$% estimate with SSPRQ / PRBS13Q

For 3 modules reported in https://www.ieee802.org/3/dj/public/25_09/alloin_3dj_01b_2509.pdf

𝑂𝑀𝐴!"#$% estimate based on PRB13Q remains close to the SSPRQ estimate, despite its pattern being
non-random. The 𝑂𝑀𝐴!"#$% estimate deviates significantly for module # 1 and #3 from the 𝑂𝑀𝐴&'()*

                       Module          #1      #2      #3
                        Txpower           4.10     4.10     4.10   dBm
                   𝑶𝑴𝑨𝒐𝒖𝒕𝒆𝒓 (SSPRQ)      3.13     3.28     3.37   dBm
                   𝑶𝑴𝑨𝒐𝒖𝒕𝒆𝒓(PRBS13Q)     3.18     3.30     3.37   dBm
                 𝑶𝑴𝑨𝑻𝑫𝑬𝑪𝑸 (SSPRQ)     2.49     3.25     3.93   dBm

                   𝑶𝑴𝑨𝒐𝒖𝒕𝒆𝒓 (SSPRQ) -
                 𝑶𝑴𝑨𝑻𝑫𝑬𝑪𝑸 (SSPRQ)     0.64     0.02     -0.56   dBm

     Note: 𝑂𝑀𝐴&'()*  is measured here @ B with DFE B = 0



              IEEE 802.3dj                                                                                                                                                                                                       12

## Page 13

𝑂𝑀𝐴!"#$% measurement interpretation (cont.)

Results with CD range for nominal module, 800GBASE- LR4:

                                                           !"          !"#$%&'()*+,-.
                                                                                         I01)(%234567(+89&:;<)$2=>?
                                                                      #$%&'()               *+,*
                                                                      *$%&'()               *+,-
                                                                       .,-$%&'()              *+/0





  CD effect translates into the presence of a notch that
  gradually chips away the IM-DD signal bandwidth, but
  the low frequency signal content is preserved

  => 𝑂𝑀𝐴!"#$% estimate unaffected !




              IEEE 802.3dj                                                                                                                                                                                                       13

## Page 14

Various OMA quantities @ reference receiver in D2.3

                                                                        Note: current D2.3 is ambiguous about
                                                      𝑂𝑀𝐴'(%$)?  where 𝑂𝑀𝐴'(%$)  is defined @ A, B, C
                      Reference Rx

                                                   A.                 B.          C.
  TX             BT filter              FFE         +          Slicer                                                                                                                                                         Pth3
                                                                                                                                                         Pth2  1%                   $ 𝑓𝑓𝑒= 1                                                                            𝑂𝑀𝐴!"#$%&                                                                                                                   𝑂𝑀𝐴!"#$%&                                                                                                                                                         Pth1
               𝑂𝑀𝐴*+,-. as measured on raw                                                    𝑂𝑀𝐴//%
             waveform per SC. 180.9.5                            * -b(1)
                                                                                                 Input to DFE:                                                         DFE                                                                                                                      [+/- 𝑂𝑀𝐴!"#$%&/2,+/-      1.  Because of the presence of the DFE, 𝑂𝑀𝐴//% at
        FFE output is a scaled version of 𝑂𝑀𝐴!"#$%& at                                               𝑂𝑀𝐴!"#$%& /6]
        the slicer input; As ∑𝑓𝑓𝑒= 1, the OMA
        referenced at the input to the FFE is identical to                                                                                       If DFE = b (b≥0 per Table 180-16)
            its output: 𝑂𝑀𝐴!"#$%& * (1+b)                                                      => 𝑂𝑀𝐴//% = 𝑂𝑀𝐴!"#$%& * (1+b)   in linear terms
      2.  However, the OMA referenced at the input to                                                            Important note:
        the FFE and derived from the equalizer output                                                                       Relationship holds for b referenced to 𝑂𝑀𝐴!"#$%&/2
      may still be different from the 𝑂𝑀𝐴*+,-. as                                                                                                      If referencing b to 𝑂𝑀𝐴*+,-./2 as in sub-note of
       measured per SC 180.9.5                                                                    Table 180-16, the relationship is 𝑂𝑀𝐴//% = 𝑂𝑀𝐴!"#$%& / (1-b)


  IEEE 802.3dj                                                                                                                                                                                                       14

## Page 15

Proposed edits to D2.3


1. Keep 𝑂𝑀𝐴&'()* as defined at the equalizer output (FFE+DFE), as suggested by its definition line 46 p485, and in
   agreement with the definition of the reference equalizer in 180.9.6.3. (i.e. point C from prior slide)




If specified accordingly, then 𝑂𝑀𝐴&'()* is correctly used to determine threshold levels Pth1, Pth2, Pth3 (as
currently in equations 180-1, 180-3, and depicted in Figure 180-11)





       => No changes !





        IEEE 802.3dj                                                                                                                                                                                                       15

## Page 16

Proposed edits to D2.3 (cont.)


       2. Do not attempt “to reference the 𝑂𝑀𝐴&'()* to the input to the FFE”, as the quantity to use to
         report the TDECQ penalty in eq. 180-12 should be 𝑂𝑀𝐴!"#$% as measured in SC 180.9.5

      2a: Delete L 53 p 482 as per comment #46.

=> Changes !



      2b. Replace quantity 𝑂𝑀𝐴&'()* in the report of the TDECQ penalty (Eq. 180-12), by 𝑂𝑀𝐴!"#$% as
     measured at the input to the reference equalizer (SC 180.9.5).



=> Changes !





          IEEE 802.3dj                                                                                                                                                                                                       16

## Page 17

Proposed edits to D2.3 (cont.)


   3. Replace quantity 𝑂𝑀𝐴&'()* in the report of the 𝑇𝐷𝐸𝐶𝑄)(+ penalty (Eq. 180-25, Eq. 180-26), by
  𝑂𝑀𝐴!"#$% as measured at the input to the reference equalizer (SC 180.9.5).





   => Changes !





  IEEE 802.3dj                                                                                                                                                                                                       17

## Page 18

Proposed edits to D2.3 (cont.)

        4. In Table 180-16, line 24, p482 : the DFE coefficient b(1) should be referenced to 𝑂𝑀𝐴&'()* /2
      measured at the output of the equalizer (FFE+DFE), not 𝑂𝑀𝐴!"#$% /2.

        b(1) Maximum may need to be updated from 0.3 to 0.43


We do not
recommend change
to the current DFE
normalization, as the
current normalization
is sufficient for its use
in the tap limit
equations  !



                                                                         => No Changes !
     => NO Changes !
              IEEE 802.3dj                                                                                                                                                                                                       18

## Page 19

Summary / proposal

   -  Currently, the TDECQ metric is associated with 𝑂𝑀𝐴&'()* measured on the equalized
     signal, while 𝑂𝑀𝐴!"#$% used in the link budget via the 𝑂𝑀𝐴!"#$% -TDECQ performance
     metric is measured on the un-equalized signal.

   -  With the extension to 15 tap reference equalizer (min 12 post-cursors), the two OMA
     quantities may differ significantly for modules impacted by certain reflections. Hence,
    the 𝑂𝑀𝐴!"#$% -TDECQ is no longer consistent across different modules.

   - We showed that the 𝑂𝑀𝐴!"#$% estimate measured as per CL 180.9.5 is not impacted by
    the presence of those reflections. It therefore constitutes the desired OMA reference
     level of the ideal PAM4 signal against which the TECQ penalty of the module should be
     assessed.

   -  The solution is therefore to use 𝑂𝑀𝐴!"#$%, as measured per SC 180.9.5, for the report of
    TDECQ/TECQ in eq. 180-12 , and eq.180-26 for the report of 𝑇𝐷𝐸𝐶𝑄)(+





  IEEE 802.3dj                                                                                                                                                                                                       19

## Page 20

Recommendation

 We recommend implementing the sole changes that are captured in edits proposed as
 2a/2b in slide 16 for TDECQ and as 3 in slide 17 for TDECQ-CER.

 It corrects ambiguities in the current spec, addresses the issue for modules where 𝑂𝑀𝐴!"#$%
 ≠ 𝑂𝑀𝐴&'()* and the usage of the quantity OMAouter- TDECQ in the link budget without
 consequences for nominal modules. It requires minimum editorial changes and does not
 alter the TDECQ and TDECQ_CER optimization procedure itself.





  IEEE 802.3dj                                                                                                                                                                                                       20

## Page 21

Alternative approach

           - Comments #62 & #94 proposed to change 𝑂𝑀𝐴!"#$% measurement at the output of
          equalizer with equalizer main tap fixed to unity.

           -  Together, comments #62 & #94 address the ambiguity when the two OMA quantities
         𝑂𝑀𝐴!"#$% and 𝑂𝑀𝐴&'()* may differ significantly for modules impacted by certain
           reflections.  It eliminates one of the 2 quantities.

           - TDECQ metric reported with 𝑂𝑀𝐴&'()* now determined by the constraint that main ffe Tap
         = 1, yields effectively Ceq ~ 0dB. The BW penalty (Eq. noise enhancement) captured in the
        Ceq metric, is taken out of TDECQ penalty and transferred to 𝑂𝑀𝐴&'()*

           -  For a nominal module, expect OMA and TDECQ to reduce by Ceq => change OMAmin and
        TDECQ/TECQ limits
    Amp                                                      Ceq >0 dB        Amp           Ceq = ~0 dB                          Ceq <0 dB         Amp

𝑂𝑀𝐴&'()* ≠𝑂𝑀𝐴!"#$%                                               𝑂𝑀𝐴&'()* ≠𝑂𝑀𝐴!"#$%                                 𝑂𝑀𝐴&'()* ≠𝑂𝑀𝐴!"#$%
                         freq                                                                         freq                                                                 freq
                IEEE 802.3dj                                                                                                                                                                                                       21

## Page 22

Alternative approach (cont.)

         - Comments #62 & #94 proposed to change 𝑂𝑀𝐴!"#$% measurement at output of equalizer
         with equalizer main tap fixed to unity.

                  !"#$"%          &'()*+,-*.,'/    0'12$3   0'12$4   0'12$5   607'8."(
   #1 & #4         &7                           $           593:      594;      5954     <$=>$'8.
       D2.3       3;$.*?@A5?("     B8)C##"M$N$3$      49;5      594:      59F3     <$##"$'8.
 #62 & #94                                              ##"C:M$N$3        49GH      49IG      49G3     <$##"$'8.
                                      B8)C##"C3JGMM$N$3$    59HG      594:      595G     <$##"$'8.
Other possible
normalization          G$.*?@A5?("      B8)C##"M$N$3$      59HF      594I      595O     <$##"$'8.
schemes              ;$.*?@A4?("      B8)C##"M$N$3$      5933      594;      5954     <$##"$'8.

         -  For a nominal module (Mod#2), expect OMA and TDECQ to reduce by Ceq (i.e. 0.3 to 0.5dB
          in above table)

         -  Moreover, the OMA measured at the output of the equalizer would be dependent on the
          fiber (thru. CD among other): i.e. it would respond to bandwidth changes in the
       *modulated* channel too, which is inconvenient

             IEEE 802.3dj                                                                                                                                                                                                       22

## Page 23

Additional edits to D2.3 (cont.) for comments #62 & #94


    It is understood that Heq(f) of the reference equalizer is the FFE portion of the FFE + DFE in Eq 180-9.





  The normalization of the sum of the FFE taps to unity should be taken out. Eq.180-10

      => Changes !

   Threshold definitions in Eq 180-1/3 need to change, as 𝐻$, 𝑓= 0 ≠1 ,



     => Changes !





  IEEE 802.3dj                                                                                                                                                                                                       23

## Page 24

Additional edits to D2.3 (cont.) for comments #62 & #94

     figure 180-11 with the threshold definitions in Eq 180-1/3 will have to change





       => Changes !





   And equations 180-4 thru. 180-8 needs to checked to account for the equalizer gain 𝐻$, 𝑓= 0  ≠1,
    and threshold changes

       => Changes ?





  IEEE 802.3dj                                                                                                                                                                                                       24

## Page 25

Additional edits to D2.3 (cont.) for comments #62 & #94


   And equations 180-4 thru. 180-8 needs to be checked to account for for the equalizer gain 𝐻$,( 𝑓=
   0 ) ≠1, and threshold changes


          => Changes ?





           => Changes ?





  IEEE 802.3dj                                                                                                                                                                                                       25

## Page 26

Alternative approaches – NOT recommended

  1) Address comments #46 only
         •  Corrects ambiguities in the spec., but requires yet a new definition of 𝑂𝑀𝐴  at the FFE
         input alongside 𝑂𝑀𝐴&'()* , if the later is kept at the equalizer output
         •   It does not address issue for modules where 𝑂𝑀𝐴!"#$% ≠ 𝑂𝑀𝐴&'()*
         •  Does not change interpretation of 𝑂𝑀𝐴!"#$% nor TDECQ penalty for nominal modules

  2) Implement changes per comments #62 , #94
         •  Corrects ambiguities in the spec.
         •  Addresses issue for modules where 𝑂𝑀𝐴!"#$% ≠ 𝑂𝑀𝐴&'()*
         •   It changes interpretation of 𝑂𝑀𝐴!"#$% and TDECQ penalty for nominal modules =>
         requires likely 𝑂𝑀𝐴!"#$% (𝑚𝑖𝑛) , 𝑂𝑀𝐴!"#$% (𝑚𝑎𝑥) and TDECQmax limit changes
         •  The new OMA reference is dependent on the fiber length. This issue needs to be
        addressed.

  3) Do nothing until SA ballot (we know the issue; we know how to correct it properly with the
  recommended solution)





  IEEE 802.3dj                                                                                                                                                                                                       26

## Page 27

Backup





  IEEE 802.3dj                                                                                                                                                                                                       27

## Page 28

Comments # 1 and #4





  IEEE 802.3dj                                                                                                                                                                                                       28

## Page 29

Comments # 50 and #52





  IEEE 802.3dj                                                                                                                                                                                                       29

## Page 30

Comments # 157 and #158





  IEEE 802.3dj                                                                                                                                                                                                       30

## Page 31

Comments #46





  IEEE 802.3dj                                                                                                                                                                                                       31

## Page 32

Comments #62





  IEEE 802.3dj                                                                                                                                                                                                       32

## Page 33

Comments #94





  IEEE 802.3dj                                                                                                                                                                                                       33

## Page 34

Thank you





IEEE 802.3dj                                                                                                                                                                                                       34
