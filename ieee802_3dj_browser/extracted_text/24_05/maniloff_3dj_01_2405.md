# 800GBASE-LR1 Frequency Tuning and Tuning Range Specifications

## Page 1

800GBASE-LR1 Frequency Tuning and Tuning Range Specifications


Supporting contribution for D1.0 comment #380



Eric Maniloff, Ian Betty – Ciena
Kishore Kota - Marvell



IEEE P802.3dj




May 2024, Annapolis, MD





                                                                                                                  IEEE 802.3dj

## Page 2

Proposed Normative Laser Frequency Accuracy and Tuning Range
Requirement

   • The fundamental laser frequency requirements that needs to be normative in
   800GBASE-LR1 to enable a simple acquisition algorithm are:
        • Rx laser shall be able to tune ± MAX GHz.
        •  Tx laser shall be guaranteed to be within ± MAX GHz over all operating conditions
       and life.
   • We are open to discussion on what is the appropriate value for MAX in the
    context of enabling unlocked lasers.
        •  Defined as the absolute guaranteed accuracy for an unlocked Tx laser over all operating
         conditions and life.
        • DSP acquisition algorithm will not practically drive the selected maximum value.
        •  In previous work sessions there has been discussion of as much as a ± 10GHz allocation
          for over-life aging.
        •  Additional discussion on this is required to remove TBD’s


                   Copyright © 2024 OIF
                                                                                                       2
                   oif20XX.nnn.vv                                                                                                                                                                   2
                                                                                                           IEEE 802.3dj

## Page 3

Coherent lasers / control overview


                                  shared laser
                             DP-                                                     DP-
                   Laser                                                                                                       Laser
                               Modulator                                                        Modulator


        DSP                ICR                                                     ICR          DSP



                             Two laser                    Tx           DP-                                                     DP-                Tx
                     Laser         Modulator                                                        Modulator             Laser

       DSP                                                                                            LO
                   LO                             ICR                                                     ICR              DSP



•  Typical coherent implementation uses a shared laser for both Tx & Rx (LO)

•  The optics design & specifications ensure that the frequency difference between the two lasers (IF) is
   small enough to be removed at the DSP Rx

•  Moving to unlocked lasers, the MAX frequency error will exceed the DSP ability to digitally lock





                                                                                                                                                                                                             3
                                                                                                           IEEE 802.3dj

## Page 4

Two laser solutions


•  With separate Rx and LO lasers, only the LO will tune
      •  Tx has no means of determining offset
      • LO will tune to align with Received signal


• LO tuning range (MAX) must accommodate the worst-case Tx frequency inaccuracy



                            Two laser                  Tx           DP-                                                     DP-                Tx
                  Laser         Modulator                                                        Modulator             Laser

      DSP                                                                                            LO
                 LO                           ICR                                                     ICR              DSP



                LO frequency tune

            LO


                  Rx Signal
                                                                                                                                                                                                          4
                                                                                                       IEEE 802.3dj

## Page 5

Shared Laser Solutions


•  With a shared laser, both lasers will tune


•  Tuning rates and ranges require specifications




                                 Shared laser
                               DP-                                                     DP-
                     Laser                                                                                                       Laser
                                 Modulator                                                        Modulator


         DSP                ICR                                                     ICR          DSP





                                                                                                                                                                                                          5
                                                                                                       IEEE 802.3dj

## Page 6

Mixed Solutions



• LO tuning range (MAX) must accommodate the worst-case Tx frequency inaccuracy


•  Since module B Tx does not tune, Module A Laser must have sufficient range to accommodate
  worst case frequency offset
      •  Support for single-laser solutions with a limited tuning range would be incompatible with dual-
       unlocked lasers.





                                       DP-                                      DP-                Tx
                           Laser                                                                                              Laser                                          Modulator                                       Modulator


                                                                                                   LO
                     DSP           ICR                                      ICR              DSP


                 Module A                                                       Module B





                                                                                                                                                                                                          6
                                                                                                       IEEE 802.3dj

## Page 7

Justification using Laser Implementation Examples

1. Separate Tx + LO lasers, both unlocked: ± MAX GHz                                                                                                                         Interop Operation
      a. Don’t move the Tx (because you don’t know how)                                                                    •   1 to 1: No issue
     b. LO moves to lock on Rx input (vendor optimized procedure, no standard implications)            •   2 to 2: Standards algorithm
                                                                                                                                                            •   3 to 3: No issue2. Shared Tx+LO laser, unlocked ± MAX GHz
                                                                                                                                                            •   1 to 2: Standards algorithm, 2 does
      a. Move laser to minimize offset at Rx at the agreed slew rate to an agreed target                      not know it is the only one moving.
         offset. Dead zone for offset, before moving algorithm kicks in again.                                      •   2 to 3: Standards algorithm, 2 does
3. Separate Tx + LO lasers, Tx locked to ± 3GHz, Rx locked or unlocked but Rx needs ± MAX           not know it is the only one moving.
  GHz of tuning range.                                                                                                                       •   3 to 1: No issue
                                                                                                                                                            •   4a to 4a: No issue
      a. Don’t move Tx (because it is close enough)
                                                                                                                                                            •   4a to 3: No issue
     b. LO moves to lock on Rx input ± MAX GHz regardless of whether Rx has a locker or not                                                                                                                                                            •   4a to 2: Standards algorithm, 2
        (vendor optimized procedure, no standard implications.)                                        does not know it is the only one
4. Shared Tx+LO laser locked to ≤ ±3GHz                                                                   moving. Note that #4a is
                                                                                                          dependent on #2 operation to
      a. Natural desire is to say Tx and Rx do not move because they are close enough, but this            acquire, not ideal.
       causes interop issues with #1.                                                                                                 •   4a to 1: Broken because 4a Rx will
     b. Needs to use the same algorithm as #2. Does not stop a vendor building                         not lock because neither Tx
                                                                                            moves
         this implementation, but it must be possible to move the laser by ± MAX GHz regardless
         of being locked.
                                                                              Unlocked #1      c. Although Ethernet is bidirectional, there is a general expectation that a unidirectional
                                                                                     favored over locked       connection will establish lock and allow BER measurement of the link. Note the Rx on
                                                                         #4       #4a is dependent on the Tx of #2 to fall into the lock range and therefore fails this test.


                                                                                                          7
                                                                                                                                                                                                                  7
                                                                                                                IEEE P802.3dj

## Page 8

FW Driven Hunt for Acquisition Procedure



• We agree with the the hunt for                                    • We agree on this procedure.
   acquisition procedure proposed by                                                                                  •  Agree laser aging is deterministic
  Kishore Kota in kota_3dj_01a_2403.pdf
  when references to ± 10GHz are
  changed to ± MAX GHz.
• We can agree with the high level offset
   targets: Stop laser frequency adjustments                                                                               ± MAX
   at ± 250MHz; dead-zone before re-adjusting
   starts again up to ± 400MHz, thus providing
   margin to a ± 900MHz worst case relative
   offset specification.
•  Laser frequency maximum change
   during hunt for acquisition procedure
  needs to be specified.
       •  Work required to remove TBD’s

                                               ± MAX



                                                                                                           8
                                                                                                                                                                                                                    8
                                                                                                                  IEEE P802.3dj

## Page 9

Tx additions for 800GBASE-LR1



•  Currently the 800GBASE-LR1 Tx specifies a
  ±TBD frequency range for the Tx


•  The following should be added:
      • Maximum Tx laser frequency slew rate:
       Preacquisition [Units GHz/s]


      • Maximum Tx laser frequency slew rate:
       Post acquisition [Units GHz/ms]


      •  Laser Relative Frequency tracking accuracy
        [Units GHz]


•  Details of the values to be added after
  discussion





                                                                                                                                                                                                          9
                                                                                                       IEEE P802.3dj

## Page 10

Summary



• We have agreement on the high-level algorithm to be implemented to allow unlocked lasers to
  be used in 800GBASE-LR1



• A number of new parameters will be needed to fully define this approach



•  Moving forward details will be included in subsequent drafts of 802.3dj





                                                                                                                                                                                                     10
                                                                                                       IEEE P802.3dj

## Page 11

Thanks!





                                                                                                                                                                                                   11
                                                                                                    IEEE 802.3dj
