# Codeword Error Rate and Hyper Spherical TDECQ

## Page 1

Codeword Error Rate and Hyper-
Spherical TDECQ

Ahmad El-Chayeb – Keysight Technologies
David Leyba – Keysight Technologies


Addressing comment #1 against IEEE P802.3dj D2.0

Current definition for TDECQ points to clause 121.8.5.1 where TDECQ is calculated at a pre-FEC target SER. This definition is not a
very good indicator of link performance  Re-define TDECQ and extend it to CER (codeword error ratio) to have better correlation
with link performance. CER TDECQ definition need to be technically and economically feasible. A subsequent presentation will be
provided at a later ad-hoc meeting.

                                                                                                                                                         1                                                IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 2

Supporters

• Adee Ran, Cisco
• Ali Ghiasi, Ghiasi Quantum/Marvell
• Brian Welch, Cisco
• Hai-Feng Liu, HG Genuine
• John Calvin, Keysight Technologies
• John Johnson, Broadcom
• Marco Mazzini, Cisco
• Mark Kimber, Semtech
• Mike Dudek, Marvell
• Vasudevan Parthasarathy, Broadcom





                                                                                                                                                       2
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 3

AGENDA


1. Introduction

2. TDECQ in the Current Draft (IEEE P802.3dj D2.0)

3. Codeword Error Rate TDECQ

4. A Geometric Perspective – Rectangular TDECQ

5. Approximating CER TDECQ – Hyper-Spherical TDECQ

6. Experimental Data

7. Summary



                                                                                                                                                    3

## Page 4

AGENDA


1. Introduction

2. TDECQ in the Current Draft (IEEE P802.3dj D2.0)

3. Codeword Error Rate TDECQ

4. A Geometric Perspective – Rectangular TDECQ

5. Approximating CER TDECQ – Hyper-Spherical TDECQ

6. Experimental Data

7. Summary



                                                                                                                                                    4

## Page 5

Introduction

• The current definition of TDECQ is calculated at a theoretical pre-FEC target SER that assumes errors are
  uncorrelated and randomly distributed.

• TDECQ is intentionally pessimistic and is not intended, as defined, to correlate to link performance (BER/FLR) as
  demonstrated by chayeb_3dj_01_2505.

• chayeb_3dj_01_2505 documented some of the challenges of TDECQ and potential areas for further study.

• chayeb_3dj_01_2505 and ghiasi_3dj_03_2501 proposed a Codeword Error Rate TDECQ calculated at a target
 CER (codeword error rate) instead of the current SER (symbol error rate) target.

• This presentation proposes a Codeword Error Rate TDECQ that can be implemented on real-time and sampling
  oscilloscopes, as well as an approximation method that speeds up the calculation of CER TDECQ

• This presentation proposes a technically sound and economically viable implementation for a codeword error rate
 TDECQ referenced in comment #1 against IEEE P802.3dj D2.0.




                                                                                                                                                       5
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 6

AGENDA


1. Introduction

2. TDECQ in the Current Draft (IEEE P802.3dj D2.0)

3. Codeword Error Rate TDECQ

4. A Geometric Perspective – Rectangular TDECQ

5. Approximating CER TDECQ – Hyper-Spherical TDECQ

6. Experimental Data

7. Summary



                                                                                                                                                    6

## Page 7

TDECQ in the Current Draft (P802.3dj D2.0)

Goal of TDECQ: Estimate the power penalty of a transmitter by finding the
maximum intrinsic receiver noise that still achieves the desired error
performance (currently specified as SER).


The methodology specified in the standards:

• Combines samples from each sample location, into histograms which
  represent an estimated pdf of the signal levels at the sample location,
                               𝑓𝑦𝑘(𝑦𝑘)
• Let 𝑛~𝑁0, 𝜎2 be a normal gaussian, then the SER is a function of 𝜎
  defined as:


                 𝑙=3                                                                                         IEEE 802.3bs – Clause 121.8.5.1
   𝑆𝐸𝑅𝜎= ෍ ෍      𝑄𝑦𝑘−𝑃𝑡ℎ𝑙−1  + 𝑄𝑃𝑡ℎ𝑙−𝑦𝑘                   𝑓𝑦𝑘𝑦𝑘                              𝜎             𝜎
                 𝑙=0 𝑘


• The maximum 𝜎 is found such that 𝑆𝐸𝑅𝜎≤𝑆𝐸𝑅𝑡𝑎𝑟𝑔𝑒𝑡

                                                                                                                                                       7
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 8

AGENDA


1. Introduction

2. TDECQ in the Current Draft (IEEE P802.3dj D2.0)

3. Codeword Error Rate TDECQ

4. A Geometric Perspective – Rectangular TDECQ

5. Approximating CER TDECQ – Hyper-Spherical TDECQ

6. Experimental Data

7. Summary



                                                                                                                                                    8

## Page 9

Codeword Error Rate TDECQ

Unwrapping the Histogram – Calculating the probability of error for each sample
• An alternative, but less efficient, methodology is to unwrap the level histograms as follows:

• Let:
  • 𝑖 be the symbol index
  • 𝑥𝑖 a sample from the target region of the symbol
  •  𝑙𝑖 the symbol value (0,1,2,3)
  • 𝑁 the number of symbols
  • 𝑉(𝑙𝑖) is the nominal level of the symbol
  • 𝑡ℎ𝑙𝑖 is the optimal threshold below the 𝑙𝑖 level

• The figure shows 𝑥𝑖 in blue, 𝑉(𝑙𝑖) in orange,
  and 𝑡ℎ𝑙𝑖 in red.





                                                                                                                                                       9
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 10

Codeword Errors

Unwrapping the Histogram





                             1                             𝑖=𝑁−1     𝑥𝑖−𝑡ℎ𝑙𝑖−1         𝑡ℎ𝑙𝑖−𝑥𝑖
  • We can define 𝑆𝐸𝑅𝜎= 𝑁σ𝑖=0  𝑄    𝜎   + 𝑄    𝜎

  • The above can be dissected to get a probability of error per symbol 𝑖 assuming 𝜎:

                                       𝑥𝑖−𝑡ℎ𝑙𝑖−1         𝑡ℎ𝑙𝑖−𝑥𝑖    ➢𝑃𝑒𝑟𝑟,𝑖(𝜎) = 𝑆𝐸𝑅𝑖𝜎= 𝑄      + 𝑄                                 𝜎            𝜎

    ➢𝑃𝑒𝑟𝑟,𝑖(𝜎) is then the probability of error for the specific instance of 𝑥𝑖 assuming receiver noise power 𝜎

   ➢Each 𝑥𝑖 includes ISI, transmitter and scope noise.

  • If symbols are organized into codewords of length d and we assume that the FEC can correct up to K errors a
    probability of codeword error for a given 𝜎 can be calculated using 𝑃𝑒𝑟𝑟,𝑖(𝜎)





                                                                                                                                                      10
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 11

Codeword Errors

Probability of 𝒌 Errors in a Codeword of length d, 𝑪𝒌,𝒅𝝈


• For a set of d symbols, 𝑃𝑒𝑟𝑟,𝑖𝜎  is the corresponding probability of error of the ith symbol
• The number of errors in the codeword follows a Poisson Binomial distribution
   ➢An extension of the Binomial distribution, where the probabilities of each trial are not identical
• This distribution, 𝐶𝑘,𝑑𝜎, can be calculated by convolving the individual symbol PMF’s together:
                                     −𝑃𝑒𝑟𝑟,𝑖𝜎  𝑘= 0   ➢The ith symbol has the PMF: 𝑝𝑖𝑘= ൝1                  where 1 indicates an error                                           𝑃𝑒𝑟𝑟,𝑖𝜎   𝑘= 1,
   ➢𝐶𝑘,𝑑𝜎= 𝑝0 𝑘∗𝑝1 𝑘∗⋯∗𝑝𝑑−1 𝑘
• Once the PMF is calculated, the probability of a correctable codeword is found by summing the first
 K entries of 𝐶𝑘,𝑑𝜎
• And the probability that the jth codeword is in error is:
                                          𝐾−1
                          𝑃𝑓𝑎𝑖𝑙,𝑗𝜎=1−෍ 𝐶𝑘,𝑑𝜎
                                             𝑘=0

                                                                                                                                                      11
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 12

Codeword Errors (con’t)




  • A 𝑑 symbol codeword can be made up of any 𝑑 distinct symbols from the pattern
                       𝑁
    ➢  There will be 𝑀=     available blocks
                            𝑑
    ➢  The Codeword Error Rate is then the mean of 𝑃𝑓𝑎𝑖𝑙,𝑗𝜎  over all blocks:

                                                    𝑀−1
                                                 1
                                𝐶𝐸𝑅𝜎 = 𝑀෍ 𝑃𝑓𝑎𝑖𝑙,𝑗𝜎
                                                                𝑗=0

  • The codeword error rate can calculated for both inner FEC and outer FEC codewords.





                                                                                                                                                      12
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 13

Codeword Error Rate Complexity




• Assuming an inner FEC codeword that is 64 symbols long
   ➢An SSPRQ is 216 −1 symbols
   ➢So, at least 𝑀= 1023 codewords need to be evaluated
   ➢Each codeword PMF requires 63 convolutions given a specific 𝜎 value
   ➢So, for each iteration using a 𝜎 value 64,449 convolutions are required


• The existing TDECQ method requires 1 convolution per 𝜎 value
    ➢There is additional computation to convert samples into histograms


• The complexity of the algorithm to exactly compute the Codeword Error Rate appears to be daunting





                                                                                                                                                      13
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 14

AGENDA


1. Introduction

2. TDECQ in the Current Draft (IEEE P802.3dj D2.0)

3. Codeword Error Rate TDECQ

4. A Geometric Perspective – Rectangular TDECQ

5. Approximating CER TDECQ – Hyper-Spherical TDECQ

6. Experimental Data

7. Summary



                                                                                                                                                    14

## Page 15

A Geometric Perspective – Rectangular TDECQ

Treat codewords as vectors in a d-dimensional space



• Let:
  • 𝑖 be the symbol index
  • 𝑥𝑖 a sample from the target region of the symbol
  •  𝑙𝑖 the symbol value (0,1,2,3)
  • 𝑁 the number of symbols
  • 𝑉(𝑙𝑖) is the nominal level of the symbol
  • 𝑡ℎ𝑙𝑖 is the optimal threshold below the 𝑙𝑖 level

• The figure shows 𝑥𝑖 in blue, 𝑉(𝑙𝑖) in orange,
  and 𝑡ℎ𝑙𝑖 in red.





                                                                                                                                                      15
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 16

Defining the Residual Vector

Center analysis at the origin



• Define the residual, 𝜇𝑖= 𝑥𝑖−𝑉(𝑙𝑖)


• We can group the residuals to create a d-
  dimensional residual vector,
 ➢eg ҧ𝜇= [𝜇0, 𝜇8, … 𝜇8(𝑑−1)]


• The above example uses the interleaving of 8
 symbol as specified in the standard for FECi.





                                                                                                                                                      16
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 17

A Geometric Perspective

The Noise Vector



• Let ത𝑛~𝑁(0, Σ) be a d-dimensional vector of the noise to be added, Σ is the covariance matrix of the
  added noise.
   ➢Assumed to be AWGN filtered by a 4th Order Bessel Thompson and any specified equalizers


• Combining the residual vector and noise vector results in the random variable ത𝑦= ҧ𝜇+ ത𝑛
                                                              1         ത𝑦−ഥ𝜇𝑇Σ−1 ത𝑦−ഥ𝜇
                                                                                   2  • Where the residual is the mean and having a pdf, 𝑓ത𝑦ത𝑦=        𝑒−1                                            2𝜋𝑑Σ


• Note: If the data samples come from sufficiently separated UI and only linear equalizers are used
  then independence of noise samples can be assumed, i.e. Σ ≈𝜎2𝑰, where 𝑰 is the identity matrix.





                                                                                                                                                      17
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 18

Probability of k Errors




• Can “easily” calculate the probability of 0 errors as:
                                   1                                                              ത𝑦−ഥ𝜇𝑇Σ−1                                                       2                   𝑃(0 𝑒𝑟𝑟𝑜𝑟𝑠) = න          𝑒−1                                                                          ത𝑦−ഥ𝜇𝑑ത𝑦
                                   𝑅  2𝜋𝑑Σ

   ➢where 𝑅 is a d-dimensional region centered at 0, where each dimension is bound by the upper and lower threshold (or
        +/- infinity) for that symbol.
  ➢NOTE: Each dimension has its own limit based on 𝒍𝒊
• For k>0, things are much more complicated
   ➢Need to take all regions R such that k dimensions are outside the thresholds and the other d-k dimensions are inside their
       respect thresholds.
    ➢If Σ ≈𝜎2𝑰 this results in the same results as the previous section

                                             𝑂𝑀𝐴
• For simplicity of analysis, assume that all thresholds are ±    from the nominal symbol level
                                                           6
   ➢Now, all symbol errors can be thought of as either too high or too low.




                                                                                                                                                      18
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 19

Probability of k Errors

Two-Dimensional Visualization


• The probability of exactly k errors is:

                 1                                    ത𝑦−ഥ𝜇𝑇Σ−1                               2                                               ത𝑦−ഥ𝜇𝑑ത𝑦  𝑝𝑘= ෍ න          𝑒−1
                  𝑐  2𝜋𝑑Σ       𝑐∈𝐶𝑑𝑘


• Where 𝐶𝑑𝑘  is a d-dimensional hypercube over
  the codeword space with exactly k symbol
  errors.


• Then the probability of k or more errors is
                        𝑘−1
             𝑃𝑓𝑎𝑖𝑙= 1 −෍ pk
                          𝑗=0

                                                                                                                                                      19
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 20

Probability of k Errors

Three-Dimensional Visualization


• An example of our simplified model using just
 d=3 length codewords.

• The Red dots are the potential codewords

• Blue box indicates region of 0 errors per code
 word

• Cyan boxes indicate region with 1 error per
  code word

• Green dots are the residuals, ҧ𝜇, from data
  samples





                                                                                                                                                      20
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 21

Regions with k Errors

64-symbol Codeword Example - Inner FEC

• Define a set of d-dimensional hypercubes, 𝐶𝑑𝑘,
                  𝑂𝑀𝐴
  all with sides of length
                         3
• Each region is centered at the point
      𝑂𝑀𝐴
                 𝑞0, 𝑞1, … 𝑞𝑑−1  , 𝑞𝑖∈−1,0,1
         3
  where,
                   𝑑−1
       ෍ 𝑞𝑖= 𝑘
                      𝑖=0
• The number of such regions is 𝐶𝑑𝑘 = 2𝑘𝑑                                           𝑘
• 64 symbols and up to 3 errors results in over
  333312 regions

• This appears to be an even more complex process


                                                                                                                                                      21
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 22

AGENDA


1. Introduction

2. TDECQ in the Current Draft (IEEE P802.3dj D2.0)

3. Codeword Error Rate TDECQ

4. A Geometric Perspective – Rectangular TDECQ

5. Approximating CER TDECQ – Hyper-Spherical TDECQ

6. Experimental Data

7. Summary



                                                                                                                                                    22

## Page 23

Can We Make it simpler?

Going Back to the Two-Dimensional Example


• Approximate the set of hypercubes as a single
  hypersphere

• Focus instead on the Euclidean distance from
  the ideal codeword location

• An estimate for the codeword error rate could
  be the probability that ത𝑦= ҧ𝜇+ ത𝑛 is contained
  within a sphere of radius 𝑟𝑘 centered at the
  ideal codeword location
• Essentially, CER ≈1 −Pr ത𝑦𝑇ത𝑦≤𝑟𝑘2





                                                                                                                                                      23
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 24

Approximating Codeword Error Rate TDECQ

Reduction to a Singular Dimension


                                            ത𝑦𝑇ത𝑦
• Define a new variable: 𝑟2 =
                              𝜎2
• For the case where ത𝑦~𝑁  ҧ𝜇, Σ  , 𝑟2 follows a
  generalized 𝜒2-distribution
• If Σ ≈𝜎2𝑰, then 𝑟2 follows the non-central
  𝜒2-distribution with d degrees of freedom and
                                             ഥ𝜇𝑇ഥ𝜇
  non-centrality parameter 𝜆=
                              𝜎2

                   𝑑, 𝜆)• With cdf 𝐹𝑟2(𝑟2;
• Then an approximation for the probability of
  at most k errors per codeword can be written
             2
            𝑟𝑘
  as: 𝐹𝑟2       ; 𝑑, 𝜆. Where 𝑟𝑘 is the radius of          𝜎2
  the circle representing at most k errors.


                                                                                                                                                      24
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 25

An Algorithm

(Hyper)-Spherical TDECQ

• Let 𝑟𝑘 be the target radius for up to k errors per codeword
• Let ҧ𝜇𝑖 be the 𝑖𝑡ℎ vector of sampled residuals out of N total vectors
• Define the probability of a correctable codeword for a given 𝜎 as:


                                     𝑁−1                                                       2                                1          𝑟𝑘       ҧ𝜇𝑖 𝑇ҧ𝜇𝑖
              𝐺𝜎= 𝑁෍ 𝐹𝑟2  𝜎2 ; 𝑑, 𝜎2
                                             𝑖=0

   ➢Find the maximum noise, 𝜎𝑔, such that 1 −G 𝜎𝑔  ≤𝐶𝐸𝑅𝑡𝑎𝑟𝑔𝑒𝑡

    ➢Calculate 𝜎𝑠=  𝐶𝑒𝑞−2𝜎𝑔2 + 𝜎𝑐2 to remove noise gain and include intrinsic channel noise

                        𝜎𝑟𝑒𝑓
• 𝑇𝐷𝐸𝐶𝑄= 10 log10           , where 𝜎𝑟𝑒𝑓is the noise margin of an ideal transmitter                           𝜎𝑠
• Note: For d=1, this can be reduced to an equivalent calculation of traditional TDECQ


                                                                                                                                                      25
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 26

Additional Considerations
Choice of 𝒓𝒌





                                                      2
                                                      𝑟𝑘
• Choose 𝒓𝒌 such that 1 −𝐶𝐸𝑅𝑡𝑎𝑟𝑔𝑒𝑡= 𝐹𝑟2    2   ; 𝑑, 0                                                  𝜎𝑟𝑒𝑓
                                                                                                                                     2
                                                                                                                                       𝑟𝑘   ➢The probability of a successful codeword is equal to the probability of being within the hypersphere of radius  2
                                                                                                                              𝜎𝑟𝑒𝑓
   ➢𝑟𝑘 = 𝜎𝑟𝑒𝑓  𝐹𝜒𝑑−1 1 −𝐶𝐸𝑅𝑡𝑎𝑟𝑔𝑒𝑡


• 𝜎𝑟𝑒𝑓 is calculated similarly to the existing method, assuming an idealized system

   ➢Assume symbol errors are iid with error probability 𝑃𝑒
              𝑂𝑀𝐴
   ➢𝜎𝑟𝑒𝑓=            4
              6 2 erfc−1 3𝑃𝑒
   ➢𝑃𝑒 can be derived from 𝐶𝐸𝑅𝑡𝑎𝑟𝑔𝑒𝑡 as the solution to 1 −𝐶𝐸𝑅𝑡𝑎𝑟𝑔𝑒𝑡= σ𝑖=0𝑘   𝑛𝑖𝑃𝑒𝑖(1 −𝑃𝑒)𝑛−𝑖





                                                                                                                                                      26
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 27

Additional Considerations

Efficient Calculation of Non-Central Chi-Square CDF



• The non-central Chi-Square CDF,     𝑟2; 𝑑, 𝜆   , does not have a closed form solution                               𝐹𝑟2
• “Exact” Numerical solutions exist, but are computationally complex

• Tables could be generated for pairs of values, (𝑟, 𝜆), to speed up computations

• For calculations in this presentation the following estimate1 is used:


                             1        𝑑−1                   𝑟2; 𝑑, 𝜆 ≈1 erfc    𝑟− 𝜆−            log 𝑟−log  𝜆             𝐹𝑟2
                       2     2         2 𝑟−  𝜆





         1 - Fraser, D.A.S. & Wu, Jianrong & Wong, Augustine. (1998). An approximation for the noncentral chi-squared
             distribution. Communications in Statistics - Simulation and Computation. 27. 275-287. 10.1080/03610919808813480.



                                                                                                                                                      27
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 28

What does all this mean?


• The current definition of TDECQ calculates the power penalty at a target SER assuming errors are not correlated
  and randomly distributed.

• The current definition of TDECQ was not intended to correlate with link performance (BER/BER floor) raising
  questions around correlation between test methodology and link performance.

• Calculating the codeword error rate TDECQ improves the correlation between test methodology and link
  performance, yet it appears to be a daunting computation requiring 64,449 convolutions per σ.

• Rectangular TDECQ is a geometric approach that treats codewords as vectors in a d-dimensional space to calculate
  the probability of k errors in a codeword using a set of hypercubes to simplify the calculation of CER TDECQ, yet
   it is still too complex.

• Hyper-Spherical TDECQ is a technically sound and economically viable approximation that approximates the set
  of hypercubes as a single hypersphere and uses the Euclidean distance from the ideal codeword location to estimate
  the probability of k errors in a codeword.



                                                                                                                                                      28
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 29

AGENDA


1. Introduction

2. TDECQ in the Current Draft (IEEE P802.3dj D2.0)

3. Codeword Error Rate TDECQ

4. A Geometric Perspective – Rectangular TDECQ

5. Approximating CER TDECQ – Hyper-Spherical TDECQ

6. Experimental Data

7. Summary



                                                                                                                                                    29

## Page 30

Comparison of Methods

Two Different Waveforms





   In this example, TDECQ (standard, rectangular and hyper-spherical) was calculated on two sampling scope
   waveforms. The horizontal scale shown is the codeword error rate of the inner FEC assuming up to 3 symbol
   errors can be corrected and that the full inner FEC interleaving is applied before encoding for RS.


                                                                                                                                                      30
                                                  IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 31

Bandlimited RJ

Simulated Test Case



• ran_3dj_02a_2407 and oif2024.449.02 demonstrated
  receivers with performance issue related to
  bandlimited random jitter

• Using a captured real signal and applying 400fs of
  bandlimited RJ in MATLAB

• Comparing standard TDECQ and Hyper-Spherical
 TDECQ, we can see that Hyper- Spherical TDECQ is
  sensitive to the lower frequency bandlimited RJ

• NOTE: On a Sampling Oscilloscope, the spectrum of
  the RJ will be aliased, and will appear uncorrelated.





                                                                                                                                                      31
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 32

What are the next steps?


• Early experimental data shows that Hyper-Spherical TDECQ is an acceptable approximation at the target codeword
  error rate.

• Simulated data also shows that real-time oscilloscope Hyper-Spherical TDECQ would capture the band limited
   jitter issue demonstrated in oif2024.449.02 .

• A FlexDCA beta implementation of Rectangular TDECQ and Hyper-Spherical TDECQ will be made available to
  individuals who wish to test it. More contributions with experimental data are highly encouraged.

• We are looking to gage the interest of task force members to pursue the direction of investigating a CER TDECQ
  implementation that better correlates to link performance through a directional straw poll.

• The current IEEE P802.3dj D2.0 points to clause 121.8.5.1 of the IEEE 802.3bs spec. Adopting the new test
  methodology could either replace the current TDECQ measurement or be defined as an additional metric.
  Implementation details to follow based on feedback from the working group members.




                                                                                                                                                      32
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 33

AGENDA


1. Introduction

2. TDECQ in the Current Draft (IEEE P802.3dj D2.0)

3. Codeword Error Rate TDECQ

4. A Geometric Perspective – Rectangular TDECQ

5. Approximating CER TDECQ – Hyper-Spherical TDECQ

6. Experimental Data

7. Summary



                                                                                                                                                    33

## Page 34

Summary
• TDECQ is doing exactly what it was designed to do, and that is to compute a power penalty against a well defined
  minimum viable reference receiver to ensure interoperability.

• The functional receiver test proposed by Chris Cole could complement TDECQ to verify link performance and guard
  against error bursts and correlated errors, however, it cannot guarantee interoperability unless a bronze reference receiver is
  defined and used (something that we have moved away from since we adopted PAM4 signaling).

• The goal of IEEE specs is to ensure interoperability. While a functional receiver test can be used to verify link
  performance, a penalty-based metric (SER TDECQ or CER TDECQ) is required for interoperability.

• This presentation proposes a Codeword Error Rate TDECQ calculation (Rectangular TDECQ) that can be implemented on
  real-time and sampling oscilloscopes, as well as a technically sound and economically viable approximation (Hyper-
  Spherical TDECQ) that can address some of the challenges associated with optimizing transceiver performance.

• Hyper-Spherical TDECQ implemented on a sampling scope will capture correlated errors synchronous to the pattern (ISI)
  which are not captured by the current definition of TDECQ (Standard TDECQ). Hyper-Spherical TDECQ implemented
  on a real-time oscilloscope will additionally capture correlated errors that are asynchronous to the pattern (eg, jitter).

• Early experimental data shows that Hyper-Spherical TDECQ is an acceptable approximation at the target codeword error
  rate. A beta SW implementation of CER TDECQ (Rectangular and Hyper-Spherical TDECQ) will be made available to
  individuals who wish to test it. Contributions with experimental data are highly encouraged.


                                                                                                                                                      34
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 35

Thank you
