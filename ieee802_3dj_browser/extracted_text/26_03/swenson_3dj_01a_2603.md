# TDECQ Considerations Revisited

## Page 1

TDECQ Considerations
       Revisited
          Norman L. Swenson, Ph.D.
         Norman Swenson Consulting
               Affiliations: Nokia and Point2
                10 March 2026





                                                                                                          1

## Page 2

Supporters

• Mike Dudek, Marvell





                                                                                                                              2

## Page 3

Introduction

• swenson_3dj_01a_2509.pdf identified deficiencies in Cl 121.8.5.3 for computing
 TDECQ
• Discussion at that meeting indicated that TDECQ would be completely rewritten in
  Cl 180.9.6.4
     • The author understood that the Q function, as described in swenson_3dj_01a_2509.pdf
     would be used to compute probability of error versus the method used in Cl 121.8.5.3
     • The new Cl 180.9.6.4 uses the same methodology as 121.8.5.3 leading to the same
      inaccuracies and repeatability issues
• Recommend changing the calculation to improve repeatability and readability
• Remainder of this presentation is based on swenson_3dj_01a_2509.pdf
     • Please see that presentation for additional mathematical details



                                                                                                                              3

## Page 4

•x̂
   Review of Cl 180.9.6.4
     Let x be the transmitted symbol, x ∈{0,1,2,3}
     Let y be the transmitted signal point measured
     Three thresholds, Pth1< Pth2 < Pth3
     Four zones, or decision regions
            Z[0] = {y|y<Pth1}
            Z[1] = {y|Pth1<y<Pth2
            Z[2] = {y|Pth2<y<Pth3}
            Z[3] = {y|y>Pth3}
     Let n be the noise added to y to give z, i.e., z=y+n
    The decision rule is that the decided symbol based on the noisy z is
     ො𝑥𝑥𝑧𝑧=  𝑖𝑖 where z ∈𝑍𝑍[𝑖𝑖]

                                                                                                                                        4

## Page 5

Review of Cl 180.9.6.4 (cont’d)
• y is assumed to be in the correct zone to begin with (ො𝑥𝑥𝑦𝑦= 𝑥𝑥)
    • This assumes that the eye is open
    • (Note: This assumption may be violated for TDECQ = 3.4dB)
• An error is made if the noise takes z out of the zone y is in initially
                          Prob(𝑛𝑛>    −𝑦𝑦)              𝑦𝑦∈𝑍𝑍0                                               Pth1
                 Prob(𝑛𝑛<    −𝑦𝑦) + Prob(𝑛𝑛>    −𝑦𝑦)     𝑦𝑦∈𝑍𝑍1                                   Pth1                     Pth2    Prob(err|𝑦𝑦) =
                 Prob(𝑛𝑛<    −𝑦𝑦) + Prob(𝑛𝑛>    −𝑦𝑦)     𝑦𝑦∈𝑍𝑍2                                   Pth2                     Pth3
                          Prob(𝑛𝑛<    −𝑦𝑦              𝑦𝑦∈𝑍𝑍3                                               Pth3

                            Prob(err) = ෍ Prob 𝑦𝑦Prob(err|𝑦𝑦)

                                                                                  𝑦𝑦
                                                 ≡−∞                                  3                                                                    Pth0                                                             𝑦𝑦𝑘𝑘−Pth(i)        Pth(i+1) −𝑦𝑦𝑘𝑘
                  = ෍ ෍  Prob(𝑦𝑦𝑘𝑘)  𝑄𝑄        + 𝑄𝑄
                                                                                          𝜎𝜎                          𝜎𝜎                                              ≡∞                                             𝑖𝑖=0 𝑦𝑦𝑘𝑘∈𝑍𝑍𝑖𝑖                                                             Pth4
                                                                                                                              5

## Page 6

Review of Cl 180.9.6.4 (cont’d)
    • Clause 180.9.6.4 does not compute symbol error rate as described on the previous slide
           •  Instead, for each threshold, it calculates a “Cumulative Distribution Function”
                                                                 y0 > Pth(i)                                                 ቊProb(Pth(i) ≤ y ≤ y0),                         CDF(y0, Pth(i)) =                                       <                                         Prob( y0 ≤ y <Pth(i)),     y0                                                                                                           Pth(i)
           •   It then computes a weighted sum of the CDF(y0, Pth(i)) values over all y0 , where each value is weighted by the
            probability that the Gaussian noise is Pth(i) -y0
    •  It does this for each of three thresholds, then sums those three probabilities for the final
     probability of symbol error





                                                                                                                              6

## Page 7

Observations and Recommendation

   • The two methods are not mathematically equivalent, because the tail of the
    gaussian distribution is being ignored at the largest magnitude 𝑦𝑦𝑘𝑘 values (may be
    small effect)
   • Also, the method computes the probability of error for each threshold as though that
    were the only threshold (a binary decision). It double counts or triple counts errors,
    depending on the region that the sample is in (a larger effect)
   • Recommendation: Modify calculation of symbol error rate to that shown on slide 4
     to improve readability and to ensure repeatability with different implementations
         • Study to quantify effect is ongoing





                                                                                                                              7
