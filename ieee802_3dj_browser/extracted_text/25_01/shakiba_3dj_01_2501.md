# Addition of Quantization Noise in COM

## Page 1

Addition of Quantization Noise in COM


  Supporting Document for Comments #360-370 Against Draft 1.3





   Hossein Shakiba
   Huawei Technologies Canada
   January 2025





January 2025                                                    IEEE 802.3 Interim

## Page 2

Background

In contribution shakiba_3dj_02_2405.pdf effects of quantization noise in COM channel
  compliance verification was analyzed and significance of its inclusion was demonstrated

Contribution healey_3dj_01b_2405.pdf considered using existing means (e.g. scaling eta_0) as
  a proxy to represent quantization noise
                                                                                   May 2024
At the time, there was more support for using the simpler
  proxy method
  Still considerable Y’s and a lot of undecideds

The “N” outcome was mostly motivated by the argument of “reference receiver trap”

While I generally understand the argument and agree with it where applicable, in my view the
  quantization noise is too important to be ignored or represented through a simple proxy

Also, it would have helped if the theoretical basis of the modeling approach and its calculation
  overhead were better understood, justified, and quantified

  January 2025                                                    IEEE 802.3 Interim                                         2

## Page 3

Facts to Consider

A big part of the “reference receiver trap” was to avoid features that are implementation-
  specific and could cause unacceptable complication for the purpose

Vast majority to almost all receiver implementations nowadays use ADC, making this
  architecture generic and de-facto, and the natural baseline for the reference receiver

Shift in paradigm to consider the non-ADC-based receiver implementation-specific

Quantization noise modeling stands on a solid theoretical foundation and can be simply
 embedded with very little overhead

Quantization noise has some unique and specific attributes that makes it not a good candidate
  to be replaced by a proxy as simple as a fix scaled and uncorrelated eta_0 noise term

Several other attributes of the current reference receiver and existing noise terms are likely
  less important and arguably more implementation-specific



  January 2025                                                    IEEE 802.3 Interim                                         3

## Page 4

Motivation

Some observations and developments since then:

  There was a lack of enough data and clarity on the extend of the overhead of adding the quantization noise
   model to the COM flow
  Noticeable ongoing interests and requests to further follow up on this topic
  Several direct requests for having access to the COM Matlab function with the capability
 More data have been generated and some presented by others since then
 The latest beta version (480beta2) of the COM Matlab function incorporates the feature

     Clearly quantifies a very reasonable calculation overhead for the added value

    Provides a wider access

    There will be a COM change request follow-up in the next COM ad hoc meeting

Comments #360-370 along with this contribution is another effort to bring more awareness
 and the importance of the quantization noise to the audience’s attention

Hopefully consensus will be built and a move in the right direction will be made


  January 2025                                                    IEEE 802.3 Interim                                         4

## Page 5

Quantization Noise Model

Quantization noise is a new noise term added between CTLE and RxFFE

                                                                      DFE/
                                 CTLE      ADC      +     RxFFE
                                                             MLSE

                                                   Quantization Noise
It is modeled by a white random noise with uniform distribution over –LSB/2 to +LSB/2 at the
  injection point
                                   Quantization Noise PDF                      Probability of Clip
                                         at Injection Point                                                + 𝐶𝑙𝑖𝑝𝐿𝑒𝑣𝑒𝑙



                                                                CTLE Signal PDF                                  𝐿𝑆𝐵
                  − 𝐿𝑆𝐵2        + 𝐿𝑆𝐵2

                               𝐿𝑆𝐵
                        𝜎𝑞𝑛=                                                                        −𝐶𝑙𝑖𝑝𝐿𝑒𝑣𝑒𝑙                                 12
                                                                                    Probability of Clip

Quantization clip level is calculated from the desired probability of signal clipping

LSB, the quantization step size, is calculated from the desired number of bits and clip level

Note that modeling quantization functionality is outside the scope, it is only its noise
  January 2025                                                    IEEE 802.3 Interim                                         5

## Page 6

Impact of Quantization Noise on Equalization

Quantization noise has a prominent impact on the equalizer distribution and optimization





          High CTLE utilization
                                                                High CTLE utilization              within today’s
                                                                       within today’s             practical ADC range
                                                                              practical ADC range





CTLE high-frequency gain (gDC) utilization increases with increasing quantization noise

  CTLE search range can not be generally reduced (fixing gDC to speed up optimization is not a choice)

CTLE high-frequency utilization is unrealistically minimal when eta_0 is used as a proxy

As expected, CTLE low-frequency boost (gDC2) utilization does not change
  January 2025                                                    IEEE 802.3 Interim                                         6

## Page 7

Impact of Quantization Noise on COM

Impact of quantization noise on COM is quantified more accurately, predictively, and
  realistically





For the test channels, at least 6 bits is recommended to contain the quantization noise

With 6 bits, the test channels suffer anywhere between 0.44dB to 1.07dB of COM penalty


  January 2025                                                    IEEE 802.3 Interim                                         7

## Page 8

The Issue with eta_0 Proxy Approach

Mapping COM data from when eta_0 is scaled (proxy) to COM data from sweeping number of
  bits (previous slide) reveals the number of bits that scaling represents for each channel





Equivalent number of bits that each scaling value represents is the average over channels and
  can be mapped to the COM value that quantization                                  eta_0 x2   eta_0 x3   eta_0 x4
  noise model would have given for each channel                 Equivalent Number of Bits     5.62       4.97       4.65                                                                                                            min     -1.03      -1.49      -1.64
                                                                     COM Error [dB]     max     0.87       1.53       2.17
                                                                                                                                        std     0.36       0.55       0.69For the test channels, correlation is weak
  January 2025                                                    IEEE 802.3 Interim                                             Less Accurate         8

## Page 9

Description of Comments

Comment #360:

  Page 757, after Section 178A.1.7.5

 Add a new sub-section “178A.1.7.6 Quantization noise”

              178A.1.7.6 Quantization noise

            The power spectral density of the quantization noise at the input of the quantized time receiver
               equalizer is defined by Equation (178A-X0).

         𝑆𝑞𝑛𝜃= 𝜎𝑞2 𝑓𝑏                                               178A −X0

             where 𝜎𝑞2 is the power of the quantization noise at the output of the quantizer defined by Equation
             (178A-X1).

                    𝜎𝑞2 = 𝐿𝑆𝐵2 12                                               178A −X1

             where 𝐿𝑆𝐵is the quantization step size defined by Equation (178A-X2).

          𝐿𝑆𝐵= 2 𝐶𝐿  2𝑁𝑞𝑏−1                                         178A −X2

  January 2025                                                    IEEE 802.3 Interim                                         9

## Page 10

Description of Comments

           where 𝐶𝐿is the quantization clip level defined by Equation (178A-X3).

         𝐶𝐿= −𝑃−1 𝑃𝑞𝑐2                                             178A −X3

           where 𝑃is the cumulative distribution function of the signal prior to quantization defined by
            Equation (178A-X4).

      𝑃𝑦= 𝑦𝑝𝑢𝑑𝑢                                            178A −X4                 −∞

           where 𝑝is the probability density function of the signal prior to quantization defined by Equation
            (178A-X5).

       𝑝𝑦= 𝑝𝑠𝑖𝑔𝑦∗𝑝𝑛𝑜𝑖𝑠𝑒𝑦                                       178A −X5

           where
               𝑝𝑠𝑖𝑔is the probability density function of the noiseless signal prior to quantization obtained by
               following the procedure defined in 93A.1.7.1 with pulse response ℎ𝑛replaced by the pulse
               response from the input of the transmitter FFE to the input of the quantizer.



January 2025                                                    IEEE 802.3 Interim                                        10

## Page 11

Description of Comments

              𝑝𝑛𝑜𝑖𝑠𝑒is the probability density function of the noise prior to quantization estimated by a
              Gaussian distribution* defined by Equation (178A-X6).

                                       𝑦2
                          −                             1       2
           𝑝𝑛𝑜𝑖𝑠𝑒𝑦= 2𝜋𝑒  2𝜎𝑛𝑜𝑖𝑠𝑒                                        178A −X6

           where  2     is the power of the noise prior to quantization defined by Equation (178A-X7).                    𝜎𝑛𝑜𝑖𝑠𝑒

                 2        2    𝐾−1  𝑘2    2     2     2
                𝜎𝑛𝑜𝑖𝑠𝑒 = 𝜎𝑟𝑛 +  𝑘=1 𝜎𝑥𝑛 + 𝜎𝑡𝑛 + 𝜎𝑗𝑛 + 𝜎𝑖𝑛                          178A −X7

           where each of the terms in the Equation (178A-X7) is calculated from the general Equation
           (178A-X8) using their corresponding power spectral densities obtained from sections 178A.1.7.1
              to 178A.1.7.5.

            𝜎2 = 𝜋𝑆𝜃𝑑𝜃                                              178A −X8                  −𝜋



              * The actual noise probability distribution is not necessarily Gaussian. However, for the purpose of equalizer optimization a
                Gaussian assumption helps optimization algorithm run time by avoiding to calculate the noise PDF every time. The final
         COM will be based on the actual noise PDF.

January 2025                                                    IEEE 802.3 Interim                                        11

## Page 12

Description of Comments

Comment #361:

  Page 754, Section 178A.1.7, Figure 178A-7

 Add quantization noise to the figure



                                                                                                                                         Quantization
                                                                                                                                     Noise





  January 2025                                                    IEEE 802.3 Interim                                        12

## Page 13

Description of Comments

Comment #362:

  Page 755, Section 178A.1.7, Table 178A-9

 Add number of quantization bits and clipping rate to the table





                             Number of quantization bits                  𝑁𝑞𝑏        −
                                     Quantization clip rate                             𝑃𝑞𝑐        −



  January 2025                                                    IEEE 802.3 Interim                                        13

## Page 14

Description of Comments

Comment #363:

  Page 755, Section 178A.1.7, Equation (178A-14)

 Add Quantization Noise PSD



                                                         +𝑆𝑞𝑛θ





                    𝑆𝑞𝑛θ                      is the quantization noise power spectral density defined in 178A.1.7.6



  January 2025                                                    IEEE 802.3 Interim                                        14

## Page 15

Description of Comments

Comment #364:

  Page 754, Section 178A.1.7, Line 32

  Change “sampler” to “quantizer”

Comment #365:

  Page 755, Section 178A.1.7, Line 15

  Change “sampler” to “quantizer”

Comment #366:

  Page 757, Section 178A.1.8.1, Line 43

  Change “sampler” to “quantizer”





  January 2025                                                    IEEE 802.3 Interim                                        15

## Page 16

Description of Comments

Comment #367:

  Page 758, Section 178A.1.8.1, Figure 178A-9

 Add quantization noise after sampler




                                               Quantization
                                                Noise





  January 2025                                                    IEEE 802.3 Interim                                        16

## Page 17

Description of Comments

Comment #368:

  Page 761, Section 178A.1.9, Equation (178A-34)

 Add Quantization Noise PSD



                                                  +𝑆𝑞𝑛θ





  January 2025                                                    IEEE 802.3 Interim                                        17

## Page 18

Description of Comments

Comment #369:

  Page 761, Section 178A.1.10.2, Line 51

 Add the following before the last sentence



           Add quantization noise by convolving  the  resulting  probability density function with the
               quantization noise probability distribution function defined by evaluating Equation (178A-X9)
               sequentially for integer values 𝑗= 1 to 𝑗= 𝑁𝑤with 𝑝𝑞𝑛initialized to a Dirac delta function.

                                       1         𝑦
         𝑝𝑞𝑛𝑦= 𝑝𝑞𝑛𝑦∗ 𝑤𝑙𝑖𝑚𝑗𝑝𝑞𝑖  𝑤𝑙𝑖𝑚𝑗
             178A −X9

             where
            𝑁𝑤is the total number of taps in the feed-forward filter of the receiver equalizer defined in
                 178A.1.8.1.

               𝑤𝑙𝑖𝑚is the optimized vector of taps in the feed-forward filter of the receiver equalizer defined
                  in 178A.1.8.1.
  January 2025                                                    IEEE 802.3 Interim                                        18

## Page 19

Description of Comments

               𝑝𝑞𝑖is the probability density function of the quantization noise at its injection point defined by
              Equation (178A-X10).

                    1 𝐿𝑆𝐵 − 𝐿𝑆𝐵2 ≤𝑦< 𝐿𝑆𝐵2
         𝑝𝑞𝑖𝑦=                                                  178A −X10
                      0         𝑂𝑡ℎ𝑒𝑟𝑤𝑖𝑠𝑒

           where 𝐿𝑆𝐵is defined by Equation (178A-X2) with replacing 𝑝𝑛𝑜𝑖𝑠𝑒with the actual probability
             density function of the noise prior to quantization and after optimization during execution of the
              equation.





January 2025                                                    IEEE 802.3 Interim                                        19

## Page 20

Description of Comments

Comment #370:

  Page 762, Section 178A.1.11, Figure 178A-10

 Add quantization noise after sampler



                                          Quantization
                                           Noise





  January 2025                                                    IEEE 802.3 Interim                                        20

## Page 21

Thank You 





   Hossein Shakiba
   Huawei Technologies Canada





January 2025                                                    IEEE 802.3 Interim

## Page 22

COM Info

Version

 COM version 480beta2_hs1p0
  Customization _hs1p0 applies changes for which a follow-up request will be presented in the next COM ad hoc

Configuration





  January 2025                                                    IEEE 802.3 Interim                                        22

## Page 23

Test Channels Info


           Channel #                                Channel Source

              1       https://www.ieee802.org/3/dj/public/tools/CR/lim_3dj_03_230629.zip

              2       https://www.ieee802.org/3/dj/public/tools/CR/lim_3dj_04_230629.zip

             3 – 7     https://www.ieee802.org/3/dj/public/tools/CR/kocsis_3dj_02_2305.zip

            8 – 34     https://www.ieee802.org/3/dj/public/tools/KR/mellitz_3dj_02_elec_230504.zip

            35 – 40    https://www.ieee802.org/3/dj/public/tools/CR/shanbhag_3dj_01_2305.zip

            41 – 44    https://www.ieee802.org/3/dj/public/tools/KR/shanbhag_3dj_02_2305.zip

            45 – 80    https://www.ieee802.org/3/dj/public/tools/KR/weaver_3dj_02_2305.zip

            81 – 88    https://www.ieee802.org/3/dj/public/tools/KR/weaver_3dj_elec_01_230622.zip

              89      https://www.ieee802.org/3/dj/public/tools/CR/lim_3dj_07_2309.zip

            90 – 96    https://www.ieee802.org/3/dj/public/tools/KR/akinwale_3dj_01_2310.zip

           97 – 100    https://www.ieee802.org/3/dj/public/tools/CR/akinwale_3dj_02_2311.zip

           101 – 112   https://www.ieee802.org/3/dj/public/tools/CR/weaver_3dj_02_2311.zip



January 2025                                                    IEEE 802.3 Interim                                        23
