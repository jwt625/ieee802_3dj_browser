# Editorial Team Comment Resolution Background - Logic Topics

## Page 1

802.3dj D1.3
        Comment Resolution
               Logic Track


                  Gary Nicholl (Cisco), Logic Track Lead Editor
                 Eugene Opsasnick (Broadcom), Logic Editor
                 Matt Brown (Alphawave Semi), 802.3dj Chief Editor





-    September 2024                                                 IEEE P802.3dj Task Force                                                               1

## Page 2

Introduction


    ●  This slide package was assembled by the 802.3dj editorial team to provide
       background and detailed resolutions to aid in comment resolution.
    ●  Specifically, these slides are for the logic track comments





-    September 2024                                                 IEEE P802.3dj Task Force                                                               2

## Page 3

Decoding (Clause 177)


                        Comments: #274





-    September 2024                                                 IEEE P802.3dj Task Force                                                               3

## Page 4

Comment #274 - proposed changes


    ●  Comment #274 recommended to split the receive path into two branches:
          ○   Main (center) branch: contains PAM4 soft information for Inner FEC decoding process
          ○   Side branch provides the hard-decision decoded PAM4 symbol (and bits) used for sync and test pattern checkers





-    September 2024                                                 IEEE P802.3dj Task Force                                                               4

## Page 5

Comment #274 - proposed text


   177.5.1 PAM4 decoding                                              177.5.2 Inner FEC synchronization
                                                                     <Contains first 6 paragraphs in 177.5.2>
   The PAM4 decoding function includes inverse 1/(1+D) mod 4 precoding as       Insert following sentence at the beginning of 2nd paragraph:
    specified in 177.5.1.1 and inverse Gray mapping as specified in 177.5.1.2.        “Inner FEC synchronization may be performed on PAM4 decoded
   Although the PAM4 decoding function is depicted as a discrete, serial              bit-pair stream using hard-decision decoding.”
    function in Figure 177–2, The hard-decision PAM4 decoding function is
    depicted as a separate branch for synchronization and test pattern checkers in     177.5.3 Pad removal
    Figure 177-2, the soft-decision PAM4 decoding used for Inner FEC decoding     <Contains last 2 paragraphs in 177.5.2>
    process may be implemented anywhere in the receive function providing the
    net behavior is the same.





-    September 2024                                                 IEEE P802.3dj Task Force                                                               5

## Page 6

SM-PMA and InnerFEC Skew
                 Constraints



                     Comments: <452, 26, 27>





-    September 2024                                                 IEEE P802.3dj Task Force                                                               6

## Page 7

SM-PMA / InnerFEC Skew
   Comments <452, 26, 27>


    Several comments received related to TBDs in skew constraints subclauses in Clause 176 (SM-PMA) and Clause 177 (IMDD InnerFEC)





-    September 2024                                                 IEEE P802.3dj Task Force                                                               7

## Page 8

SM-PMA / InnerFEC Skew
   Comments <452, 26, 27>
                                                                                              Clause 177 (IMDD Inner FEC))
                  Clause 176 (SM-PMA)





        In both cases the skew constraints subclauses need to be completed (176.9 and 177.8)


      As pointed in in comment #26 and #27, the skew at each physical instantiated interface is defined in 116, 169, and 174 and also the
      numbers. The PMA skew constraints may be derived from these.


      There is no intent to change the skew reference points and or skew numbers from what is currently in the draft.

      However the description of the various skew reference points may need to be updated to reflect the more complicated stackups that are
       permitted in 802.3dj (e.g. co-located BM-PMA + SM-PMA + InnerFEC, etc)




-    September 2024                                                 IEEE P802.3dj Task Force                                                               8

## Page 9

SM-PMA / InnerFEC Skew
   Comments <452, 26, 27>

       Let’s consider Clause 169 (800GbE) as an example to facilitate discussion



                                                  Skew points SP1-SP6 are defined as follows:





                                                                  Note: SP1 and SP6 are the only skew points directly related to the PMA.
                                                              SP2,3,4 and 5 are all related to the PMD.




    Observation: The skew definitions in 116/169 (as above) are not self-consistent with the definitions in 120/173.
-    September 2024                                                 IEEE P802.3dj Task Force                                                               9

## Page 10

Current skew and skew variation numbers are specified as follows:
  SM-PMA / InnerFEC Skew
   Comments <452, 26, 27>





-    September 2024                                                 IEEE P802.3dj Task Force                                                               10

## Page 11

SM-PMA / InnerFEC Skew                The challenge is that in 3dj there is no longer just a single PMA sublayer                                                                between SP1 and SP2. There can be a combination of a number of
                                                                                      different (but always co-located) sublayers as shown below:   Comments <452, 26, 27>



                                                                                             800GAUI-n
                                                  SP1


                                                                                         BM-PMA
                                                                    BM-PMA                                                                              SM-PMA
                                                   BM-PMA   SM-PMA                        SM-PMA
                                                                    SM-PMA    InnerFEC
                                                                                                               InnerFEC



                                                                      PMD service interface
                                                  SP2

                                                                  PMD


                                                             However in all these cases the location of SP1 and SP2 are not be
                                                                   changed, and neither are the values.

                                                       SP1 is at the output of the AUI-n closest to the PMD and SP2 is at the
                                              PMD input




-    September 2024                                                 IEEE P802.3dj Task Force                                                               11

## Page 12

SM-PMA / InnerFEC Skew
   Comments <452, 26, 27>


    PROPOSAL

     Change the definition of SP1 and SP6 in 169.5 as follows::



                                                                 SP1 on the output of the 800GAUI-n interface closest to the PMD





                                                 SP6 on the input of the 800GAUI-n interface closest to the PCS or DTE 800GXS


      Make similar changes in 116.5 and 174.5





-    September 2024                                                 IEEE P802.3dj Task Force                                                               12

## Page 13

SM-PMA / InnerFEC Skew
   Comments <452, 26, 27>


     Changes to 177.8 “Skew constraints”

           I think this section can be deleted because if the PMD service interface is physically instantiated then the skew at SP2 and SP5 are defined in
       the corresponding PMD clauses (because the skew is defined at input/output for the PMD). No need to duplicate this in the InnerFEC clause.

      Also SP1 has nothing to do with the InnerFEC sublayer, there is no need to mention anything about that either.





-    September 2024                                                 IEEE P802.3dj Task Force                                                               13

## Page 14

SM-PMA / InnerFEC Skew
   Comments <452, 26, 27>


     Changes to 176.8 “Skew constraints”

      This should probably be updated along the lines of 120.5 and 173.5 to capture the skew and skew variation requirements at SP1 and SP6 (as
      these are are actually defined at the input and output of the PMA sublayer).

           I think these is no need to include anything about SP2 or SP5 (unlike what was done in the past) as these two skew points are effectively
      defined at the input/output of the PMD at the PMD service interface.





-    September 2024                                                 IEEE P802.3dj Task Force                                                               14

## Page 15

SM-PMA / InnerFEC Skew
   Comments <452, 26, 27>


     More thoughts. Does the introduction of the XAUI Channel and XAUI Component change any of this. Maybe the skew points at SP1 and Sp6
      should now be defined as part of the AUI Component and not the SM_PMA ?



                                                                                  SInce SP1 is defined at the output of the AUI-n closest to
                                                                                           the PMD, isn’t it now defined at the input of the C2M
                                                                         Component and not the input of the PMA (as it used to
                                                                                       be) .



                                                                       Maybe the updated definition of SP1 I came up with
                                                                                                              earlier:
                                                                            “SP1 on the output of the 800GAUI-n interface closest to
                                                                                          the PMD”
                                                                                 Should be further refined to:
                                                                            “SP1 on the 800GAUI-n interface , at the input of the AUI
                                                                         Component closest to the PMD “





-    September 2024                                                 IEEE P802.3dj Task Force                                                               15

## Page 16

SM-PMA / InnerFEC Skew
   Comments <452, 26, 27>


       ●   There are issues with the skew definitions in 180/182. The skew and skew variation numbers are different for 200GbE/400GbE and
             800GbE/1.6T, whereas these clauses use the same numbers for all rates. Need to update more aligned with the approach taken in
              clauses 178/179, i.e. different specs for 200G/400G versus 800G/1.6T

       ●   Clause 181/183 The skew numbers are incorrect. They are based on 200G/400G (Clause 116) whereas they should be based on
           800G (Clause 169)





-    September 2024                                                 IEEE P802.3dj Task Force                                                               16

## Page 17

Topic


                        Comments: <#s>





-    September 2024                                                 IEEE P802.3dj Task Force                                                               17
