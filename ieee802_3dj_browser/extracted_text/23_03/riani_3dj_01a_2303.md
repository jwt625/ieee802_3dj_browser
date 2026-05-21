# Impact of burst errors on concatenated FEC scheme

## Page 1

Impact of Burst Errors on
Concatenated FEC scheme
  Jamal Riani, Benjamin Smith, Arash Farhood, Lenin Patra
                         (Marvell)

## Page 2

Outline

     • Overview of the Concatenated FEC scheme

     • Pseudo-Analytical Simulation Environment

     • Optimizing burst tolerance

     • Simulation results under different channel conditions

     • Summary





                                                                     IEEE P802.3dj Task Force, March 2023                                                   2

## Page 3

TX Encoding Datapath with Inner Code (128,120)





                           Convolutional           Circular Shift          Inner
          PCSL 0                              Interleaver           of 10b symbols       Code                                                                                        DC balanced PAD
                                                                     Hamming                                                                                                             Generator
                           Convolutional           Circular Shift          Inner          Codewordmuxed       PCSL 1                              Interleaver           of 10b symbols       Code            Interleaver       Incoming
host                                                                                          .                                                                                                                  To Line
trafficsymbol-                                                                                      .                                                                             Round-Robin 2b                              Data rate                                                                                             .                                                                            from each PCSL                             226.875Gb/s
                           Convolutional           Circular Shift          Inner
          PCSL 7                              Interleaver           of 10b symbols       Code

          PCSL re-order is not required. Lane order does not matter





                                                                      IEEE P802.3dj Task Force, March 2023                                                   3

## Page 4

Pseudo-Analytical Simulation Environment


                            Convolutional         Circular Shift        Inner                                                                Noise
                               Interleaver            of D[0]         Code                                                    (AWGN)
                                                               Hamming                            Convolutional         Circular Shift        Inner                                                                                                       Interl.                                      Channel                               Interleaver            of D[1]         Code                                                             +                                                                  .                         Round-                    1/(1+D)               1+αD
                                                                           Robin 2b                  Precoder                                                                  .                                                                                Channel Model                                                                      from each
                                                                  .                               VL.
                            Convolutional         Circular Shift        Inner
                               Interleaver            of D[7]         Code
                                                                                                                                                   Slicer
                                                                                                                           (α=0)        1                                                                  Conv.               Inv. Circ.          Chase/Hard
                                                                         DeInt.                 Shift            Decoding
                                           RS Input                  .                                               .                           1+D      DFE     2                                            Symbol                                                          De-interleave              mod4                                Analytical                                                      Error                    .                                               .   hamming                           RS FER                                                     distribution                .                                               .   codewords                      3                                                                                                                 SOVA                                                      collection
                                                                  Conv.               Inv. Circ.          Chase/Hard
                                                                         DeInt.                 Shift            Decoding
                                                                                                                              Rx Model
• Representing various range of combined channel responses of interest, 0 ≤𝛼𝛼≤1
• Representing various range of Rx implementations, from memoryless detection (for 𝛼𝛼= 0,1),
  to DFE to full soft decoding using Soft Output Viterbi Algorithm (SOVA)*
  * J. Hagenauer, A Viterbi Algorithm with Soft-Decision Outputs and its Applications, IEEE Global Telecom. Conf. 1989
                                                                        IEEE P802.3dj Task Force, March 2023                                                   4

## Page 5

Pseudo-Analytical Simulation Environment
• The RS symbol error distribution is collected from simulations as set L = {E0, E1, E2, …., EM}
Ej is an error event of RS symbol span/burst duration S(Ej) and number of errors N(Ej)
(E0 is a special “zero” event with S(E0)=1 and N(E0)=0 )

Using the list L and associated probabilities P(Ej), spans S(Ej), and number RS symbol
errors N(Ej), solve a recursive equation for π(n,i) representing the probability of i or more RS symbol
errors in a block size n. Using Bayes’ rule, π(n,i) follows a simple recursive formula:

                            π(n,i) = ∑𝑗𝑗𝑃𝑃(𝐸𝐸𝑗𝑗) π(n−S(𝐸𝐸𝑗𝑗),i−N(𝐸𝐸𝑗𝑗))

                                                    0 With initial conditions: π(1,0)= 1, π(1,1)= ∑𝑗𝑗≠0 𝑃𝑃(𝐸𝐸𝑗𝑗), π(1,2:end)=

• Chase Decoding* Parameters in these sims: number of selected least reliable bits =6, number of
 maximum bit flips is 3 per codeword.
  *Pyndiah, R. Near-optimum decoding of product codes: Block turbo codes. IEEE Trans. Commun. 1998, 46, 1003–1010
                                                                     IEEE P802.3dj Task Force, March 2023                                                   5

## Page 6

Functionality of the Circular Shift Block
 A  B  C D  E  F G H    I   J  K  L                                                 Circular Shift                                    Inner
                                               of D[0]                                Code

                                                                                Hamming
 A  B  C D  E  F G H    I   J  K  L                                                 Circular Shift                                    Inner            Interl.
                                               of D[1]                                Code        Round-           ...                     .                                                                                    2b                                                                              .                            Robin 2b                     .                              D=[0,3,6,9,1,4,7,10]x10b                                   from each            dmin(D)                                                                              .                                                                                                               VL.                     .                                                                              .
 A  B  C D  E  F G H    I   J  K  L                                                Circular Shift                                    Inner
                                               of D[7]                                Code
                                           A
                                                  A
                                                         A
                                                                A
                                             A
                                                    A
                                                           A
                                                                   A
•  Goal is to improve burst error tolerance of the concatenated code
•   Circular Shift block can be visualized as a simple rewiring of the 10b symbols (120b input bus)
•   It maximizes the distance in Bauds between transmitted PAM4 symbols from two different RS symbols in
   the same KP Codeword
                                                                         IEEE P802.3dj Task Force, March 2023                      6                              6

## Page 7

Effect of the Circular Shift Block





   • Properly optimizing circular shifts (D), yields big improvement in the concatenated code burst tolerance
     at no/negligible HW cost in terms of latency or power consumption (pure rewiring)
   • With DFE burst errors and 1/(1+D) precoding, the 8-way Hamming interleaving with Cyclic Shift
     D=[0,3,6,9,1,4,7,10], yields ~0.05dB SNR penalty compared to an ideal/infinite depth interleaver

                                                                     IEEE P802.3dj Task Force, March 2023                                                   7

## Page 8

Slicer Based Rx with Soft Decoding (𝜶𝜶= 𝟎𝟎)
 *No bursts, for reference only
                                                                 • CI bypass yields SNR penalty in 0.5-
                                                 0.85dB range compared to full depth CI
                                                                 • Cutting CI depth by half only yields
                                                 0.25dB SNR penalty
                                                                 • Bypassing CI still yields positive Net
                                                  Coding Gain of >=1.6dB



                                                                                                           Req. SNR for  Penalty wrst  Net Coding gain vs  Req. Inner code
                                                                                                              6.2e-13 FER       Full CI        (HD DFE)          Input BER

                                                                                                             Full CI
                                                                                                                 14.9          0             2.47            4.85E-03
                                                                                    1/2 CI
                                                                                                             15.15         0.25            2.22            3.90E-03

                                                                   No CI, 4-way KP
                                                                                                                 15.4           0.5            1.97            3.30E-03

                                                                   No CI, 2-way KP
                                                                                                             15.75         0.85            1.62            2.40E-03

                                                                            KP Only, 4-way
                                                                               KP+Symbol Int.         17.65         2.75           0             2.40E-04


                                                                     IEEE P802.3dj Task Force, March 2023                                                   8

## Page 9

DFE Based Rx with Hard Decoding


                                                                   • Concatenated FEC Interleaving proposal
                                                              yields close to ideal interleaving, i.e.
                                                   ~0.05dB SNR penalty
                                                                   • Bypassing Convolutional Interleaver, i.e.
                                                 low latency mode, yields 0.5dB SNR
                                                        penalty
                                                                   • Bypassing Convolutional Interleaver,
                                                 even with DFE and hard decoding of
                                                         inner code, yields a positive coding gain
                                                          of 0.8dB





                                                                     IEEE P802.3dj Task Force, March 2023                                                   9

## Page 10

𝟎𝟎.SOVA Based Rx with Soft Decoding (𝜶𝜶=    𝟕𝟕𝟕𝟕)

                                                                 • Proposed Concatenated code Interleaving
                                                                            is within 0.05dB of ideal Interleaving
                                                                 • CI bypass yields SNR penalty in 0.35-0.7dB
                                                   range compared to full depth CI
                                                                 • Bypassing CI still yields a big positive Net
                                                  Coding Gain of >=2.5dB
                                                                                                             Req. SNR for  Penalty wrst Net Coding gain vs  Req. Inner code
                                                                                                                6.2e-13 FER      Full CI       (HD DFE)         Input BER

                                                                                                                 Full CI                                                                                                                   14.5          0             3.17            4.85E-03
                                                                                       1/2 CI
                                                                                                               14.75         0.25           2.92            3.60E-03
                                                                     No CI, 4-way KP
                                                                                                               14.85         0.35           2.82            3.00E-03

                                                                     No CI, 2-way KP
                                                                                                                   15.2           0.7            2.47            2.20E-03

                                                                               KP Only, 4-way
                                                                                 KP+Symbol Int.        17.95         3.45           0



                                                                     IEEE P802.3dj Task Force, March 2023                                                  10

## Page 11

Summary

 In this presentation we introduced a simple, yet practical statistical system
    model to assess the effect of burst errors on the Concatenated FEC scheme

 This presentation shows the robust performance of the Concatenated FEC
    scheme in presence of bursts as well as AWGN error models

 The analysis also shows, the small to moderate coding gain penalty associated
    with variable depth of Convolutional Interleaver for applications that can
    tradeoff coding gain and latency





                                                                     IEEE P802.3dj Task Force, March 2023                                                  11
