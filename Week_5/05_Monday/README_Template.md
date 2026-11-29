# AL06: Nested Data — Recursion and Iteration

Name: Sarah Imhoff
Chosen application: Fundraiser Tracker
My contribution: I completed the recursive and explicit-stack aggregation functions, tested both functions, and documented what I learned.

## Run

Keep these files together in the same folder:
* main.py
* test_assignment.py
* scenario_data.py
* record_support.py
* record_display.py
* console_style.py

Run the main program:

py -3.14 main.py

Run the assignment checks:

py -3.14 test_assignment.py

## Rule and Work Notes

The Fundraiser Tracker totals donations that have a status of received. Donations with a status of pledged are still valid records, but they are not included in the total because the money has not been received yet. The result is reported in whole dollars.

The recursive funtion follows the nested group structure. When it reaches an individual donation, it returns the amount if the status is received or returns zero if the donation does not qualify. When it reaches a group, it calls the same function for each item in that group and combines the returned amounts.

The iterative function applies the same rule but uses a list as an explicit stack. It starts with the main fundraiser record in the stack. The function removes one record at a time. If the record is a qualifying donation, its amount is added to the total. If the record is a group, its children are added to the stack as pending work. 

Both functions produced a total of 80 whole dollars for the supplied Fundraiser Tracker data.

The recursive version was clear because the code followed the nested structure of the fundraiser data. The explicit-stack version made the pending work easier to see because the list stored the records that still needed to be processed.  Recursion lets Python keep track of teh pending function calls, while the iterative version requires the program to manage that work directly.

I also tested included and excluded donations, zero amounts, empty groups, flat groups, deeper nested groups, equal amounts with different statuses, groups with no matching donations, invalid records, and preservation of the original data. Both functions passed the assignment checks.

## Assistance

I used the supplied AL06 starter files, scenario data, validation function, display functions, thinking guide, assignment directions, and Monday slides.

I used AI to help create focused assertions for both functions.  I reviewed the code, ran the main program, and ran the assignment checks.  I confirmed that both functions returned 80 while dollars and that the test program printed AL06 checks passed. 

## Instructor Comments

### Quality Work

- Both traversals correctly include received donations and exclude pledges.
- Your equal-amount, different-status test checks the selection rule independently.

### Suggested Improvements

- Add malformed-record tests for Boolean, fractional, and missing amounts in both traversals.
