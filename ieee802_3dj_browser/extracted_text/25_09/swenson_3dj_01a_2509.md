# TDECQ Considerations

## Page 1

TDECQ Considerations


            Norman L. Swenson, Ph.D.
                       Norman Swenson Consulting

                                     Affiliations: Nokia, Point2


                 Associated with Comment No. 351 on 802.3dj D2.1


                        15 September 2025





IEEE 802.3 Interim, Minneapolis, MN        TDECQ Considerations                 15 September 2025       1 / 9

## Page 2

•x̂
   Review of Cl 121.8.5.3
     Let x be the transmitted symbol, x ∈{0,1,2,3}
     Let y be the transmitted signal point measured
     Three thresholds, Pth(1) < Pth(2) < Pth(3)
     Four zones, or decision regions
            Z[0] = {y|y<Pth(1)}
            Z[1] = {y|Pth(1)<y<Pth(2)}
            Z[2] = {y|Pth(2)<y<Pth(3)}
            Z[3] = {y|y>Pth(3)}
     Let n be the noise added to y to give z, i.e., z=y+n
    The decision rule is that the decided symbol based on the noisy z is
     ො𝑥𝑥𝑧𝑧=  𝑖𝑖 where z ∈𝑍𝑍[𝑖𝑖]

                                                                                                                                        2

## Page 3

Review of Cl 121.8.5.3 (cont’d)

• y is assumed to be in the correct zone to begin with (ො𝑥𝑥𝑦𝑦= 𝑥𝑥)
    • This assumes that the eye is open
• An error is made if the noise takes z out of the zone y is in initially
                          𝑃𝑃(𝑛𝑛> Pth(1) −𝑦𝑦)              𝑦𝑦∈𝑍𝑍0
                𝑃𝑃(𝑛𝑛< Pth(1) −𝑦𝑦) + 𝑃𝑃(𝑛𝑛> Pth(2) −𝑦𝑦)     𝑦𝑦∈𝑍𝑍1
    𝑃𝑃(err|𝑦𝑦) =
                𝑃𝑃(𝑛𝑛< Pth(2) −𝑦𝑦) + 𝑃𝑃(𝑛𝑛> Pth(3) −𝑦𝑦)     𝑦𝑦∈𝑍𝑍2
                          𝑃𝑃(𝑛𝑛< 𝑦𝑦−Pth(3))              𝑦𝑦∈𝑍𝑍3


                                                     3
                                                                                             𝑖𝑖+ 1  −𝑦𝑦𝑘𝑘                        𝑃𝑃(err) = ෍ 𝑃𝑃𝑦𝑦𝑃𝑃(err|𝑦𝑦) = ෍ ෍   𝑃𝑃(𝑦𝑦𝑘𝑘) 𝑄𝑄𝑦𝑦𝑘𝑘−Pth(𝑖𝑖) + 𝑄𝑄Pth
                                                                                                                 𝜎𝜎                             𝜎𝜎
                                                            𝑦𝑦                         𝑖𝑖=0 𝑦𝑦𝑘𝑘∈𝑍𝑍𝑖𝑖

                                             Pth −1 ≡-∞  Pth 4 ≡∞
                                                                                                                              3

## Page 4

Observations and Recommendation


• Clause 121.8.5.3 does not compute symbol error rate this way
• Instead, clause 121.8.5.3 attempts to condition the probability of error on the value of the noise and
  then sum over the different noise values.
•  It does this for each of three thresholds, then sums those three probabilities for the ﬁnal probability of
  symbol error
• The two methods are not mathematically equivalent, because the tail of the gaussian distribution is
  being ignored at the largest magnitude 𝑦𝑦𝑘𝑘 values
• Ahmad El-Chayeb has indicated in a (semi) private communication that the two methods give the same
  result in practice at the SNRs considered (so far)
       •  Depends on the SNR and how close y is to the nearest threshold
       •  Depends also on the maximum magnitude 𝑦𝑦𝑘𝑘 value considered
• This should be ﬁxed for future readability and to ensure repeatability with different implementations



                                                                                                                              4

## Page 5

Consider a grid of yi values equally spaced. Limit attention to the left
histogram.

TDECQ considers three thresholds, {T1, T2, T3}, that are the boundaries
 of four zones, or decision regions, for the PAM4 signal.

Consider first T1 and yi > T1.

CF1(yi) ≈Prob(T1 ≤y ≤yi) (approximately, because we are using
 discrete histograms)

Suppose the noise n is given by n = −(yi −T1)     (Note: n is
 negative).

 If y is above T1 and below yi, then y + n will be below T1, which results in
a symbol error if y was in the correct zone to begin with.





IEEE 802.3 Interim, Minneapolis, MN        TDECQ Considerations                 15 September 2025       5 / 9

## Page 6

TDECQ computes the probability of a making a symbol error by crossing
from above T1 to below T1 as

  X   Prob(n = T1 −yi)Prob(T1 ≤y ≤yi)
   {yi|yi>T1}
                 = X   Prob(n = T1 −yi)CF1(yi)  (1)
                                     {yi|yi>T1}

where n is Gaussian noise of the proper variance. The problem with this

approach is when yi = ymax ≡max{yi}

 In that case, Prob(T1 ≤y ≤ymax) should not be weighted by
Prob(n = T1 −ymax)

 Instead it should be weighted by Prob(n ≤T1 −ymax); otherwise we are
 ignoring the tail of the Gaussian distribution.





IEEE 802.3 Interim, Minneapolis, MN        TDECQ Considerations                 15 September 2025       6 / 9

## Page 7

So the correct probability of crossing from above T1 to below T1 is given
by

  X     Prob(n = T1 −yi)CF1(yi)
   {yi|T1<yi<ymax}
                   + Prob(n ≤T1 −ymax)CF1(ymax)  (2)


 Similarly, the correct probability of crossing from below T1 to above T1 is
 given by

  X     Prob(n = T1 −yi)CF1(yi)
   {yi|ymin<yi<T1}
                   + Prob(n ≥T1 −ymin)CF1(ymin)  (3)

 (In this region, CF1(yi) = Prob(yi ≤y ≤T1)





IEEE 802.3 Interim, Minneapolis, MN        TDECQ Considerations                 15 September 2025       7 / 9

## Page 8

Putting these together, assuming y was originally in the correct zone, the
 probability of making an error by crossing T1 is given by


   X     Prob(n = T1 −yi)CF1(yi)
   {yi|ymin<yi<ymax}
           + Prob(n ≥T1 −ymin)CF1(ymin)
                   + Prob(n ≤T1 −ymax)CF1(ymax)  (4)





IEEE 802.3 Interim, Minneapolis, MN        TDECQ Considerations                 15 September 2025       8 / 9

## Page 9

The second problem with the computation of symbol error probability in
TDECQ is that it computes the probability of making an error by crossing
T1, T2, and T3 independently, then adds those probabilities together to
 get a total probability. But this is double or triple counting in some cases,
 since a given y value has a certain probability of crossing one (or
sometimes two, if an internal region) thresholds, and it does not make
another symbol error if it crosses the next threshold.

 All of these problems could be avoided by using the more conventional
 error probability conditioned on the value of y and then using the Q
 function to determine the probability of crossing a threshold out of the
 original zone.





IEEE 802.3 Interim, Minneapolis, MN        TDECQ Considerations                 15 September 2025       9 / 9
