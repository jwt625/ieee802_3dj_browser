# Improving SNDR to allow TP1a HH channels passing conditions

## Page 1

Improving SNDR to allow TP1a HH
channels passing conditions



 Abstract: SNDR in P802.3dj has undergone minor revisions to Psignal in an effort to make it
 more resilient in high loss channel conditions commonly found at TP1a (HH) loss conditions.
 While improving SNDR to make it truly “loss independent” is beyond the scope of this
 contribution, some steps to improve SNDR margin for TP1a are badly needed.  This
 contribution will review some efforts made regarding this goal.

 Comments: I-275, I-181




John.Calvin@keysight.com Employed and affiliated with Keysight Technologies

                                                                   Improving SNDR to allow TP1a HH channels passing conditions V1.0                                                 1

## Page 2

SNDR

• As was outlined in:
 DECEMBER 2025 224G
 PLUGFEST REPORT : Pg 22
  indicates TP4 SNDR results
 are failing SNDR at high rates.

• Testing with large switch
  configurations suggest table
 179-9 (SNDR limits) are very
  challenging to achieve
  particularly at Preset-1.

• This presentation will make a
 couple observations and
 recommend a D3.0 spec
  modification.





                                                                      Improving SNDR to allow TP1a HH channels passing conditions                                                   3

## Page 3

SNDR





                                                                   Improving SNDR to allow TP1a HH channels passing conditions                                                   4

## Page 4

SNDR




Np = 400UI
Sigma-n                 1.86mV
Sigma-e                1.9102mV
Psignal                119.98mV
SNDR                   33.05dB




Np = 500UI
Sigma-n                 1.86mV
Sigma-e               1.79378mV
Psignal               119.837mV
SNDR                  33.317dB




Np = 600UI
Sigma-n                 1.86mV
Sigma-e               1.79035mV
Psignal               119.837mV
SNDR                  33.325dB




Np = 700UI
Sigma-n                 1.86mV
Sigma-e               1.69885mV
Psignal               119.839mV
SNDR                   33.54dB



                                                                   Improving SNDR to allow TP1a HH channels passing conditions                                                   5

## Page 5

SNDR





                                                                   Improving SNDR to allow TP1a HH channels passing conditions                                                   6

## Page 6

SNDR





                                                                   Improving SNDR to allow TP1a HH channels passing conditions                                                   7

## Page 7

SNDR


                                                  3.76470ns = 400UI = 74.5cm
• Current Np limits
  the pulse
 response to
 400UI per clause
  179.9.4.2.1
  Linear fit to the
 measured
 waveform





                                                                       Improving SNDR to allow TP1a HH channels passing conditions                                                   8

## Page 8

SNDR


                                                   6.5882ns = 700UI = 130cm
• Extending Np                                       This region is presently
                                                    excluded from the LFPR and  limits to 700UI
                                                                        is particularly responsible for (PCIe uses 600UI
                                                 Sigma-e being high in the           Incident  for this reason)
                                                   presence of triple round-trip
 improves the                                                                  3x transit                                                             reflected signals.
 Sigma-e result by                                                                                 reflection
 ~.5dB by picking
 up deep field
  pulse aberrations
 caused by
  reflections.





                                                                        Improving SNDR to allow TP1a HH channels passing conditions                                                   9

## Page 9

SNDR – Relax limits (Particularly at TP1a)
Supporting proposed adjustments to SNDR outlined in “TX SNDR and Rpeak limits for CR and C2M: Alexander Rysin and Piers Dawe, NVIDIA”
SNDR has not achieved true channel loss resilience. The Psignal method improves matters, but it is still
impacted by high loss (HH) profiles and particularly reflections.





                                                                   Improving SNDR to allow TP1a HH channels passing conditions                                                  10

## Page 10

SNDR Conclusion

• SNDR for TP1a high loss channel switch configurations (HH) has little to no margin in most
 cases and are under margin in many high loss situations.

• The simplest fix is to modify Np allowance (pg 425) to 700UI’s (up from 400) to permit
  better tracking of round trip reflections off of the MTF assemblies keeping Sigma-e as clean
 as possible.




• High Sigma-e is correlated to high EOJ. The PCIe SNDRTX method does a good job of
  mitigating this sensitivity on an even test pattern, and has not been determined useful (yet)
 on a PRBS13Q pattern. <updated: No observable effect on an odd length pattern>

• No effort is taken to improving Sigma-n as this is considered to be at the limit of present
 measurement technology, and will improve soon with higher ENOB instrumentation.

• Reconciling relaxed SNDR values –vs- COM could be justified in that COM does not see the
 same reflections that physical test systems are observing, and these impacts on Sigma-e


                                                                   Improving SNDR to allow TP1a HH channels passing conditions                                                  11

## Page 11

SNDR: Remedial Steps




1.  Permit wider Np ( 400) windowing to 700UI’s to accommodate MTF and Transmission
    path reflections.  (note this offered ~.5dB of improvement)

2.  Relax the limits on table 179-9 (SNDR limits) to offer high loss channel configurations
   some room to pass the 33.5dB spec. (reduce limit to 32dB, and correspondingly lower the
    other preset limits as well)





                                                                   Improving SNDR to allow TP1a HH channels passing conditions                                                  12

## Page 12

Backup

  SNRISI
• Regardless of the outcome of
 SNDR, this channel still comes
 up short on the SNRISI
  evaluation with a 23.56dB
  result. TP1a requires no less
 than 26dB of SNRISI and it
 should be noted this
  operations leverages Np as
  well. Increasing Np (if we
  continue to share Np between
 SNDR and SNRISI) will make
 SNRISI worse.





                                                                        Improving SNDR to allow TP1a HH channels passing conditions                                                  13
