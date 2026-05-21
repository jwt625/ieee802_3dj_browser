# Block error ratio using PCS-based measurements

## Page 1

Block error ratio using
PCS-based measurements
            (comment #210)

            Adam Healey
             Broadcom Inc.
        IEEE P802.3dj Task Force
          November 2024 (r1)

## Page 2

Introduction

• 174A.6.1 defines a block error ratio metric for inter-sublayer links (ISLs) in
 a PHY-to-PHY or extender path
• It is an estimate of the codeword error ratio that would be observed at the
 Reed-Solomon decoder at the end of the path
• It is based on errors observed at the receiver under test and it accounts for
  error ratio allocations made for ISLs that are not included in the test
• PMA-based error counters and the corresponding calculations are defined
• The procedure allows individual physical lanes to be tested one-at-a-time
• There are also provisions for the use of PCS-based measurements, but a
 complete test procedure is not defined
• This proposal addresses PCS-based measurements of block error ratio





IEEE P802.3dj Task Force, November 2024 (r1)                                                                                                           2

## Page 3

Interesting questions...

Why are PCS-based measurements needed?
• PCS-structured data may be needed to test a complete PHY that includes
 one or more AUIs


Why not measure the codeword error ratio directly?
• It would not include the impact of errors allocated to other ISLs (BERadded)
• Receiver testing may be done one physical lane at a time and some level
  of post-processing is required to combine the results





IEEE P802.3dj Task Force, November 2024 (r1)                                                                                                           3

## Page 4

Compare PMA- and PCS-based measurements

         PMA-based measurements                    PCS-based measurements
• Measured on an individual physical lane                • Measured across all PCS/physical lanes
• Measurements of individual lanes are combined      • Errors introduced on physical lanes other than the
  mathematically                                      lane under test may need to be removed


Description          PMA counter          PCS counter
Total blocks                  tbtcount                  FEC_cw_counter (48-bit)
Error-free blocks             tbecount(0)                 Mathematically derived [1]
Blocks with k errors          tbecount(k), k = 1 to 15      FEC_codeword_error_bin_i, i = 1 to 15 (32-bit)
Blocks with > 15 errors       tbecount(16)               FEC_uncorrected_cw_counter (32-bit)


    [1] FEC_codeword_error_bin_0 = FEC_cw_counter – FEC_corrected_cw_counter – FEC_uncorrected_cw_counter




    IEEE P802.3dj Task Force, November 2024 (r1)                                                                                                           4

## Page 5

PCS-based measurement of block error ratio

• Define the measured error histogram 𝐻𝑚𝑘based on the PCS counters
  (using the mapping shown on slide 4)
• If individual physical lanes are tested one-at-a-time, the measurements
  are combined using the procedure on slide 7
• Add the error ratio allocation for ISLs not included in the test (BERadded)
  using steps c) and d) defined in 174A.6.1.4
• Compute the block error ratio as defined in step e) of 174A.6.1.4





IEEE P802.3dj Task Force, November 2024 (r1)                                                                                                           5

## Page 6

Measurements of individual physical lanes

• Receiver testing includes the addition of stress (noise or jitter)
• Stress is sometimes added to only one lane of a multi-lane receiver due to
 equipment limitations, calibration complexities, etc.
• If stress can be added to all lanes simultaneously, the measured histogram
 can be used as is
• Otherwise, errors on unstressed lanes should be minimized since they will
 be (incorrectly) attributed to the lane under test





IEEE P802.3dj Task Force, November 2024 (r1)                                                                                                           6

## Page 7

Combining measurements from individual physical lanes

                                                                                                𝑖1. Let 𝐻𝑚(𝑖) 𝑘be the measured histogram with stress applied to lane
2. Let 𝐻𝑚(𝑢) 𝑘be the measured histogram with no stress applied to any lane
3. Initialize 𝐻𝑚𝑘to 𝐻𝑚(0) 𝑘and 𝑖to 1
4. Assign 𝐻𝑚𝑘the result of the following equation
                                  𝑘
                                                                  (𝑖)
           𝐻𝑚𝑘= ෍ 𝐻𝑚𝑗𝐻𝑚 𝑘−𝑗
                                 𝑗=0
5. Optionally de-convolve 𝐻𝑚(𝑢) 𝑘from 𝐻𝑚𝑘[1]
6. Increment 𝑖
7. If 𝑖< 𝑝(the number of lanes) then go to step 4

[1] This step removes errors from unstressed lanes from the result (𝑝– 1 deconvolutions for 𝑝lanes)


IEEE P802.3dj Task Force, November 2024 (r1)                                                                                                           7

## Page 8

A note about combining of error histograms

• To shorten the error histograms, 𝐻(16) is defined to be the probability of
 more than 15 errors in a block

    𝐻16 = ෍ 𝐺𝑘  where 𝐺(𝑘) is the unshortened error histogram

                𝑘>15
• The following equation is given for the combination of histograms 𝐻𝑥𝑘
 and 𝐻𝑦𝑘corresponding to independent error events
                𝑘
   𝐻𝑘= ෍ 𝐻𝑥𝑗𝐻𝑦𝑘−𝑗                 Equation (174A−3)
               𝑗=0
• This equation does not include all of the terms that will lead to more than
 15 errors in a block when 𝑘= 16
• The result is expected to be close in normal circumstances but it can be
 made exact with an additive term

IEEE P802.3dj Task Force, November 2024 (r1)                                                                                                           8

## Page 9

Possible adjustment to Equation (174A−3)

• No change for 𝑘= 0 to 15
• Modify equation for 𝑘= 16 as follows

                   16                     16         16
     𝐻16 = ෍ 𝐻𝑥𝑗𝐻𝑦16 −𝑗+ ෍ 𝐻𝑥𝑗 ෍ 𝐻𝑦𝑖
                  𝑗=0                   𝑗=1      𝑖=17−𝑗

                   Original equation   Adjustment to include
                                       missing terms





IEEE P802.3dj Task Force, November 2024 (r1)                                                                                                           9

## Page 10

Summary

• A definition of block error ratio using PCS-based measurements has been
  provided
• A small adjustment to the equation for the combination of error histograms
  should be considered for improved accuracy





IEEE P802.3dj Task Force, November 2024 (r1)                                                                                                          10
