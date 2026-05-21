# Quantization Noise in COM – Direct Model or Proxy?

## Page 1

Quantization Noise in COM –
  Direct Model or Proxy?





   Hossein Shakiba
   Huawei Technologies Canada
   April 2025





May 2025                                                       IEEE 802.3 Interim

## Page 2

Background

In contribution shakiba_3dj_02_2405.pdf the impact of quantization noise on COM channel
  compliance verification was analyzed and a direct method for modeling it was proposed
Contribution healey_3dj_01b_2405.pdf considered using existing means (e.g. scaling eta_0) as
  a proxy to represent quantization noise
                                                                                   May 2024
At the time, there was more support for using the simpler
  proxy method
  Still considerable Y’s and a lot of undecideds
The “N” outcome was mostly motivated by the argument of “reference receiver trap”
Eta_0 was elevated to 1E-8V2/GHz to include the effect of quantization noise
While the argument of proxy is generally understandable and in many cases applicable,
  quantization noise is too important to be ignored or represented by a simple proxy
Also, it would have helped if the theoretical basis of the direct modeling approach and its
  calculation overhead were better understood, justified, and quantified
 May 2025                                                       IEEE 802.3 Interim                                         2

## Page 3

Facts to Consider

A big part of the “reference receiver trap” was to avoid features that are implementation-
  specific and could cause unreasonable complication
Vast majority to almost all receiver implementations nowadays use ADC, making this
  architecture generic and de-facto, and the natural baseline for the reference receiver
Shift in paradigm to consider the non-ADC-based receiver implementation-specific
Direct modeling of quantization noise stands on a solid theoretical foundation and can be
  simply embedded with reasonable overhead
Quantization noise has some unique and specific attributes that makes it not a good candidate
  to be replaced by a proxy as simple as a fix scaled and uncorrelated eta_0 noise term
Several other attributes of the current reference receiver and existing noise terms are likely
  less important and arguably more implementation-specific
Uncertainty around TxFFE optimization in the absence of a realistic quantization noise

 May 2025                                                       IEEE 802.3 Interim                                         3

## Page 4

Motivation

Some observations and developments since then:
  There was a lack of enough data and clarity on the extend of the overhead of adding the quantization noise
   model to the COM flow
  Noticeable ongoing interests and requests to further follow up on this topic
  Several direct requests for having access to the COM Matlab function with the capability
 More data have been generated and some presented by others since then
  Recent changes in the COM code motivates an attempt to re-quantify the effect of quantization noise
 The latest released version (480) of the COM Matlab function incorporates the feature
    Demonstrates a reasonable run time overhead for the added value (also see shakiba_3dj_COM_03_2505.pdf)
    Provides a wider access
    There are few COM commit requests in recent COM ad hoc meetings that affect the COM results (bug fixes)
Hopefully consensus will be built and a move in the right direction will be made:
  1)  Enough support for adding quantization noise to the COM flow
  2) … or use the presented material as a reference for people who wish to use the feature for further exploration

 May 2025                                                       IEEE 802.3 Interim                                         4

## Page 5

Quantization Noise Model

Quantization noise is a new noise term added between CTLE and RxFFE
                                                                      DFE/                                 CTLE      ADC      +     RxFFE                                                             MLSE
                                                   Quantization Noise
It can be modeled by a white random noise with uniform distribution over –LSB/2 to +LSB/2 at
  the injection point
                                   Quantization Noise PDF                      Probability of Clip
                                         at Injection Point                                                + 𝐶𝐶𝐶𝐶𝐶𝐶𝐶𝐶𝐿𝐿𝐿𝐿𝐿𝐿𝐿𝐿𝐿𝐿


                                                                CTLE Signal PDF                                                                     𝐿𝐿𝐿𝐿𝐿𝐿
                  − 𝐿𝐿𝐿𝐿𝐿𝐿2⁄        + 𝐿𝐿𝐿𝐿𝐿𝐿2⁄

                                                              𝐿𝐿𝐿𝐿𝐿𝐿
                                          𝜎𝜎𝑞𝑞𝑞𝑞=                                                                                                                                        −𝐶𝐶𝐶𝐶𝐶𝐶𝐶𝐶𝐿𝐿𝐿𝐿𝐿𝐿𝐿𝐿𝐿𝐿                                 12
                                                                                    Probability of Clip
Quantization clip level can be calculated from the desired probability of signal clipping
LSB, quantization step size, can be calculated from the desired number of bits and clip level
Note that modeling quantization functionality is outside the scope, it is only its noise
 May 2025                                                       IEEE 802.3 Interim                                         5

## Page 6

Impact of Quantization Noise on CTLE Utilization

Quantization noise has a prominent impact on the equalizer distribution and optimization





           High CTLE utilization
                                                                High CTLE utilization               within today’s
                                                                       within today’s              practical ADC range
                                                                              practical ADC range




CTLE high-frequency gain (gDC) utilization increases with increasing quantization noise
  CTLE search range can not be generally reduced (fixing gDC to speed up optimization is not a choice)
CTLE high-frequency utilization is unrealistically minimal when eta_0 is used as a proxy
As expected, CTLE low-frequency boost (gDC2) utilization is not impacted
 May 2025                                                       IEEE 802.3 Interim                                         6

## Page 7

Impact of Quantization Noise on COM

With direct modeling, the impact of quantization noise on COM can be quantified accurately,
  predictively, and realistically





For the test channels, at least 6 bits is needed to contain the quantization noise
Even with 6 bits, the test channels suffer anywhere between 0.47dB to 1.86dB of COM penalty
 May 2025                                                       IEEE 802.3 Interim                                         7

## Page 8

The Concern with eta_0 Proxy Approach

With eta_0 = 5E-9 and three scale values of 1.5, 2, and 3 COM was calculated for the test cases
For each individual channel and using data from the plot on the previous slide, the calculated
 COM was mapped to an equivalent number of bits that would result in the same COM





                             Sample space is a good
                            representation of CR/KR channels


Ideally, it is expected that the equivalent number of bits be independent of channel loss
The variation and dependency/correlation to channel loss is evident
 May 2025                                                       IEEE 802.3 Interim                                         8

## Page 9

COM Results Comparison

As a result, the best estimate of the equivalent number of bits that each scale value reflects is
  its average over channels
These averages are used to calculate COM that direct model of quantization noise yields
COM values obtained from two methods (eta_0 proxy and direct model) now can be
 compared for the test channels





 May 2025                                                       IEEE 802.3 Interim                                         9

## Page 10

COM Difference

Closer observations:
  For channels with IL >~ 40dB the proxy method generally under-estimates COM
  For channels with IL < ~40dB the proxy method generally over-estimates COM
 Many channels with similar IL can exhibit large COM differences (even more than 1dB)
  Correlation in general is not tight enough
  Depending on the number of quantization bits (even in a practical range), channel, and insertion loss, the
    difference could be as much as ±1.5dB, which is unacceptable and could flip pass/fail cases





 May 2025                                                       IEEE 802.3 Interim                                        10

## Page 11

Pass/Fail and Flipping Cases

The difference between COMs from two methods causes some cases to flip the pass/fail test





 May 2025                                                       IEEE 802.3 Interim                                        11

## Page 12

CTLE Utilization Comparison

A noticeable population of cases do not properly utilize CTLE with the proxy method





The trend of CTLE under-utilization as quantization noise increases is against expectation
  Percentage of cases that utilize
   more than 16dB (out of 20dB
    or more than 80%) of CTLE:



 May 2025                                                       IEEE 802.3 Interim                                        12

## Page 13

On the COM Simulation Run Time

A recent review of one of the changes in COM version 480 revealed that a part of one of the
  earlier commit requests was not properly implemented
This change has to do with the method for calculating quantization noise during optimization
  iterations
 Method 1 is less accurate, but runs faster (3% run time overhead)
 Method 2 is more accurate but runs slower (106% run time overhead or 2X slower that method 1)
Currently, due to a bug both methods are executed but ultimately method 1 overrides the new
 method
Consequently, less accurate result of method 1 is yielded with slow run time of method 2 
A COM commit request will be presented in the COM ad hoc meeting this week to address this
  issue (shakiba_3dj_COM_03_2505.pdf)


 May 2025                                                       IEEE 802.3 Interim                                        13

## Page 14

On the COM Simulation Run Time

Run time results without quantization noise and with quantization noise and for both methods
  across 112 test cases and 3 number of quantization bits:

                                                            Average Run Time [s]         Average Run Time [s]                                 Average Run Time [s]                                                            with Quantization Noise      with Quantization Noise                               without Quantization Noise                                                           (Method 1)                (Method 2)
                                      195                 201 (3% Overhead)         401 (106% Overhead)

The penalty in COM for the above test cases is less than a fraction of a dB except for two cases





 May 2025                                                       IEEE 802.3 Interim                                        14

## Page 15

Summary and Conclusion

Same study and data generation and analysis process was carried on a set of 110 C2C and a set
  of 208 C2M channels and similar results and trends were observed (see Appendix)
To include the direct model of quantization noise in the COM flow, a candidate proposal could
  look like the following:
  Scale back eta_0 from 1E-8V2/GHz to 5E-9V2/GHz
 Add direct model of quantization noise based on this presentation
  Set probability of clip, P_qc, to its default value of 2*DER0
  Choose number of quantization bits, N_qb, to match the average COM obtained when eta_0 was 1E-8V2/GHz

                                                             eta_0          P_qc                                           Channel                                 N_qb                                                            [V2/GHz]         ( = 2*DER0)
                                       CR / KR          5E-9         2 x 2E-4          5.62
                                          C2C            5E-9        2 x 0.67E-5         6.31
                                  C2M            5E-9         2 x 2E-5          6.56


 May 2025                                                       IEEE 802.3 Interim                                        15

## Page 16

 Thank You





   Hossein Shakiba
   Huawei Technologies Canada





May 2025                                                       IEEE 802.3 Interim

## Page 17

Appendix





  C2C and C2M Test Case Results





May 2025                                                       IEEE 802.3 Interim

## Page 18

Impact of Quantization Noise on CTLE Utilization


       High CTLE utilization
          within today’s                                       High CTLE utilization
         practical ADC range                                         within today’s
                                                                          practical ADC range





      High CTLE utilization
         within today’s                                       High CTLE utilization
        practical ADC range                                         within today’s
                                                                         practical ADC range





May 2025                                                       IEEE 802.3 Interim                                        18

## Page 19

Impact of Quantization Noise on COM



                                                                                                      0.62dB
                                                                                                                   to
                                                                                                      1.09dB





                                                                                                      0.44dB
                                                                                                                   to
                                                                                                      1.21dB





May 2025                                                       IEEE 802.3 Interim                                        19

## Page 20

The Concern with eta_0 Proxy Approach





                                      Sample space is a good
                                        representation of C2C channels





                                      Sample space is a good
                                        representation of C2M channels



May 2025                                                       IEEE 802.3 Interim                                        20

## Page 21

COM Results Comparison





May 2025                                                       IEEE 802.3 Interim                                        21

## Page 22

COM Difference





May 2025                                                       IEEE 802.3 Interim                                        22

## Page 23

Pass/Fail and Flipping Cases





May 2025                                                       IEEE 802.3 Interim                                        23

## Page 24

Pass/Fail and Flipping Cases





May 2025                                                       IEEE 802.3 Interim                                        24

## Page 25

CTLE Utilization Comparison





 Percentage of cases that utilize
  more than 12dB (out of 20dB
   or more than 60%) of CTLE:





May 2025                                                       IEEE 802.3 Interim                                        25

## Page 26

CTLE Utilization Comparison





 Percentage of cases that utilize
  more than 10dB (out of 20dB
   or more than 50%) of CTLE:





May 2025                                                       IEEE 802.3 Interim                                        26

## Page 27

Backup Slides





   Channel and COM Info





May 2025                                                       IEEE 802.3 Interim

## Page 28

CR/KR Test Channels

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



May 2025                                                       IEEE 802.3 Interim                                        28

## Page 29

C2C Test Channels

           Channel #                                Channel Source
            1 – 72     https://www.ieee802.org/3/dj/public/tools/c2c/heck_3dj_02_2405.zip
            73 – 85    https://www.ieee802.org/3/dj/public/tools/c2c/heck_3dj_02_2403.zip
           86 – 110    https://www.ieee802.org/3/dj/public/tools/c2c/mellitz_3dj_03_elec_230504.zip





May 2025                                                       IEEE 802.3 Interim                                        29

## Page 30

C2M Test Channels

           Channel #                                Channel Source
             1 – 4     https://www.ieee802.org/3/dj/public/tools/c2m/mellitz_3dj_02_2409.zip
            5 – 64     https://www.ieee802.org/3/dj/public/tools/c2m/kareti_3dj_elec_02_240111.zip
            65 – 82    https://www.ieee802.org/3/dj/public/tools/c2m/gore_3dj_elec_02_231026.zip
                        https://www.ieee802.org/3/dj/public/tools/c2m/lim_3dj_01_230629.zip
            83 – 85    https://www.ieee802.org/3/dj/public/tools/c2m/lim_3dj_02_230629.zip
                        https://www.ieee802.org/3/dj/public/tools/c2m/lim_3dj_06_2309.zip
           86 – 101
                        https://www.ieee802.org/3/dj/public/tools/c2m/weaver_3dj_elec_02_230831.zip
           102 – 117
           118 – 123   https://www.ieee802.org/3/dj/public/tools/c2m/shanbhag_3dj_03_2305.zip
                        https://www.ieee802.org/3/dj/public/tools/c2m/akinwale_3dj_02_2307.zip
           124 – 206   https://www.ieee802.org/3/dj/public/tools/c2m/akinwale_3dj_03_2307.zip
                        https://www.ieee802.org/3/dj/public/tools/c2m/akinwale_3dj_04_2307.zip
                        https://www.ieee802.org/3/dj/public/tools/c2m/rabinovich_3dj_02_230116.zip            207- 208                        https://www.ieee802.org/3/dj/public/tools/c2m/rabinovich_3dj_03_230116.zip


May 2025                                                       IEEE 802.3 Interim                                        30

## Page 31

CR/KR COM Config

COM version 480_hs2p3 (customization _hs2p3 applies commit requests 4p8_1 to 4p8_5)





 May 2025                                                       IEEE 802.3 Interim                                        31

## Page 32

C2C COM Config

COM version 480_hs2p3 (customization _hs2p3 applies commit requests 4p8_1 to 4p8_5)





 May 2025                                                       IEEE 802.3 Interim                                        32

## Page 33

C2M COM Config

COM version 480_hs2p3 (customization _hs2p3 applies commit requests 4p8_1 to 4p8_5)





 May 2025                                                       IEEE 802.3 Interim                                        33
