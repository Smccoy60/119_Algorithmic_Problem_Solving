# Ungraded Part 1 Practice - Student Task Guide

Practice completing and checking algorithms inside an application whose data and
output are already supplied. Work individually; use course demos, references and
AI help as needed. Predict small expected results before checking the code.

Begin this practice in lab and complete unfinished work as homework, following
the instructor's preparation schedule. It remains **ungraded**, with no required
repository submission or written reflection.
The understanding checks below are for discussion or self-checking; you do not
need to write answers or create another README.

## Set Up Your Working Folder

Copy this entire folder, including sample_output, to a local practice location.
Open that folder in VS Code and select your course Python interpreter. Keep all
the Python files together; open the integrated terminal in this same folder.

| File | Your role |
| --- | --- |
| task_a_checkouts.py | Complete repeated_loans_scan and repeated_loans_set; keep main. |
| task_b_center_routes.py | Complete find_center_route and reconstruct_path; keep validation calls and main. |
| task_c_reading_rank.py | Repair rank_readings; keep the sorting key, input checks and main. |
| test_practice.py | Complete the English test checklists; select the task to check. |
| practice_data.py | Inspect CHECKOUTS, CENTER, READINGS, PROFILE and WEIGHTS; leave the fixtures unchanged. |
| practice_support.py, show_results.py, console_style.py | Supplied validation, presentation and colors; no implementation work required. |
| sample_output/ | Correct completed-output references, supplied as text and images. |

A and B contain unfinished functions that deliberately raise NotImplementedError.
C runs but has two logic defects. The tests also contain unfinished placeholders.
These are the places you will complete; an initial error does not mean you need
to rebuild the application or its supporting modules.

## Work and Test One Task at a Time

Start with A. Complete its functions, run its application, then add its assertions.
Replace each relevant NotImplementedError with your implementation or actual tests.
Keep the other tasks unfinished until you reach them.

At the top of test_practice.py, set TEST_TASK to "A", "B" or "C". This runs only
that task's checks. Use "ALL" after completing all three tasks and their tests.
The supplied empty-input example is complete, but it still needs your Task A
functions to work before it can pass.

| Task | Application command | Test selection |
| --- | --- | --- |
| A | py -3.14 task_a_checkouts.py | TEST_TASK = "A" |
| B | py -3.14 task_b_center_routes.py | TEST_TASK = "B" |
| C | py -3.14 task_c_reading_rank.py | TEST_TASK = "C" |

After setting the test selection, run:

```powershell
py -3.14 test_practice.py
```

Use your course interpreter if its command differs. Run tests without -O.
Write expected values from the stated rules rather than copying the program's
actual results into an assertion. A failing assertion can correctly reveal a bug.

## Task A - Which Checkouts Need Review?

**The problem:** An equipment desk's checkout log contains repeated entries.
Staff need each repeated loan ID listed once so they can investigate it.

**Your work:** In task_a_checkouts.py, implement both methods:

- repeated_loans_scan(records): compare loan IDs with IDs in earlier records.
- repeated_loans_set(records): use stored set membership.

Both return a new list of IDs, not printed messages or the original dictionaries.
Use the same reporting contract for two different approaches.

**Required behavior:** loan_id defines identity; item is a
display label. Report each repeated ID once, in the order its first repeat is
encountered. For example, A, B, B, A reports B, A. Choose how to organize the state
needed to produce that result.

Run the application and complete test_a_report in test_practice.py. Its comments
identify the required cases; keep test_a_empty as supplied.

**Finished when:** Both methods report **L20, L10, L30** from CHECKOUTS, each
once. Empty/all-unique inputs return an empty list; equal item names with different
IDs are distinct. Your A checks pass, and the input records remain unchanged.

**Understanding check:** What extra information do the sets store, and how does
that avoid repeatedly searching earlier records? No timings or counters required.

[Completed A output](sample_output/task_a.txt) / [image](sample_output/task_a.png)

## Task B - How Can a Visitor Reach the Studio?

**The problem:** A visitor needs a route through a community center. Some areas
may be closed, so a route must use only available connections and avoid closures.
We want the fewest connections under this map, which contains no walking times.

**Your work:** In task_b_center_routes.py, complete
find_center_route(graph, start, goal, blocked=()) and
reconstruct_path(parents, goal). The route finder returns an ordered list from
start to goal, or None if no permitted route exists. Reconstruction returns a new
start-to-goal list from a valid first-parent chain whose start has parent None;
it must leave the parent dictionary unchanged.

**Required behavior:** Use BFS and first-parent links. In CENTER, each key is an
area and its list names directly connected neighbors; follow that list order
when equally short routes exist. Return one connected route, not the visit order.
Closed areas cannot appear in it. Preserve the graph and blocked input.

The deque import, input validation and display are supplied. Choose the search
state and control flow needed to meet the contract, using your reconstruct_path
function for the returned route. Keep the validation call and supplied main.
Run the application and complete test_b_routes in the test file.

| Request | Expected result |
| --- | --- |
| Entry to Studio; all open | Entry -> Desk -> Passage -> Studio |
| Entry to Studio; Passage closed | Entry -> Gallery -> Hall -> Studio |
| Entry to Studio; Passage and Hall closed | None |
| Entry to disconnected Annex | None |
| Entry to Entry; open | ["Entry"] |
| Start or goal blocked | None |

**Finished when:** The application shows the two connected routes and the no-route
message, and your B checks pass. Both displayed routes have three connections;
the closure changes the route without necessarily making it longer.

**Understanding check:** Why does this find fewest connections, while being unable
to establish the fastest walking route?

[Completed B output](sample_output/task_b.txt) / [image](sample_output/task_b.png)

## Task C - Why Is the Reading Shortlist Wrong?

**The problem:** A reading tool should suggest resources matching a beginner's
Python interests. Its current output runs successfully but overlooks stronger
candidates and overstates some match scores.

**Your work:** In task_c_reading_rank.py, repair the two logic defects in
rank_readings(resources, profile, weights, k). Keep its existing result fields:
id, title, score, matched (sorted matching tags) and union_weight (the denominator).
k is the maximum number of returned suggestions.

**Intended behavior:** Every resource is eligible for the shortlist. Results are
ordered by descending score, with ascending ID for exact ties, and contain at
most k suggestions.

Treat tags as sets. Matched tags occur in both the resource and profile; union
tags occur in either. The score is matching-tag weight divided by complete
union-tag weight. PROFILE contains python and beginner; beginner weighs 2 and
unspecified tags weigh 1. A zero denominator gives score 0.

Compare the current output with these expectations, identify the causes in the
code and make your repairs. Keep ranking_key and the supplied checks. Complete
test_c_scores to verify both selection and numerical results.

| Check | Correct result |
| --- | --- |
| Top two | P10 then P40; both score 1.000 |
| P30 score | 3 / 4 = 0.750 |
| P20 score | 1 / 3, displayed as 0.333 |
| All-candidate order | P10, P40, P30, P20 |

**Finished when:** These results and your C checks pass, including the reversed-input
tie check and k=0. Preserve the resources, profile, weights and supplied missing/None
handling; no new validation framework or interface is required.

**Understanding check:** Why does a strong tag match not prove that a resource is
accurate, well taught or effective for a particular learner?

[Completed C output](sample_output/task_c.txt) / [image](sample_output/task_c.png)

## Finish the Rehearsal

Set TEST_TASK to "ALL" and run test_practice.py after completing all three tasks.
All four test functions should now contain real checks and finish without errors.
Sample outputs show completed behavior; terminal colors need not match exactly.

## Lab and Homework Plan

This is lab **and** homework. Plan roughly **120-170 minutes total**, including
implementation, debugging and focused tests; the estimate is unpiloted.

| Work | Planning time |
| --- | ---: |
| A: two duplicate methods and local checks | 35-45 minutes |
| B: BFS, reconstruction and local checks | 40-60 minutes |
| C: diagnose/repair ranking and local checks | 30-45 minutes |
| Final combined checks and questions | 15-20 minutes |

Begin after any AL09 recovery in lab. Continue unfinished tasks as homework and
bring questions to the next preparation session. Use additional supported lab
time when available; follow the instructor's posted completion guidance.

The practice now includes both duplicate algorithms and path reconstruction,
matching those coding responsibilities in the final. The final still has a broader
boundary/testing checklist and its own instructions. No additional practice report
or submission is required.


## Practice Final Comletion Notes

I completed all three pactice tasks and their focused tests. After testing each task sepearately, I changed TEST_TASK to "ALL" and confirmed that all practice checks passed together.

### Task A - Repeated Checkout IDs

For Task A, I implemented two different ways to identify repeated checkout IDs.

The direct comparison method compares each checkout with earlier records to determine whether the loan ID has already appeared. 

The set-supported method uses a set named seen to remember loan IDs that have already been encountered. I also used another set to keep track of repeated IDs that had already been reported.

Both methods return: 
L20, L10, L30

The results are reported in the order that each ID is first discovered to be a repeat.

I tested empty input, the expected repeated IDs, repeated IDs that occur more than twice, records with he same item name but different loan IDs, all-unique records, and preservation of teh original data.

#### What I Learned from Task A

This task helped me understand why a set is useful when I need to answer the question, "Have I seen this value before?"

The direct comparision method may ned to repeatedly search earlier records. A set allows membership to be checked directly.

I also learned that the set and list have different purposes. The sets help track membership, while the result list preserves the required reporting order.

### Task B - BFS and Route Reconstruction

For Task B, I implemented breadth-first search to find a permitted route through the community center graph.

When all rooms are available, the route is: Entry -- Desk -- Passage -- Studio

When Passage is blocked, the alternate route is: Entry -- Gallery -- Hall -- Studio

When Passage and Hall are both blocked, no permitted route is available.

The BFS algorithm uses a deque as a queue. New nodes are added to the back of the queue and processed from the front.

I used a parents dictionary to remember how each node was first reached.  The reconstruct_path() function begins with the goal, follows the parent relationships backward to the starting node, and then reverses the result to create the start-to-goal route.

I tested the normal route, the alternate blocked route, an unreachable route, a start that is also the goal, a blocked start, path reconstruction, unchanged parent data, and preservation of the original graph. 

#### What I Learned from Task B

This task helped me understand that BFS is useful for finding a fewest connection route in an unweighted graph.

The graph represents connections, not physical distance or walking time. Therefore, the route found by BFS has the fewest graph connections rather than necessarily representing the shortest real world distance. 

I also learned that the parents dictionary is useful for both tracking discovered nodes and reconstructing the final route.

### Task C - Weighted Reading Ranking

For Task C, I repaired two problems in the supplied ranking algorithm.

The first problem was that the program only scored the first k resources before ranking them. I chantged teh algorithm so all resources are scored and sorted befoer the best k results are returned.

The second problem was in teh weighted similarity denominator. The denominator needs teh total weight of the union of teh resource tags and profile tags, rather than only the profile tags.

For P30, the matchign tags are python and beginner.

Their matching weight is: 
python = 1
beginner = 2
total matching weight = 3

The union also contains tools: 
pyton = 1
beginner = 2
tools = 1
total union weight = 4

Therefore: 3/4  = 0.75

After the corrections, P10 and P40 both receive a score of 1.000, P30 recieve 0.750, and P20 recieves approximately 0.333.

P10 and P40 have identical scores.  The ranking uses ascending ID as teh tie breakign rule, so P10 appears before P40 even if the input order is reversed.

I tested the top two results, P30's score independently, exact ties, reversed source order, K=0 and preservation of the original resources, profile, and weights.

#### What I Learned from Task C

This task helped me understand that limiting results shoudl normally happen after all candidates have been evaluated and ranked.

I also learned hwo weighted Jaccard-style similarity compares the weight of matching ffatures with the weight of all freatures in teh union.

The tie breaking test showed me why an explicit secondary sorting rule is important. The output shoudl be determined by the algorithm, not accidentally by the original input order. 

## Testing

I first tested Tasks A, B, and C separately.

After each task passed independently, I changed: 

TEST_TASK = "ALL"

I ran: 

test_practice.py

The final result was: 

Selected practice checks passed: ALL

This confirmed that all three completed tasks and their tests work together.

## Final Exam Review Takeaways

The main concepts I practiced were:

- Lists preserve order.
- Sets are useful for fast membershipt checking and removing duplicate values.
- A deque can be used as a FIFO queue for breadth-first search.
- BFS finds a fewest edge path in an unweighted graph.
- A parents dictionary can reconstruct a path after BFS.
- Blocked nodes must not be added to a permitted route
- Set interesection finds shared values.
- Set union contains values appearing in either set.
- Weighted similarity can give some matching features more importance than others.
- Ranking should evaluate all candidates before applying the result limit.
- A sorting key can include a secondary value for deterministic tie breaking
- Tests should check results, edge cases, ordering rules, and whether functions accidentally modify their inputs
- Testing individuals pieces first makes debugging easier before running the complete program. 