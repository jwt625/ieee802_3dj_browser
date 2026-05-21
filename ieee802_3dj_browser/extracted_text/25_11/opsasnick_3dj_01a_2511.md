# Update (12 Nov)

## Page 1

802.3dj D2.2
        Comment Resolution
              Logic Track


                 Gary Nicholl (Cisco), Logic Track Lead Editor
                Matt Brown (Alphawave Semi), 802.3dj Chief Editor
                Eugene Opsasnick (Broadcom), Logic Editor





November 2025                                                   IEEE P802.3dj Task Force                                                                1

## Page 2

Introduction


  ●  This slide package was assembled by the 802.3dj editorial team to provide
     background and detailed resolutions to aid in comment resolution.
  ●  Specifically, these slides are for the various logic-track comments.





November 2025                                                   IEEE P802.3dj Task Force                                                                2

## Page 3

Stateless Decoder


                  Comments [#32, #392, #93]





November 2025                                                   IEEE P802.3dj Task Force                                                                3

## Page 4

Stateless Decoder
 Comments #32, #392





November 2025                                                   IEEE P802.3dj Task Force                                                                4

## Page 5

Stateless Decoder
 Comments #93

 Stateless Decoder
 Comments #32, #392





                                                  This grammatical error can be fixed along with
                                                   the any updates to the wording for comments #32
                                   & #392.





November 2025                                                   IEEE P802.3dj Task Force                                                                5

## Page 6

Stateless Decoder
 Comments #32, #392

  ●  Updates from D2.0 to D2.1 to Clause 119 (in July) included:



 Update the 3rd paragraph of 119.2.5.3 “Reed-Solomon decoder” with an added sentence:

          If bypass error indication is not supported or not enabled, when the Reed-Solomon decoder determines that
       a codeword contains errors that were not corrected, it shall cause the PCS receive function to set every 66-bit
       block within the two associated codewords to an error block (set to EBLOCK_R). This may be achieved by
         setting the synchronization header to 11 for all 66-bit blocks created from these codewords by the
      256B/257B to 64B/66B transcoder. When the stateless 64B/66B decoder is used as defined in 119.2.5.8.2,
        then the first four 66-bit blocks following the uncorrected codewords shall also be set to an error block.



  ●  One condition is not covered or explained well:
       ○  When the next codeword after an uncorrectable codeword contains the alignment markers,
            those alignment markers are removed before the descrambler and the descrambler entends
             the error (past the AMs) to the first 4 66-bit blocks after the AMs.



November 2025                                                   IEEE P802.3dj Task Force                                                                6

## Page 7

Stateless Decoder
 Comments #32, #392

                                              When No AMs:

                                                    The 1st 257-bit block of the next
                                                       codeword after an uncorrectable
                                                       codword can be corrupted be the
                                                               descrambler.





                                                            With AMs:

                                                     The 257-bit block after the AMs of the
                                                                next codeword can be affected by the
                                                               descrambler.





November 2025                                                   IEEE P802.3dj Task Force                                                                7

## Page 8

Stateless Decoder
 Comments #32, #392

 Update the 3rd paragraph of paragraph in 119.2.5.3 “Reed-Solomon decoder” again:

          If bypass error indication is not supported or not enabled, when the Reed-Solomon decoder determines that
       a codeword contains errors that were not corrected, it shall cause the PCS receive function to set every 66-bit
       block within the two associated codewords to an error block (set to EBLOCK_R). This may be achieved by
         setting the synchronization header to 11 for all 66-bit blocks created from these codewords by the
      256B/257B to 64B/66B transcoder. When the stateless 64B/66B decoder defined in 119.2.5.8.2 is used, then
        the first four 66-bit blocks (accounting for any alignment marker removal) following the associated codewords
         shall also be set to error blocks.





November 2025                                                   IEEE P802.3dj Task Force                                                                8

## Page 9

Deskew State Diagrams


                   Comments #366, #374





November 2025                                                   IEEE P802.3dj Task Force                                                                9

## Page 10

Deskew State Diagrams - Clause 184 and 186
 Comment #366 and #374





   ●   In both state diagrams the value of alignment_status / pma_align_status is exactly the same as
        alignment_valid / pma_alignment_valid. The [pma_]alignment_valid variables have “complete”
          definitions, making the “status” variables unnecessary.
   ●  The enable_deskew variables are set but never used.
   ●   Both state machines do not add information in a meaningful way and can be removed.

November 2025                                                   IEEE P802.3dj Task Force                                                               10

## Page 11

Deskew State Diagrams - Clause 184 - other changes 1
 Comment #366

 Delete unused variables in 184.7.2.2 :
  alignment_status
     A Boolean variable set by the deskew process to reflect the status of the X polarization symbol stream to Y polarization
        symbol stream alignment. Set to true when the polarization symbol streams are synchronized and aligned and set to false
         otherwise.
  alignment_valid
     A Boolean variable that is set to true if the polarization symbol streams are aligned. Polarization symbol streams are
         considered to be aligned when dsp_lock<x> is true for both x, each polarization symbol stream has a unique identifier
        (dsp_ps_id<0> is different from dsp_ps_id<1>), and the polarization symbol streams are deskewed. Otherwise, this
         variable is set to false.
  all_locked
     A Boolean variable that is set to true when dsp_lock<x> is true for both x and is set to false when dsp_lock<x> is false
          for either x.
  enable_deskew
     A Boolean variable that set to true when deskew is enabled and set to false when deskew is disabled. Received symbols
      may be discarded whenever deskew is enabled.



November 2025                                                   IEEE P802.3dj Task Force                                                                    11

## Page 12

Deskew State Diagrams - Clause 184 - other changes 2
 Comment #366

  Replace all instances of alignment_status with alignment_valid
  ●  In 184.3:
   The SIGNAL_OK parameter is set to OK when alignment_status (see 184.7.2.2) is true and FAIL when alignment_status is false.
  ●  In 184.5.7:
   Inner_FEC_corrected_cw_counter
       A 32-bit counter that counts once for each corrected FEC codeword processed by any of the 32 BCH decoders when alignment_status is
             true.
   Inner_FEC_uncorrected_cw_counter
      A 32-bit counter that counts once for each uncorrected FEC codeword processed by any of the 32 BCH decoders when alignment_status
              is true.
   Inner_FEC_total_bits_counter
      A 64-bit counter that counts once for each bit processed by any of the 32 BCH decoders when alignment_status is true.
   Inner_FEC_corrected_bits_counter
      A 64-bit counter that counts once for each bit corrected by any of the 32 BCH decoders when alignment_status is true.
   Inner_FEC_cw_counter
      A 48-bit counter that counts once for each FEC codeword received when alignment_status is true.
   Inner_FEC_codeword_error_bin_k
      A set of k+1 32-bit counters where k = 0 to 4. While alignment_status is true, for each Inner FEC codeword received with exactly k
           corrected (flipped) bits ….

November 2025                                                   IEEE P802.3dj Task Force                                                               12

## Page 13

Deskew State Diagrams - Clause 184 - other changes 3
 Comment #366


  ●  Remove Figure 184-10 and all references to it.
  ●  In 184.7.3:
        The Inner FEC shall also implement the deskew process as shown in Figure 184–10.

  ●  In 184.11.4.4 (PICS):





November 2025                                                   IEEE P802.3dj Task Force                                                               13

## Page 14

Deskew State Diagrams - Clause 186 - changes
 Comment #374


  ●  Remove Figure 186-18 and all references to it.
  ●  In 186.4.3:
        The 800GBASE-ER1 PMA shall also implement the deskew process as shown in Figure 186–18.

  ●  Delete unused variables in 186.4.2.1 variable definitions:
     ○  pma_align_status
     ○  pma_all_locked
     ○  pma_enable_deskew

  ●  Update text in 186.3.4.3 to clarify the deskew process.





November 2025                                                   IEEE P802.3dj Task Force                                                               14

## Page 15

ER1 State Diagrams


                 Comments #379, #386, #390





November 2025                                                   IEEE P802.3dj Task Force                                                               15

## Page 16

RAML_MAX_COUNT Constant
 Comment #379




                                                              There are a few pieces to this
                                                              remedy:

                                                                              1.  Change variable
                                                                  raml_max_count to a be
                                                                          defined as a constant.
                                                                              2.  Add the actual value to
                                                                           the constant definition.
                                                                              3.  Update the state
                                                                   diagram that uses this
                                                                              value.





November 2025                                                   IEEE P802.3dj Task Force                                                               16

## Page 17

RAML_MAX_COUNT Constant – Fix - 1



  ●   Current variable definition in 186.4.2.1 “Variables”:





  ●   Step 1: Remove the above variable definition and add a new Constant definition in a new
       186.4.2.1 “Constants” subclause (pushing the “Variables” subclause to 186.4.2.2):

     AM_INTERVAL
           The number of 257-bit blocks between alignment markers. For 800GBASE-R it is set to 327 664.





November 2025                                                   IEEE P802.3dj Task Force                                                               17

## Page 18

RAML_MAX_COUNT Constant – Fix - 2



  ●   Step 2: Replace the variable raml_max_count with the constant AM_INTERVAL in
       Figure 186-21.





November 2025                                                   IEEE P802.3dj Task Force                                                               18

## Page 19

FAM_lock restart (and FAWS_lock restart) - Fig. 186-19 and Fig. 186-17
 Comment #386





November 2025                                                   IEEE P802.3dj Task Force                                                               19

## Page 20

FAM_lock restart  - Figure 186-19
 Comment #386


                                                                                            (1) Setting fec_restart_lock to true
                                                                                                in 5_BAD state causes all 8
                                                                                instances of this state diagram to
                                                                                            restart the lock process.

                                                                                            (2) Each of the 8 instances resets
                                                                         fam_lock<x> to false in the
                                                                 LOCK_INIT state




                                                                                    Setting fam_lock<x> to false in the
                                                           5_BAD state is redundant and a little
                                                                                 misleading.

                                                            Remove this line from 5_BAD.





November 2025                                                   IEEE P802.3dj Task Force                                                               20

## Page 21

FAWS_lock restart  - Figure. 186-17
 Comment #386


                                                                                            (1) Setting pma_restart_lock to true
                                                                                                in 15_BAD state causes all 8
                                                                                instances of this state diagram to
                                                                                            restart the lock process.

                                                                                            (2) Each of the 8 instances resets
                                                                          faws_lock<x> to false in the
                                                                 LOCK_INIT state




                                                                                    Setting faws_lock<x> to false in the
                                                            15_BAD state is redundant and a
                                                                                                                              little misleading.

                                                            Remove this line from 15_BAD.





November 2025                                                   IEEE P802.3dj Task Force                                                               21

## Page 22

Frame_counter across state diagrams
 Comment #390





 The variable frame_counter appears in the state diagrams in figures 186-20 and 186-21, but the counter
  that is required is different in each diagram:
     -   Figure 186-20 is dealing with multiframe alignment for the tributary flows and uses a counter to verify
       the MFAS overhead is as expected in consecutive frames of the multiframe (i.e., that the MFAS OH
        follows the expected sequence of values), so it needs to count blocks in a frame. No changes
      needed to this diagram or variable.
     -   Figure 186-21 is dealing with the AML overhead, which appears only once per multiframe. As such,
         this diagram needs a different counter that counts blocks in a multiframe (i.e., between instances of
       the AML OH).
November 2025                                                   IEEE P802.3dj Task Force                                                               22

## Page 23

Frame_counter across state diagrams - Figure 186-20
 Comment #390




          There are 8 instances of the Fig. 186-20
            state diagram process.



          Each instance has a “frame_counter<x>”

         Comment #385 will update “frame_counter”
             to “frame_counter<x>” in this state diagram.





November 2025                                                   IEEE P802.3dj Task Force                                                               23

## Page 24

Frame_counter across state diagrams - Figure 186-21
 Comment #390




          There is one instance of the Fig. 186-20
            state diagram process.



         Change frame_counter_done to
           multiframe_count_done.

         Add new counter multiframe_counter (with
              editorial license).





November 2025                                                   IEEE P802.3dj Task Force                                                               24

## Page 25

Inner FEC Pad Scrambler


                      Comment #197





November 2025                                                   IEEE P802.3dj Task Force                                                               25

## Page 26

Inner FEC Pad Scrambler - the issue
 Comment #197

  ●   177.4.7.2 defines a 13-bit scrambler with a reference to Figure 94-6 and Equation 94-3.




  ●   Figure 94-6 is a PRBS13 generator, and needs to be modified slightly to be a self-sync scrambler





November 2025                                                   IEEE P802.3dj Task Force                                                               26

## Page 27

Inner FEC Pad Scrambler - new figure for 177.4.7.2
 Comment #197

  ●  Add a new figure to 177.4.7.2, based on Figure 94-6, but adding the data input.





November 2025                                                   IEEE P802.3dj Task Force                                                               27

## Page 28

PCS State Variables


                      Comment #362





November 2025                                                   IEEE P802.3dj Task Force                                                               28

## Page 29

PCS State Variables - 1
 Comment #362

 Current variables in question:

  restart_lock
        Boolean variable that is set by the PCS synchronization state diagram (see Figure 175–8) to restart the alignment marker lock
         process on all PCS lanes. It is set to true in the DESKEW_FAIL state or if restart_lock<z> is true for any z. It is set to false
        upon entry into the LOSS_OF_ALIGNMENT state.

  restart_lock<z>
        Boolean variable that is set by the PCS codeword monitor state diagram (see Figure 175–9) to restart the alignment marker
         lock process on all PCS lanes. It indicates that three consecutive uncorrected codewords are received for FEC codeword z
        where z = {A, B, C, or D}.

 Two Issues:
    1.  Two separate variables with same basic name (one is indexed) should be renamed to remove any
       confusion between them.
    2.   Restart_lock can be set to true by both a state diagram and by its own definition when another
        variable (restart_lock<z>) is set to true in a different state diagram.



November 2025                                                   IEEE P802.3dj Task Force                                                               29

## Page 30

PCS State Variables - 2
 Comment #362



                                                             Change to “three_bad_cw<z>”





  Change to “deskew_failed”




November 2025                                                   IEEE P802.3dj Task Force                                                               30

## Page 31

PCS State Variables - 3
 Comment #362

 New Variable definitions:


  deskew_failed
        Boolean variable that indicates the pcs synchronization process failed to identify 16 unique PCS lanes and is used to set the
          restart_lock variable. The value of deskew_failed is set by the PCS synchronization state diagram (Figure 175–8).

  three_bad_cw<z>
        Boolean variable that is set by the PCS codeword monitor state diagram (Figure 175–9) and is used to set the restart_lock
          variable. It indicates that three consecutive uncorrected codewords are received for FEC codeword z where z = {A, B, C, or
        D}.
  restart_lock
        Boolean variable that is used to restart the alignment marker lock process on all PCS lanes (see Figure 119-12). Its value is set
          to true if deskew_failed is true or if three_bad_cw<z> is true for any z. Otherwise, this variable is set to false.





November 2025                                                   IEEE P802.3dj Task Force                                                               31

## Page 32

Thank you





November 2025                                                   IEEE P802.3dj Task Force                                                               32
