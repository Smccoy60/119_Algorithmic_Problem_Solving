# AL08: Workshop Access — Traversal and Restricted Routes

Name: Sarah Imhoff
Partner(s): None
My contribution: I reviewed the workshop model, tested an intentionally broken connection, and repaired the connection after confirming that the validator detected the problem. 
Issued personal case: A

## Run

```powershell
py -3.14 main.py
py -3.14 test_assignment.py
```

Final settings: STAGE = 3 and TEST_STAGE = 3 if using the starter switches.

## Work Notes

- Model: The rooms are nodes and the direct passages between rooms are edges. Direction matters because the workshop model uses two-way connections, so each connection needs to work in both directions. The model does not represent the distance or travel time between rooms.
- Monday check: I made a copy of the workshop graph and removed the connection from Reception back to Entrance. The validator detected the missing reciprocal connection. I repaired it by adding Entrance back to Reception's neighbor list and confirmed that the model passed validation.
- Traversal: [one useful queue/stack observation and why cycling stops]
- Personal restriction: [blocked room(s), expected/actual route or no route, and why]
- Collaboration: I worked individually on Monday and used AI to help verify that my changes met the assignment requirements.


## Assistance

I used the supplied network_data.py graph and the validation helpers in network_support.py to complete and test the Monday model-checking requirements. I entered the code, ran both test_assignments.py and main.py to verify that the checks passed. 

## Instructor Comments

[Reserved for instructor feedback.]
