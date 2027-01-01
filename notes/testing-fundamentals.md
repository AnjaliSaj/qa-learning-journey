# Testing fundamentals

## SDLC and STLC

- SDLC (Software Development Life Cycle): procedure to develop software.Its a structured framework used by software organization to design,develop,and test high quality software.

- STLC (Software Testing Life Cycle): the testing process inside SDLC. It is a process to verify whether software quality meets the expectation or not.

## SDLC phases

1. Requirements: decide what is needed.Gathering and analyzing requirements.
2. Design: plan how it looks and works.High level design and low level design.
3. Build: developers write the code
4. Test: check that it works
5. Deploy: release it to real users
6. Maintain: fix problems and improve it

## STLC phases

| Phase | What happens | What I did at work |
| --- | --- | --- |
| 1. Requirement analysis | Read the requirements and ask questions | Analysed BRDs and Figma designs, and asked my questions to the developers and then to the client |
| 2. Test planning | Decide what to test, who, when and with which tools | My lead prepared the test plan |
| 3. Test case design | Write test scenarios, test cases and test data | Wrote scenarios first, then test cases for each module, with positive, negative and edge cases |
| 4. Environment setup | Get the test site, accounts and test data ready | The developers set up the environment and gave it to me for testing |
| 5. Test execution | Run the tests, report bugs, retest fixes | Ran test cases manually, tested APIs in Katalon, and reported defects in Azure DevOps and Jira |
| 6. Test closure | Check that testing is finished, write a summary | Kept the execution report, and discussed results, blockers and improvements with the project manager and lead |

## Retesting and regression testing

Example: the bug "expired coupon is accepted" is fixed.

- Retest: check that the expired coupon is now rejected.
- Regression test: check that a valid coupon is still accepted.

