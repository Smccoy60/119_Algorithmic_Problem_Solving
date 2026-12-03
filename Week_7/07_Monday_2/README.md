# AL09: Explainable Resource Ranking and Integrity

Name: Sarah Imhoff
Partner(s): None
My contribution: I completed the Stage 1 similarity functions and tests, the Stage 2 weighted scoring and ranking functions and tests, and the Stage 3 metadata fingerprint and controlled-change tests.

## Run

```powershell
py -3.14 main.py
py -3.14 test_assignment.py
```

The final application runs Stage 3 and includes the completed work from all three stages of the assignment.

## Work Notes

- Representation: Resource tags represent the topics associated with each learning resource, while the profile represents the topics being reviewed. This representation does not measure the quality of a resource or include all details about its contents.

- Scoring/ranking: I first used sets to count distinct shared tags and calculate Jaccard similarity. For ["queues", "collections"] and ["queues", "stacks"], the shared count is 1 and the union count is 3. Therefore, the Jaccard score is 1 / 3, or approximately 0.333.  

With equal weights, LR002 and LR003 both score `0.333`. The ascending-ID tie rule places LR002 before LR003. When queues is given a weight 4, LR003 has a matched weight of 4 and a union weight of 6, giving it a score of `4 / 6`, or approximately `0.667`. This changes the top two recommendations from LR013 and LR002 to LR013 and LR003. 

- Limits/integrity: Missing tags and tags=None are treated as empty sets. Empty unions and unions whose total weight is zero receive a score of 0.0 to avoid division by zero. I also tested k=0, an empty catalog, a limit larger than the catalog, repeated tags, preservation of the original inputs and independence of the returned result records.

For the State 3 missing-tag experiment, I removed teh represented topic tags from LR013 in a copy of the catalog. THe equal-weight recommendations changed from LR013 and LR002 to LR002 and LR003. The resource itself did not change, but is represented topics changed. This demonstrates that the recommendations depend on the accuracy and completeness of teh local metadata.

For the title-only experiment, I changed only the title of LR013 in a separate copy of the original catalog. The recommendation IDs, order, and scores remained unchanged because the scoring algorithm uses the tags rather than the title. However, the metadata fingerprint changed because the title is included in the declared metadata snapshot.

- Metadata fingerprint: I used the supplied canonical_bytes() function to create a consistent representation of teh selected metadata and used hashlib.sha256() to calculate its hexadecimal fingerprint. THe selected metadata includes each resource's ID, title, URL, and unique sorted tags. The records are ordered by ID before serialization.

Reversing the catalog order and teh order of the tags did not change the fingerprint because canonical_bytes() normalizes those ordering differences. Changing a title did change the fingerprint because the title is part of the selected metadata.

The fingerprint can reveal whether the selected lcoal metadata changed relative to another snapshot. It does not veify the contents or authenticity of the linked web pages, prove that the tags are accurate, or measure the quality of the recommendations.

- Learning/debugging: I learned that converting the inputs to sets prevents repeated tags from being counted more than once. I also added an empty-union check before division and verified that the functions do not modify their original inputs. 

I also learned how weighting can change ranking results even when the underlying resource tags remain the same. An explicit tie-breaking rule is necessary so that a tied ranking does not depend on teh original catalog order.

While testing Stage 2, I corrected an empty-union test so that both collections were actually empty. During Stage 3, I learned the difference between a meaningful metadata change and a harmless ordering change. All selected Stage 3 checks passed after completing the controlled-change and fingerprint tests.

- Collaboration: I worked independently.  I used the supplied program output and test scaffold to verify the expected scores, ranking order, cutoff tie, weighted preference change, metadata-change experiments, and boundary cases.


## Assistance

I used the supplied app_runner.py, resource_data.py, resource_display.py and resource_support.py modules for the catalog data, validation, missing-tag policy, canonical serialization, controlled experiments, and console output. I used AI to help interpret the Stage 1, Stage 2 and Stage 3 instructions, and help develop the boundary tests.  I reviewed the code, entered it myself, compared the displayed results with the hand calculated expectations, corrected a test whose inputs did not represent an empty union and ran test_assignment.py to verify that all selected Stage 3 checks passed. 

## Instructor Comments

### Quality Work

- Your weighted example explains why LR003 moves ahead of LR002, and the explicit ID tie-break keeps equal-weight results independent of catalog order.
- Your separate metadata experiments show that changed tags alter recommendations, while a title edit changes the fingerprint without changing the ranking.
- You clearly explain that the fingerprint covers selected local metadata, not source authenticity or recommendation quality.

### Suggested Improvements

- No improvements identified for the assigned scope.
