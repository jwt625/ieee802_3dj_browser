# IEEE 802.3 COM Open Source update - March 2025

## Page 1

IEEE 802.3 COM Open Source
    update - March 2025
   Kent Lusted, IEEE 802.3dj COM Ad Hoc Chair, IEEE 802.3 COM Open
                   Source Ad Hoc Chair, Synopsys





                                                    IEEE P802.3dj Task Force, March 2025                                                   1

## Page 2

Review

• 12 December 2024: IEEE SA OSCom voted in favor of establishing
 IEEE 802.3 COM open source project (Tier 3)

• 23 January 2025: The IEEE 802.3 Working Group Chair established a
 Channel Operating Margin (COM) Open Source ad hoc
    • Appointed Kent Lusted as ad hoc Chair





                                                             IEEE P802.3dj Task Force, March 2025                                                   2

## Page 3

IEEE SA Open Source Repository

• Hosted by GitLab
    • https://opensource.ieee.org/
• Free IEEE web account to access
• Full suite of tools available to
 manage:
    • Access and responsibilities
    • Commit or merge requests
    • Forking, branching and merging
    • Issues and problems
    • Security


                                                             IEEE P802.3dj Task Force, March 2025                                                   3

## Page 4

Update – March 2025

• Established the COM code repository on Gitlab
    • Namespace: “802-COM” https://opensource.ieee.org/802-com/
          • Operating in “private” mode until the initial commit is completed & tested. (Only visible
           to project lead and maintainer)
          • After the checks are completed, then Open Source community manager approves and
          the project goes “public” (visible to all)
• Initial COM code commit to Gitlab
    • In progress: Rich Mellitz and Adam Gregory working with the repo tool
• Establishing IEEE 802.3 COM ad hoc website under IEEE 802.3
 Working Group
    • COM development activities will move here, once created
    • See: https://www.ieee802.org/3/ad_hoc/COM/index.html


                                                             IEEE P802.3dj Task Force, March 2025                                                   4

## Page 5

802-COM Main page                                                                                        Information





                                                           COM Source Code





                                                             IEEE P802.3dj Task Force, March 2025                                                   5

## Page 6

About





                                                             IEEE P802.3dj Task Force, March 2025                                                   6

## Page 7

README.md





                                                             IEEE P802.3dj Task Force, March 2025                                                   7

## Page 8

In Progress

• Documenting governance related processes
    • How Maintainers and Committers are determined, added, removed, and
     authorized
    • Who may contribute to the project
    • How merge requests are handled
    • How and when releases are evaluated or reviewed
    • Who decides when a release can be made
• Initial governance is the processes and dispositions from the IEEE
 P802.3dj COM Ad Hoc





                                                             IEEE P802.3dj Task Force, March 2025                                                   8

## Page 9

GOVERNANCE (1/2)





                                                             IEEE P802.3dj Task Force, March 2025                                                   9

## Page 10

GOVERNANCE (2/2)





                                                             IEEE P802.3dj Task Force, March 2025                                                  10

## Page 11

IEEE SA OSCom Tier 3 Volunteer Roles &
Responsibilities - Summary
• IEEE Open Source Project Lead – Kent Lusted (Adam Healey as alternate)
     • Responsible for the vitality, organization, development, evaluation, operation,
       security, and maintenance of an IEEE Open Source Project.
• Maintainer (Rich Mellitz , Kent Lusted)
     • Authority to commit (save changes) to the IEEE code and document repository
• Contributor
     • Any person who submits any material to an IEEE open-source Project
     • All Contributors to IEEE Open Source Projects shall submit an appropriate IEEE
      Contributor License Agreement
     • Every Contributor is required to obtain an IEEE account that requires agreeing to the
      IEEE Code of Ethics and the IEEE Code of Conduct
     • IEEE membership is not required to be a Contributor

                                                             IEEE P802.3dj Task Force, March 2025                                                  11

## Page 12

Contributor License Agreements (CLA)

• CLA and Terms of Use on GitLab CLAs are found in the IEEE SA OSCom
 “community” group at https://opensource.ieee.org/community/cla
     • BSD3 license https://opensource.ieee.org/community/cla/bsd3
           • IEEE Entity CLA for BSD-3 License
           • IEEE Individual CLA for BSD-3 License
           • IEEE Individual CLA for BSD-3 with Public Domain Appendix
• Completed License agreements go to: oscontrib@ieee.org
     • You will receive a CLA number from IEEE staff when your CLA has been accepted
     • List of signed CLAs: https://opensource.ieee.org/community/cla/signed

• Questions: Contact me or Joshua Gay (IEEE SA OSCom)


                                                             IEEE P802.3dj Task Force, March 2025                                                  12

## Page 13

Summary

• 802-COM created at https://opensource.ieee.org/802-com/
• Initial code commit in progress
    • “Private” repo moving to “Public” when checks are completed
• Contributors need a signed CLA
• IEEE 802.3 Working Group page created
    • See: https://www.ieee802.org/3/ad_hoc/COM/index.html
    • Email reflector in progress
• Stay tuned for more information





                                                             IEEE P802.3dj Task Force, March 2025                                                  13

## Page 14

Useful Links

• IEEE 802.3 COM Open Source ad hoc website
    • https://www.ieee802.org/3/ad_hoc/COM/index.html
• 802-COM Open Source project
    • https://opensource.ieee.org/802-com/
• IEEE P802.3dj COM ad hoc website
    • https://www.ieee802.org/3/dj/public/adhoc/COM/index.html
• IEEE P802.3dj COM beta releases
    • https://www.ieee802.org/3/dj/public/adhoc/COM/index.html
• IEEE P802.3dj formal COM releases
    • https://www.ieee802.org/3/dj/public/tools/index.html



                                                             IEEE P802.3dj Task Force, March 2025                                                  14

## Page 15

Backup





                                                             IEEE P802.3dj Task Force, March 2025                                                  15

## Page 16

Proposed Short-term COM Code Commit
Request Dispositions (WIP)
• Managed at the Task Force level via COM ad hoc for the short-term

• Proposed short-term disposition designations for COM code commit requests were
  leveraged from the IEEE SA Balloting and Comment Resolution Process Guidelines
     • https://standards.ieee.org/wp-content/uploads/import/governance/revcom/guidelines.pdf
• Disposition Designations:
     • Accepted: The group agreed exactly with the commit request and change proposed by the
       submitter.
     • Revised: The group agrees with the commit request (at least in part) and implements a change
       that is not exactly what the submitter proposed.
     • Rejected: The group does not agree to make the change, or cannot come to a consensus to make
      changes necessary to address the commit request
     • Deferred: The group is unable to review or implement the commit request within the specified
       timeline for the next release
     • Incomplete: The commit request is missing details.



                                                              IEEE P802.3dj Task Force, April 2024                                                  16

## Page 17

Proposed Short-term COM Code Change
Management Guidelines (WIP)
• Managed at the Task Force level via COM ad hoc for the short-term

• Steps
     1.  Requests for changes to the COM code are sent to Kent and Rich as a “Commit Request”
            •  Brief title, submitter, description of desired change, suggested remedy
     2.  Commit Requests are assigned a number associated with the COM version
            •  For tracking purposes
     3.  Commit Requests are introduced in the COM ad hoc
            •  Details are discussed, if time allows
            •  Specific code changes are provided to participants by website or reflector (TBD)
     4.   Participants review the Commit Request(s) offline between the COM ad hoc meetings
            • Use of the 3dj electrical track reflector is encouraged for discussion and debate on Commit Requests
     5.  A straw poll on a Commit Request is taken at a future COM ad hoc meeting to gauge
        support
            •   If there was support, then a Commit Request becomes part of the next formal COM code release


                                                             IEEE P802.3dj Task Force, March 2025                                                  17
