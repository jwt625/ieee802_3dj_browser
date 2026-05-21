# Experimental Validation of Symbol Error Histogram Extrapolation Comments

## Page 1

Experimental Validation of Symbol Error Histogram Extrapolation
                      -Supporting Comments #226 and #296

                                  Roberto Rodes, Coherent

                                         802.3dj interim
                            May 2026 Munich Germany





                                                                   IEEE 802.3dj                                                         1

## Page 2

Introduction

• This presentation bring some experimental justification for the proposal in
  Maniloff_3dj_01_2605





                                                                 IEEE 802.3dj                                                         2

## Page 3

Extrapolation: All vs Higher Bins- Case A (Good)

                      Fitting with all bins >1                                  Fitting only with higher bins





In Symbol Error Distributions with good linear fit, measuring higher bins vs all bins results in small/marginal
improvement in the extrapolation


                                                                     IEEE 802.3dj                                                         3

## Page 4

Extrapolation: All vs Higher Bins- Case B (Bad)

                  Fitting with all bins >1                                  Fitting only with higher bins





                                                                                                                          Fail


                               Pass!?                                                Pass!?



Extrapolation based on higher bins is a clear improvement when dealing with correlated errors, but it might
not be enough to flag failing tests.

                                                                  IEEE 802.3dj                                                         4

## Page 5

Additional Guidance to Flag bad performance

                               Improved extrapolation Current extrapolation





                                                                 IEEE 802.3dj                                                         5

## Page 6

Additional Guidance to Flag bad performance

                                                                       Additional guidance based on                               Improved extrapolation Current extrapolation                                                                 slope reduction





                                                                                                                        Early indication of bad
                                                                                                     performance in < 1sec





maniloff_3dj_01_2605
“If the slope of the histogram over the measured bins is increasing, it can be an indication of not meeting the BLER
requirement. To verify that the slope is not increasing, the values of (log10(Hm(k))-log10(Hm(4))/(k-4) should be less
than (log10(Hm(4))-log10(Hm(2))/2 for k greater than 4.”

                                                                 IEEE 802.3dj                                                         6

## Page 7

Offset to Linear Fit comparison


                   Case A (Good)                      Case B (Bad)





                                                                                                           Early indication
                                                                                     < 1sec



    Clear early indication of potential failure can be seen from middle bins with very short tests


                                                                 IEEE 802.3dj                                                         7

## Page 8

Extrapolation vs Lower count bins





           Including bins with lower counts can distort the linear fitting and extrapolation

                                                                 IEEE 802.3dj                                                         8

## Page 9

Conclusion

▪Extrapolation is required to estimate Rx sensitivity, as directly measuring ≥16 symbol errors
  per block is impractical.


▪Given its complexity, the standard should include guidance to ensure consistency and avoid
  unintentionally passing failing parts.


▪Using higher histogram bins and confirming a decreasing slope improves confidence in
  meeting Rx sensitivity requirements.





                                                                 IEEE 802.3dj                                                         9
