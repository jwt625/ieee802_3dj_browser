# Baseline proposal for 800GBASE-FR4 chromatic dispersion specifications

## Page 1

Baseline proposal for
     800GBASE-FR4 chromatic
      dispersion specifications


                         John Johnson, Broadcom
                         Roberto Rodes, Coherent
                               Earl Parsons, CommScope
                               Brian Welch, Cisco





7/15/2024                                      P802.3dj Task Force July 2024 Plenary, johnson_3dj_01a_2407                                         1

## Page 2

Supporters

• Chris Cole, Coherent
• Ryan Yu, Innolight
• Nobuhiko Kikuchi, Hitachi





7/15/2024                                      P802.3dj Task Force July 2024 Plenary, johnson_3dj_01a_2407                                         2

## Page 3

Introduction

• The optical channel model and transmitter compliance specifications for 800G-
 FR4 have been left incomplete pending conclusion of the statistical analysis of
  fiber CD data. D1.1 dispersion TBDs include:
     • Table 183–9—Optical channel characteristics
     • Table 183–14—Transmitter compliance channel specifications
• Statistical analysis of fiber CD data is being led by two groups:
     • ITU-T SG15 Q5 is drafting a new Appendix to G.652. See the Jan’24 liaison from ITU-T to
      P802.3. Recent discussions at the July’24 SG15 Plenary meeting have resolved outstanding
      questions about the analysis methodology.
     • Earl Parsons has analyzed a massive database of fiber from his affiliation, CommScope, and
      published the results in P802.3dj (parsons_3dj_01a_2405, parsons_optx_01_240627, and
      parsons_3dj_01_2407).
• To progress the P802.3dj draft standard, we need to make a decision on CD specs
  for 800G-FR4 in the D1.1 Task Force comment round.
• The analysis results of the CommScope dataset, which is an excellent model for
 what high-volume consumers of fiber experience, are proposed to be used for
 800GBASE-FR4 CD specs.



7/15/2024                                      P802.3dj Task Force July 2024 Plenary, johnson_3dj_01a_2407                                         3

## Page 4

Statistical dispersion analysis summary


                                                      800GBASE-FR4

    Source data                          CommScope, 6 fiber vendors, 2.5M fiber spools
    Reference for channel model                             802.3 Annex-TDB
     Distribution type                                    Single extreme vendor for each tail
     Distribution fitting                                        Direct from histograms
   Number of cable segments               M = 1, no Monte Carlo
    Confidence level                             Q = 99.99%
    TX Compliance formula                                   Linear fit per channel
   Minimum dispersion                                 -11.32 ps/nm at 1264.5 nm
   Maximum dispersion                             + 5.86 ps/nm at 1337.5 nm
                                                    •  CommScope dataset is an excellent model for the CD
                                                 distributions seen by high-volume fiber consumers.
    Comments                                 •   Little difference between CommScope single extreme
                                        vendor and mixed vendor distributions.
                                                    • M = 1 and Q = 99.99% are conservative assumptions.



7/15/2024                                      P802.3dj Task Force July 2024 Plenary, johnson_3dj_01a_2407                                         4

## Page 5

Justification for the proposed methodology

• The CommScope dataset
       •   Is massive, encompassing > 2.5 million fiber spools from 6 vendors representing 64% of worldwide market.
       •   Is user-centric, not vendor-centric: The dataset consists of a large sample of fibers procured by a single user from multiple
        vendors, rather than the total output of individual vendors into all users/applications.
       •   Is an excellent model for actual CD distributions seen by high-volume, multi-sourced fiber consumers such as hyperscale
        datacenter operators.
       •  Requires writing an informative P802.3 Annex rather than referencing an external standard. It’s a new direction, but not a
        showstopper.
• Number of fiber cable segments, M = 1
       •  Single fiber cable segment is the conservative, default assumption for links up to 2 km
       •  There is some evidence that multiple segments are used in hyperscale intra-datacenter 2 km links, providing upside from
         additional CD averaging (ferretti_3dj_01_2405).
•  Single extreme vendor distributions
       •  This is a more conservative default assumption for users with a single cable supplier, although the analysis shows little
         difference at Q = 99.99% using a mixed-vendor distribution.
       •  Hyperscale datacenters drive high fiber volume, requiring multiple sources.
• Confidence level, Q = 99.99%
       •  The massive scale of hyperscale datacenter networks and AI clusters demands high confidence.
       •  There is some anecdotal evidence that many hyperscale users require tighter CD than standard specs.
       •  Only a small fraction of FR4 links in the datacenter may be the full 2 km length.
       •  Only a small fraction of transmitters will operate some of the time at the extreme wavelength limits.



7/15/2024                                      P802.3dj Task Force July 2024 Plenary, johnson_3dj_01a_2407                                         5

## Page 6

Comparison of CD analyses for M=1, 2 km


                                                        Parsons    ITU-T July   ITU-T July
                                                                                         G.652
                        M = 1      Single, Q =   Liaison, Q    Liaison, Q
                                                                                    Worst Case
                                                L = 2 km     99.99%     = 99.9%     = 99%
                                                                                         (ps/nm)
                                                      (ps/nm)     (ps/nm)     (ps/nm)

                                     CD_min @
                                                             -11.32        -11.6       -11.26        -11.7
                                           1264.5 nm

                                   CD_max @
                                                            5.86        6.02        5.54          6.6
                                           1337.5 nm

                                                       •  The CommScope mixed distribution and single extreme vendor
                                                     distributions give similar values at Q = 99.99%.
                                                             •  CD(max) at 1337.5 nm = 5.86 ps/nm
                                                             •  CD(min) at 1264.5 nm = -11.32 ps/nm
                                                       •  The ITU-T July Liaison analysis gives similar values for CD_min at
                                       Q=99%, and for CD_max at Q = 99.9%. The asymmetry in Q
                                                values is caused by one vendor which has distribution that is
                                               truncated at ZDW = 1324 nm.          parsons_3dj_01a_2407

7/15/2024                                      P802.3dj Task Force July 2024 Plenary, johnson_3dj_01a_2407                                         6

## Page 7

Table 183–9—Optical channel characteristics



                                                                                       •  Based on the analysis of
                                                                   parsons_3dj_01_2407 with M=1 and
                                               Q = 99.99%, the optical channel CD
                                                                                      limits for 800GBASE-FR4 are proposed
                                                                          to be:
                                                     5.86                                                  •  CD(min) at 1264.5 nm = -11.32 ps/nm
                                                                                                        •  CD(max) at 1337.5 nm = 5.86 ps/nm                                                      -11.32

                                                                                       •  These are 0.42 and 0.76 ps/nm
                                                                         reductions with respect to historical
                                                                  G.652 worst-case CD values of -11.7
                                                                          to +6.6 ps/nm.
                                                                                       •  johnson_optx_01_240627 estimated
                                                                  a TDECQ improvement of ~0.5 dB per
                                                              1 ps/nm reduction in CD at the limit,
                                                                     so this represents real TX margin.



7/15/2024                                      P802.3dj Task Force July 2024 Plenary, johnson_3dj_01a_2407                                         7

## Page 8

Table 183–14—Transmitter compliance
 channel specifications



                                                                 Based upon further analysis of
                                                                       provided by Earl Parsons with M = 1
                                                               and Q = 99.99%, the transmitter
                                                                     compliance CD limits for 800GBASE-
                                                               FR4 are proposed to be specified per-
                                                                          lane as a linear equation of the form:
                                                                       A(λ – λ0) + B where,                                             Dispersiona (ps/nm)
                                                                                           •  λ0 is the center wavelength of the  PMD type     Lane        Minimum             Maximum
                                                                             lane
                   L0     0.2062(λ – 1271) – 9.98     0.1931(λ – 1271) – 6.06                •  A is the dispersion slope at λ0
                   L1     0.1900(λ – 1291) – 6.03     0.1842(λ – 1291) – 2.28                •  B is the dispersion at λ0.
800GBASE-FR4
                   L2     0.1808(λ – 1311) – 2.32     0.1758(λ – 1311) + 1.32
                   L3     0.1548(λ – 1331) + 1.09     0.1681(λ – 1331) + 4.77


     7/15/2024                                      P802.3dj Task Force July 2024 Plenary, johnson_3dj_01a_2407                                         8

## Page 9

Conclusions

• Chromatic dispersion specifications for the 800GBASE-FR4 optical channel characteristics
  and transmitter compliance specifications are proposed based on the analysis of
 CommScope fiber data contributed by Earl Parsons.
     • The dataset is user-centric, not vendor-centric, thus is an excellent model for actual CD
       distributions seen by hyperscale datacenter operators.
     • Conservative assumptions of single extreme fiber vendors, single 2 km fiber segments and 99.99%
      confidence level were used in the analysis.
     • The fiber cables themselves are still specified by ITU-T G.652 and G.657.
• There is an historical preference to continue referencing G.652 methods for P802.3
  optical channel specifications
     • This may be possible by making appropriate corrections to translate the vendor-centric viewpoint
       to a user-centric viewpoint.
     • This could be accomplished by applying lower confidence levels to account for the possible
       dilution or uneven distribution of outlier fibers among multiple users and applications.
     • This approach will require additional discussion and contributions.
• We recommend that the Task Force adopt the baseline Optical Channel characteristics
  and Transmitter Compliance Channel specs given on slides 7 and 8 for 800GBASE-FR4 at
  this meeting in order to progress the P802.3dj draft.



7/15/2024                                      P802.3dj Task Force July 2024 Plenary, johnson_3dj_01a_2407                                         9

## Page 10

Thank You





7/15/2024                                      P802.3dj Task Force July 2024 Plenary, johnson_3dj_01a_2407                                        10
