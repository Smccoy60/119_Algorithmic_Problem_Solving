# AL09: Explainable Resource Ranking and Integrity

Name: Sarah Imhoff
Partner(s): None
My contribution: I completed the Stage 1 shared-topic and Jaccard similarity functions and added focused tests for the required boudnary cases.

## Run

```powershell
py -3.14 main.py
py -3.14 test_assignment.py
```

## Work Notes

- Representation: Resource tags represent the topics associated with each learnign resource, while the profile represents the topics being reviewed. This representation does not measure the quality of a resource or include all details about its contents.

- Scoring/ranking: On Monday, i used sets to count distinct shared tags and calculate Jaccard similarity. For ["queues", "collections"] and ["queues", "stacks"], the shared count is 1 and teh union count is 3, so the Jaccard score is 1 / 3, or approximately 0.333.  Ranking, cutoff ties, and weighted preferences will be completed during Stage 2. 

- Limits/integrity: Missing tags and tags=None are treated as empty sets. Two empty collections receive a Jaccard score of 0.0 to avoid division by zero. The metadata integrity portion will be completed during Stage 3. 

- Learning/debugging: I learned that converting the inputs to sets prevents repeated tags from being counted more than once. I also added an empty-union check before dividing and verified that the functions do not modify their original inputs. 

- Collaboration: I worked independently.  I used teh supplied program output and test scaffold to verify the hand-calculated shared counts and Jaccard scores.


## Assistance

I used teh supplied app_runner.py, resource_data.py, resource_display.py and resource_support.py modules for the catalog data, missing-tag policy, and console output. I used AI to help interpret the Stage 1 instructions, and help delveop the boundary tests.  I reviewed the code, entered it myself, compared the displayed scoares with teh hand calculations, and ran test_assignment.py to confirm that all selected Stage 1 checks passed. 

## Instructor Comments

[Reserved for instructor feedback.]
