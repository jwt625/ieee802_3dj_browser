# MLSE DCOM Equation U1.c for L-level PAM

## Page 1

MLSE DCOM Equation U1.c for L-level PAM





                                                                      Hossein Shakiba
                                                        Huawei Technologies Canada
                                                   IEEE 802.3 Interim Session, May 2024





May 2024                                               IEEE 802.3dj - shakiba_3dj_01_2405

## Page 2

Supporters

Mike Peng LI (Intel)

Masashi Shimanouchi (Intel)

Hsinho Wu (Intel)





 May 2024                                               IEEE 802.3dj - shakiba_3dj_01_2405                                   2

## Page 3

U1.c Applied to PAM4

The underlying analysis for calculating the MLSE COM improvement (DCOM) was presented in
  several contributions:

  shakiba_3dj_elec_02_230504.pdf
  shakiba_3dj_elec_01a_230504.pdf
  shakiba_3dj_elec_02_230420.pdf
  shakiba_3dj_elec_01_230420.pdf
  shakiba_3dj_elec_01_230223.pdf
  shakiba_3dj_01_230116.pdf

The analysis was not limited to PAM4 and always assumed PAM modulation with L levels (see
  any of the above contributions)

In the January 2024 Interim meeting, the analysis result equation U1.c was adopted to
  calculate and represent MLSE effect in COM reference receivers

However, in the supporting contribution (shakiba_3dj_01b_2401.pdf), equation U1.c was
  provided for L = 4 (PAM4)
 May 2024                                               IEEE 802.3dj - shakiba_3dj_01_2405                                   3

## Page 4

U1.c Applied to PAM-L


                                                                 1                                     ∆𝐶𝑂𝑀≈20 log10    𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒−1   1 −2 𝐷𝐸𝑅𝑀𝐿𝑆𝐸  −𝐼𝑃
                                                                        𝐴𝑠            3
                                                                                                 U1.c
                                                                                                                           3
                                         ∞       𝑗                                                 2                        for
                                                     3                                 trace 𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸
                                  𝐷𝐸𝑅𝑀𝐿𝑆𝐸≈2         1 −𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸  𝐴𝑠                     𝐿= 4                                                     4
                                                              𝑗=1                                                                                                                       𝑣𝑒𝑟𝑡𝑖𝑐𝑎𝑙  ℎ𝑜𝑟𝑖𝑧𝑒𝑛𝑡𝑎𝑙𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸

                                  2     3
In the above equation, constants  and  and are numerical evaluations of the general
                                  3     4
                 𝐿       𝐿−1
  parameters      and     for 𝐿= 4 (PAM4) (see analysis from the list on previous slide)             2 𝐿−1     𝐿,

This contribution suggests to replace these numerical values with their parameterized
  expressions so U1.c can be applied to general L-level PAM (PAM-L)


                                                              1               𝐿
                                   ∆𝐶𝑂𝑀≈20 log10    𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒−1   1 −       𝐷𝐸𝑅𝑀𝐿𝑆𝐸  −𝐼𝑃
                                                                     𝐴𝑠            2 𝐿−1
                                                                                                     U1.c
                                                                                                                             3
                                                                                                                             2                            for                                        ∞            𝑗
                                      𝐿−1                                 trace 𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸
                                𝐷𝐸𝑅𝑀𝐿𝑆𝐸≈2            1 −𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸  𝐴𝑠                                   Parametrized 𝐿
                                                        𝐿
                                                            𝑗=1                                                                                                                         𝑣𝑒𝑟𝑡𝑖𝑐𝑎𝑙  ℎ𝑜𝑟𝑖𝑧𝑒𝑛𝑡𝑎𝑙𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸

 May 2024                                               IEEE 802.3dj - shakiba_3dj_01_2405                                   4

## Page 5

U1.C Rewritten in Terms of 802.3 Standard DER Definition

 In its current format, and as equations (178A-36) and (178A-37) in the IEEE P802.3dj D1.0
   draft, equation U1.c uses DER to denote error event rate

 If equation U1.c is to be rewritten in terms of the 802.3 standard DER definition (as per
   contribution lim_3dj_02_2405.pdf), it is suggested to consider this parameterization to the
   rewritten U1.c equation as well:


                                                                   1
                                       ∆𝐶𝑂𝑀≈20 log10    𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒−1  1 −𝐷𝐸𝑅𝑀𝐿𝑆𝐸  −𝐼𝑃
                                                                           𝐴𝑠                                                                                                  U1.c
                                                                                                                             3
                                         ∞     𝑗−1                                                 2                        for                                                     3                                   trace 𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸
                                    𝐷𝐸𝑅𝑀𝐿𝑆𝐸≈                                                            1 −𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸  𝐴𝑠                     𝐿= 4                                                     4
     U1.c Rewritten in                              𝑗=1                                         𝑣𝑒𝑟𝑡𝑖𝑐𝑎𝑙  ℎ𝑜𝑟𝑖𝑧𝑒𝑛𝑡𝑎𝑙𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸
      terms of 802.3
       Standard DER
                                                                   1
          Definition                       ∆𝐶𝑂𝑀≈20 log10    𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒−1  1 −𝐷𝐸𝑅𝑀𝐿𝑆𝐸  −𝐼𝑃                                                                           𝐴𝑠                                                                                                      U1.c
                                                                                                                               3
                                        ∞         𝑗−1                                                 2                            for                                     𝐿−1                                   trace 𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸
                                   𝐷𝐸𝑅𝑀𝐿𝑆𝐸≈                                                             1 −𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸  𝐴𝑠                                   Parametrized 𝐿                                                        𝐿
                                                             𝑗=1                                                                                                                            𝑣𝑒𝑟𝑡𝑖𝑐𝑎𝑙  ℎ𝑜𝑟𝑖𝑧𝑒𝑛𝑡𝑎𝑙𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸

   May 2024                                               IEEE 802.3dj - shakiba_3dj_01_2405                                   5
