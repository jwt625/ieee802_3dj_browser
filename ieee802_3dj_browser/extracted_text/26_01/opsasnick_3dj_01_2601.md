# Editorial Team Comment Resolution Background - Logic Topics

## Page 1

802.3dj D2.3
        Comment Resolution
              Logic Topics

                 Gary Nicholl (Cisco), Logic Track Lead Editor
                  Matt Brown (Qualcomm), 802.3dj Chief Editor
                Eugene Opsasnick (Broadcom), Logic Editor





January 2026                                                     IEEE P802.3dj Task Force                                                                1

## Page 2

Introduction


  ●  This slide package was assembled by the 802.3dj editorial team to provide
     background and detailed resolutions to aid in comment resolution.
  ●  Specifically, these slides are for the various logic-topic comments.





January 2026                                                     IEEE P802.3dj Task Force                                                                2

## Page 3

Hi_SER Calculation


                       Comments #3





January 2026                                                     IEEE P802.3dj Task Force                                                                3

## Page 4

Hi_SER Calculation - 1
 Comment #3

   .





January 2026                                                     IEEE P802.3dj Task Force                                                                4

## Page 5

Hi_SER Calculation - 2
 Comment #3



                                        Hi_ser        Hi_ser    AM    AM
                        Hi_ser window   threshold    window      interval   interval
   Port Speed          (codewords)    (symbols)     (ns)       (CWs)    (ns)

  50GbE              8192           6380         838860.8    1k       104857.6

  100GbE (1x100)      8192           5560         419430.4    4k       209715.2

  200GbE             8192           5560         209715.2    4k       104857.6

  400GbE             8192           5560         104857.6    8k       104857.6

  800GbE (per flow)     8192           5560         104857.6    8k       104857.6

   1.6TbE             8192           5560          26214.4    32k      104857.6




January 2026                                                     IEEE P802.3dj Task Force                                                                5

## Page 6

Hi_SER Calculation - 3
 Comment #3

 Editorial suggestion: No change

  ●  The draft is technically correct as written.
  ●  The hi_ser window (8192 codewords) and threshold (5560 symbols)
     are consistent with 100/200/400/800GbE standards.
  ●  The suggested remedy has no technical benefit.
       ○  The suggested remedy makes no change to the percentage of symbol errors to set hi_ser.
       ○  A wider window delays setting hi_ser and increases probability of false packet acceptance.
  ●  The potential implementation savings of the suggested remedy are
      insignificant and do not justify a change at this time in the process.
       ○   Implementations must have a counter to determine the expected AM spacing. This same
            counter can be used to indicate quarter AM periods.





January 2026                                                     IEEE P802.3dj Task Force                                                                6

## Page 7

Thank you





January 2026                                                     IEEE P802.3dj Task Force                                                                7
