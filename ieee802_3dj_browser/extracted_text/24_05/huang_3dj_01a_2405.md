# Details for Hamming(68,60) Code

## Page 1

Details for Hamming(68,60) Code
(In support of comments #611 and #612 against D1.0)


 Kechao Huang
 Huawei





                                                    IEEE P802.3dj Task Force, May 2024

## Page 2

Supporters


  Xiang He, Huawei

   Sridhar Ramesh, Maxlinear

   Matt Brown, Alphawave Semi

  Arnon Loewenthal, Alphawave Semi

  Vasudevan Parthasarathy, Broadcom

  Jamal Riani, Marvell

   Zvi Rechtman, Nvidia





                                                             IEEE P802.3dj Task Force, May 2024

## Page 3

Introduction




•  Comment #611 submitted by author to include

    details on the construction process and parity-

   check matrix of the adopted Hamming(68,60)

   code in sub-clause “177.4.4 Inner FEC encode”.


•  Comment #612 to correct the terminology of

   Generator Matrix.





                                                                     IEEE P802.3dj Task Force, May 2024                                                   3/103/

## Page 4

Introduction (Cont'd)

•  For a linear (𝑛,𝑘) code, each 𝑘-bit message 𝒖is encoded

                                                                                                                      The systematic double-extended Hamming code is most naturally defined in terms of its parity-
                                                                                                                                    check matrix. Consider the function 𝑔which maps an integer 𝑖, 0 ≤𝑖≤127, to the column vector    into a 𝑛-bit codeword 𝒄by a 𝑘× 𝑛generator matrix 𝑮
                                                                                                                                                                                                                                                                   𝑠0,𝑖

                                                                                                                                                                                                                                                                          ⋮                                                                                                                                                                                                                                                                                                                                               ,               𝒄= 𝒖∙𝑮                                               𝑔𝑖=  𝑠1,𝑖                                                                                                                                                                                                                                                                   𝑠6,𝑖
                                                                                                                                                                                                                                                                  𝑠7,𝑖
                                                                                                                                                     1•  There exists an (𝑛−𝑘) × 𝑛parity-check matrix 𝑯such
                                                                                                                                         where, 𝑖= 64𝑠6,𝑖+ 32𝑠5,𝑖+ ⋯+ 2𝑠1,𝑖+ 𝑠0,𝑖, and

                                                                                                                                            𝑠7,𝑖= (𝑠0,𝑖∧𝑠2,𝑖) ∨(𝑆0,𝑖∧𝑆1,𝑖∧𝑆2,𝑖) ∨(𝑠0,𝑖∧𝑠1,𝑖∧𝑆2,𝑖).    that an 𝑛-bit 𝒄is a codeword if and only if
                                                                                                                      The parity-check matrix is then a 9×128 binary matrix:

                                                                     𝐻= [𝑔0  : 𝑔62  , 𝑔64  : 𝑔94  , 𝑔96): 𝑔(110  , 𝑔112): 𝑔(118  , 𝑔120  , 𝑔122  , 𝑔(124),                𝒄∙𝑯𝑻= 𝟎                                                                                               𝑔63  , 𝑔95  , 𝑔111  , 𝑔119  , 𝑔121  , 𝑔123  , 𝑔125 :𝑔(127)]
                                                                                                                                                almost consecutive values
•  There is a fact that                                                                                 where g(a):g(b) represents [g(a),g(a+1),g(a+2),…,g(b)].                                                                                                               To obtain the encoder matrix 𝐺, we calculate
               𝑮∙𝑯𝑻= 𝟎                                𝑃= 𝐵𝑔0  : 𝑔62  , 𝑔64  : 𝑔94  , 𝑔96): 𝑔(110  , 𝑔112):𝑔(118  , 𝑔120  , 𝑔122  , 𝑔124   ,                                                                                                                                        where:
                                                                                                                              B=[ 𝑔63  , 𝑔95  , 𝑔111  , 𝑔119  , 𝑔121  , 𝑔123  , 𝑔125  : 𝑔(127)]−1.
•  The systematic Hamming code is most naturally defined       Finally, the generator matrix of the Hamming code is
    in terms of its parity-check matrix                                                    and a 119-bit message          𝐺= [𝐼; 𝑃𝑇],
                                                                                                 𝑏=  𝑏0, 𝑏1, … , 𝑏118
       ▪  Hamming(128,119) in OIF-400ZR and ITU-T G.709.3                     is encoded to the 128-bit code word
                                                                                                    𝑐=  𝑐0, 𝑐1, … , 𝑐127 = 𝑏𝐺
       ▪  See Error Control Coding by S. Lin and D. J. Costello                                               Hamming(128,119)

•  The construction process and parity-check matrix can provide guidance for implementation,

    especially for decoder design.
                                                                    IEEE P802.3dj Task Force, May 2024                                                   4/104/

## Page 5

Construction process of Hamming(68,60) code
•  Consider a single-error-correcting primitive (or narrow-sense) BCH(127,120) code, usually known

   as Hamming(127,120), with following parity-check matrix
                                                                                                              See Error Control Coding
                          𝑯7×127 =[𝛼0, 𝛼1, 𝛼2, … , 𝛼67, 𝛼68, … , 𝛼125, 𝛼126]                          (S. Lin and D. J. Costello)
•  Here, 𝛼is a primitive element in Galois field GF(27) with primitive polynomial 𝑥7 + 𝑥3 + 1. The
   element 𝛼𝑖in GF(27) can be represented as a binary vector of length 7 bits
                                                                                   s0,𝑖
                                                                                     s1,𝑖
                                                                                   s2,𝑖
                                    𝛼𝑖=  s3,𝑖
                                                                                   s4,𝑖
                                                                                   s5,𝑖
                                                                                   s6,𝑖
•  The corresponding parity-check matrix of the extended Hamming(128,120) code is as follows:
                              𝛼0 𝛼1 𝛼2    𝛼67 𝛼68    𝛼125 𝛼126  07×1                      𝑯8×128 =       …      …
                             1  1  1     1   1      1   1    1
•  The Hamming(68,60) code can be obtained by deleting the right-most 60 columns of 𝑯8×128:

                              𝛼0 𝛼1 𝛼2    𝛼67 𝛼68    𝛼125 𝛼126  07×1                      𝑯8×68 =       …      …
                             1  1  1     1   1      1   1    1
                                                                    IEEE P802.3dj Task Force, May 2024                                                   5/105/

## Page 6

Construction process of Hamming(68,60) code (Cont'd)
•  The parity-check matrix of the Hamming(68,60) code is

                                       𝛼0 𝛼1 𝛼2    𝛼67
                                𝑯8×68 =       …
                                      1  1  1     1

         1 0 0 0 0 0 0 1 0 0 0 1 0 0 1 1 0 0 0 1 0 1 1 1 0 1 0 1 1 0 1 1 0 0 0 0 0 1 1 0 0 1 1 0 1 0 1 0 0 1 1 1 0 0 1 1 1 1 0 1 1 0 1 0 0 0 0 1
         0 1 0 0 0 0 0 0 1 0 0 0 1 0 0 1 1 0 0 0 1 0 1 1 1 0 1 0 1 1 0 1 1 0 0 0 0 0 1 1 0 0 1 1 0 1 0 1 0 0 1 1 1 0 0 1 1 1 1 0 1 1 0 1 0 0 0 0
         0 0 1 0 0 0 0 0 0 1 0 0 0 1 0 0 1 1 0 0 0 1 0 1 1 1 0 1 0 1 1 0 1 1 0 0 0 0 0 1 1 0 0 1 1 0 1 0 1 0 0 1 1 1 0 0 1 1 1 1 0 1 1 0 1 0 0 0
 =   0 0 0 1 0 0 0 1 0 0 1 1 0 0 0 1 0 1 1 1 0 1 0 1 1 0 1 1 0 0 0 0 0 1 1 0 0 1 1 0 1 0 1 0 0 1 1 1 0 0 1 1 1 1 0 1 1 0 1 0 0 0 0 1 0 1 0 1
         0 0 0 0 1 0 0 0 1 0 0 1 1 0 0 0 1 0 1 1 1 0 1 0 1 1 0 1 1 0 0 0 0 0 1 1 0 0 1 1 0 1 0 1 0 0 1 1 1 0 0 1 1 1 1 0 1 1 0 1 0 0 0 0 1 0 1 0
         0 0 0 0 0 1 0 0 0 1 0 0 1 1 0 0 0 1 0 1 1 1 0 1 0 1 1 0 1 1 0 0 0 0 0 1 1 0 0 1 1 0 1 0 1 0 0 1 1 1 0 0 1 1 1 1 0 1 1 0 1 0 0 0 0 1 0 1
         0 0 0 0 0 0 1 0 0 0 1 0 0 1 1 0 0 0 1 0 1 1 1 0 1 0 1 1 0 1 1 0 0 0 0 0 1 1 0 0 1 1 0 1 0 1 0 0 1 1 1 0 0 1 1 1 1 0 1 1 0 1 0 0 0 0 1 0
         1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
•  To obtain the encoder matrix 𝑮, we calculate

                         𝑃=𝐵∙[𝑔0  , 𝑔1  , 𝑔2  , … , 𝑔58  , 𝑔59 ]
    where,
                 B= 𝑔60  , 𝑔61  , 𝑔62  , 𝑔63  , 𝑔64  , 𝑔65  , 𝑔66  , 𝑔67  −1
•   Finally, the generator matrix of the Hamming(68,60) code is,

                       𝑮= 𝑰60 ; 𝑮60,8  ,

                                                                   matrix to generate the 8 parity bits.    where 𝑰60 is the 60×60                                identity matrix, and 𝑮60,8 = 𝑷𝑇is a 60×8

                                                                    IEEE P802.3dj Task Force, May 2024                                                   6/106/

## Page 7

Summary


•   Details on the construction and parity-check matrix of the Hamming(68,60) code are provided as

   an informative part in the specification draft
      ▪  One can have verification by checking 𝑮∙𝑯𝑻= 𝟎
      ▪  Generator matrix remains the same
      ▪  The implementer may choose any parity-check matrix satisfying the constraint 𝑮∙𝑯𝑻= 0 for
       Inner FEC decoder implementation

•  Suggest to include the details on Hamming(68,60) code to enhance the completeness of the

   sub-clause “177.4.4 Inner FEC encode”





                                                                 IEEE P802.3dj Task Force, May 2024                                                   7/107/

## Page 8

Proposed Changes to D1.0

•  Change the sentences in sub-clause “177.4.4 Inner FEC encode”, page 253 lines 48-50 to the
                                                                                                              *Following the description style of Hamming(128,119)    following text:                                                                                               code in OIF-400ZR and ITU-T G.709.3

       The systematic Hamming code is most naturally defined in terms of its parity-check matrix. Consider
        the function 𝑔which maps an integer 𝑖, 0≤𝑖≤67, to a column of binary vector:
                                                                                    s0,𝑖
                                                                                     s1,𝑖
                                                                                    s2,𝑖
                                                    𝛼𝑖       s3,𝑖                     𝑔𝑖=   =
                                                                                    s4,𝑖                                           1
                                                                                    s5,𝑖
                                                                                    s6,𝑖
                                                1
       where (𝑠0,𝑖, s1,𝑖, s2,𝑖, s3,𝑖, s4,𝑖, s5,𝑖, s6,𝑖) is the binary vector corresponding to the element 𝛼𝑖in the
        Galois field GF(27) with primitive polynomial 𝑥7 + 𝑥3 + 1. The element 𝛼𝑖can be expressed as a
         linear combination of 𝛼0, 𝛼1, 𝛼2, 𝛼3, 𝛼4, 𝛼5, 𝛼6 as follows:
          𝛼𝑖= 𝑠0,𝑖× 𝛼0 + 𝑠1,𝑖× 𝛼1 + s2,𝑖× 𝛼2 + s3,𝑖× 𝛼3 + s4,𝑖× 𝛼4 + s5,𝑖× 𝛼5 + s6,𝑖× 𝛼6


                                                                  IEEE P802.3dj Task Force, May 2024                                                   8/108/

## Page 9

Proposed Changes to D1.0 (Cont'd)


      The parity-check matrix is then an 8×68 binary matrix

                           𝐻=[ 𝑔0  , 𝑔1  , 𝑔2  , … , 𝑔66  , 𝑔67 ]

     To obtain the encoder matrix 𝐺, we calculate

                        𝑃=𝐵∙[𝑔0  , 𝑔1  , 𝑔2  , … , 𝑔58  , 𝑔59 ]
       where,

                B= 𝑔60  , 𝑔61  , 𝑔62  , 𝑔63  , 𝑔64  , 𝑔65  , 𝑔66  , 𝑔67  −1

       Finally, the generator matrix of the Hamming(68,60) code is

                      𝑮= 𝑰60 ; 𝑮60,8  ,

      where 𝑰60 is the 60×60 identity matrix, and 𝑮60,8 = 𝑷𝑇is a 60×8 matrix given in Table 177–1
      used to generate the 8 parity bits. In Table 177–1, the first row is 𝑮60,8(0) and the last row is
       𝑮60,8(59), and within each row the MSB is on the left.



                                                               IEEE P802.3dj Task Force, May 2024                                                   9/109/

## Page 10

Thank you
