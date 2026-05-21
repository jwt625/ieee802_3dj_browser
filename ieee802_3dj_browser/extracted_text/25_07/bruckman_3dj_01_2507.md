# Training status variable

## Page 1

training_status variable
In support of proposed response to comments #459 and #626
                Leon Bruckman, Nvidia

## Page 2

Comments

## Page 3

training_status variable in D2.0
• Defined in 178B.14.2.1 per-interface variables
• training_status
     • Enumerated variable that indicates the status of the ILT function. This variable
    may be assigned one of the following values: IN_PROGRESS, READY, OK, FAIL.
• This variable is used to set SIGNAL_OK in the PMD clauses (178, 179,
 180, 181, 182, 183)
     • An example from 178.4:
           • The SIGNAL_OK parameter of the PMD:IS_SIGNAL.indication primitive corresponds to
          the variable training_status of the inter-sublayer training function, as defined in
          178B.14.2.1. When SIGNAL_OK is either IN_PROGRESS or FAIL, the rx_symbol
          parameters of PMD:IS_UNITDATA_i.indication on all lanes are unspecified.
• D2.0 add also the following text to 116.3.3.3.1 Semantics of the service
  primitive:
     • The SIGNAL_OK parameter takes on one of four values: OK, FAIL, IN_PROGRESS,
      or READY. The values IN_PROGRESS and READY are defined only for Physical
     Layer implementations that use the ILT function defined in Annex 178B.

## Page 4



## Page 5

Proposed response
• Define a new variable in 178B.14.3.1 per-lane variables, to be used in
 the per-lane state diagrams instead of training_status.:
• lane_training_status
     • Enumerated variable that indicates the status of the per-lane ILT function. This
      variable may be assigned one of the following values: IN_PROGRESS, OK, FAIL
• Change the definition of training_status in 178B.14.2.1 per-interface
  variables, to:
     • This variable may be assigned one of the following values: IN_PROGRESS,
     READY, OK, FAIL. The value READY is assigned by the RTS update state diagram
      (Figure 178B-8) and other values are assigned according to the
      lane_training_status variables (see 178B.14.3.1):
           • IN_PROGRESS - if all the lane_training_status variables have the value IN_PROGRESS
         and local_rts has the value false
           • OK - if all the lane_training_status variables have the value OK.
           • FAIL - if any of the lane_training_status variables has the value FAIL

## Page 6

Unchanged
                                                                                                                                                            lane_training_status <= IN_PROGRESS





                                                                                         lane_training_status <= OK                                                            lane_training_status <= FAIL
