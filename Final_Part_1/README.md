# Final Part 1 - Applied Algorithm Solutions

Name: Sarah Imhoff

## Run

```powershell
python task_a_badge_scans.py
python task_b_service_routes.py
python task_c_support_ranking.py
python test_part_1.py
```

## Work Notes

- A - Comparison: The direct comparison method may need to compare each badge with many earlier records, so the amount of work can grow quickly as the input get larger. The set-supported method uses set membership to check previously seen IDs more efficiently, but it uses additional memory to store the seen and reported badge IDs.

- B - Route: BFS finds a route with the fewest connections between the start and goal while avoiding blocked areas. The graph only represents connections between locations, so the shortest route by number of connections may not be the shortest by travel time or distance.

- C - Repair: I corrected the ranking so it scores every resource before selecting the top k results. I also changed the denominator to use the weighted union of teh profile and resource tags. As an independent check, H04 has a numerator of 3 for urgent and a union weight of 5 for account, urgent, and device, giving a score of 3 / 5 = 0.600.

- C - Limit: A high ranking score only shows how strongly a resource's tags match the requested tags under this scoring rule. It does not prove that the resource is high quality, that the information is correct, or that it will successfully resolve the user's support issue.

- Debugging/testing: I found that the original ranking only considered the first k resources instead of ranking the full catalog. I corrected it to score all resources before selecting the top results, then used independent test cases and ran TEST_TASK = "ALL" to verify Tasks A, B, and C together.

## Assistance

I used the supplied starter files, practice concepts, and output reference. I used AI to help develop the independent test cases. I entered and reviewed the code myself, ran each task independently, tested valid and boundary cases, and ran the complete test suite with TEST_TASK = "ALL" to verify the finished results.

## Instructor Comments

### Quality Work

- Your two badge-scan methods produce the required report while preserving first-repeat order.
- Your BFS implementation returns permitted fewest-connection routes, including the reroute and no-route cases.
- Your ranking repair considers all resources, uses the weighted tag union, and applies the required tie ordering.

### Suggested Improvements

- No required corrections identified for this assessment.
