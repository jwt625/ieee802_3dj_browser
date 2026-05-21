# Statistics of Chromatic Dispersion Parameters

## Page 1

IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

 Statistics of Chromatic
 Dispersion Parameters




                     Jose Castro
               jmca@panduit.com
                      Panduit

    IEEE P802.3dj Plenary Meeting, March 10-15, 2024

## Page 2

Supporters

• Chris Cole
• Roberto Rodes
• Earl Parsons
• John Johnson





                                                                                                                                     2

## Page 3

Background


• The zero dispersion wavelength (ZDW) and dispersion Slope (So), have been modeled as
  bivariate normal distribution with mean and standard deviations values described in
  Cole_3dj_optx_01_230427, liu_3dj_01a_2307, and johnson_3dj_2307.
      •   Initial models assume uncorrelated ZDW and So.
• Fiber dispersion modeling shown in castro_3dj_optx_01_240222 indicates that for a given
  fiber design, the random perturbation on the fiber produce negative correlations between
 ZDW and So.
• The impact of correlation on models assuming a degree of negative correlation was estimated
  in rodes_3dj_optx_01a_240222 , assuming a correlation coefficient, (ρ) of -0.5.
• Here we propose a modification of the model based on separating systematic parameters
  related to the fiber design (which depends on the manufacturer) from the natural randomness
  occurring during manufacturing.





                                                                                                                                                3

## Page 4

Impact of ZDW and So Correlation on CD

•  Assuming ρ= - 0.5, rodes_3dj_optx_01a_240222 shows the effect of the correlation on the ZDW and SO distributions.
•  More negative ρ reduces the probability of large negative dispersion, but it increases the probability of larger positive
   dispersion in the channel.

                 No correlation                                  Negative correlation





                                                                                                                                               4

## Page 5

The negative correlation between ZDW and So





Summary of Modeling presented in castro_3dj_optx_01_240222





                                                                                                                                       5

## Page 6

Fundamental Relationships Among Optical
   Parameters in Fiber Optics

•     Single-mode fiber transmits light through
total internal reflection (TIR), necessitating a
refractive index contrast, ∆n, between the core and
cladding.
•    The value of ∆n and the shape of the
refractive index profile determine the relationship
between the zero-dispersion wavelength (ZDW) and
the slope (So).                                                                                  Refractive
                                                                                               Index Profile
•    Modeling using real refractive index profiles
can help us to understand the degree of
dependence between ZDW and So, in ideal
conditions and when noise is incorporated.                     -30    -20   -10    0    10    20   30

## Page 7

Modeling Method

• The refractive index (RI) profile of 11 fibers form three major vendors
 was measured.
    • Fibers are G.657 A1 and G.657 A2
    • Fiber were purchased around 2018.
• The refractive index of each fiber was slightly modified, by random
 noise or distortion of the RI.
    • The distortion was small and from a large set of generated fibers only the
     ones with cut-off wavelengths around 1260 nm were included in the
     simulation sets.





                                                                                                                                            7

## Page 8

Modeling Method




                                          Mode and DispersionMeasured Refractive Index (RI)     Generate Population
                                                                   Solver                                                                               Output

                                                                                                                                                          •  Modes
                                                                                                                                                          •  Group Delays
                                    2D RI                    FD- Mode                        •   Dispersion parameters
                                         Generator                     Solver                                     •  D
                                                                                                                                                                               •  ZDW
                                                                                                                                                                               •   So




                                  Dopants parameters




 Random noise added to measured refractive index of each fiber to increase population
  Cut-off wavelength around 1260 nm is maintained to majority of simulated fibers
 More information in castro_3dj_optx_01_240222                                                                             8

## Page 9

Results Grouped by type of Refractive Index profile





           Set 1
                                    Corr= - 0.84                               Set 4                    Corr= - 0.86





           Set 2                                                                          Set 5                                    Corr= - 0.74                                                           Corr= - 0.94





           Set 3                                   Corr= - 0.82                                Set 6                    Corr= - 0.75


                                                                                                                                              9

## Page 10

Analysis

• Modeling results show that for a given
  fiber design, random perturbations
  (which can represent a manufacturer’s        So
  variation), produce a negative correlation
  between ZDW and So.
• However, when major changes in the
  fiber design are imposed in the
                                                     ZDW  simulation, which could correspond to a
  different fiber design or process, the
 ZDW and So show lower correlation.
                                                                                       •  Four manufacturers with four different mean
                                                                       parameters.
                                                                                       •  The mean parameters are uncorrelated since
                                                                      those depend on the manufacturer.
                                                                                       •  The random perturbation within each
                                                                        population show a negative correlation                                                                                                                                            10

## Page 11

Proposed Modification on the CD Model
                                                                                                                                        Bivariate Normal
                                                                                                                                          distribution (neg. corr.)
• Instead of assuming a negative correlation for all elements                                                                                                                                           Spec. limits
  of the distribution, use Cole’s approach which utilizes
  uniform uncorrelated distribution for the mean values
 ZDW and So.
     • Dots inside the blue circle.
• Those mean values represent design/process parameters   So
 chosen by each manufacturer (systematic variations).
 Those parameters do not follow the negative correlation.
• For each manufacturer, the process randomness produces
  negative correlations between So and ZDW.
• Here it is proposed initially to use a value around -0.7                   ZDW
 based on current simulation results.                                                                                                                   Bivariate uniform uncorrelated
                                                                                                                    distribution (blue circle)

                                                                                                                                                  11

## Page 12

Summary and Discussion

• Chromatic dispersion simulations based on measured refractive index
  profiles show a tendency for negative correlation when random
  perturbations are imposed on the refractive index.
• Correlation is reduced when mixing processes or fiber designs.
• A negative correlation reduces the probability of sampling worst-case
  negative dispersion while increasing the probability of worst-case positive
  dispersion.
• The preliminary work showed here proposes a method to incorporate the
  negative dispersion in the ZDW and So distributions aiming for a
  conservative and accurate representation of chromatic dispersion.





                                                                                                                                          12
