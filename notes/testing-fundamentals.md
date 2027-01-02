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

## Test levels

| Level | What is tested | My shop example |
| --- | --- | --- |
| Unit | One small piece of code | Test the function that calculates the cart total|
| Integration | Two or more parts working together | Add a product to the cart, go to checkout, and check that the total is the same as in the cart|
| System | The whole product, from start to end | Test the full flow from login to order placement|
| Acceptance (UAT) | Is it right for the business? Checked by the client or users | The end user places a test order and confirms that checkout works the way they asked|

## Test types

| Type | What it checks | Shop example |
| --- | --- | --- |
| Functional | Does it do the right thing? | Search for a product with the search box and check that the right products appear |
| Performance | Is it fast, also with many users? | The Confirm button on checkout responds quickly when many people use the website |
| Usability | Is it easy to use? | A new user can find the search box easily |
| Security | Is the data safe? | The account is locked after 3 failed login attempts |

- Black-box testing: It is also called functional testing/behavioral testing.It is verifying functionality against requirement specification(testing without looking at the code).
- White-box testing: It is also called unit testing/structural testing/glass box testing/transparent testing/open-box testing. It is testing with the code and its paths.

## Verification and validation

- Verification: are we building it right? For example, reviewing the BRD and the design.
- Validation: did we build the right thing? For example, testing the real website.