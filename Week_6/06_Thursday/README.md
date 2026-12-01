# AL08: Workshop Access — Traversal and Restricted Routes

Name: Sarah Imhoff
Partner(s): Aiden Canon & Ty Kobbervig
My contribution: I reviewed and validated the workshop model, tested and repaired an intentionally broken connection, implemented BFS and DFS traversals, added parent tracking and shortest-hop route reconstruction, and tested blocked-node restrictions including my assigned Case B.

## Run

py -3.14 main.py
py -3.14 test_assignment.py

Final settings: STAGE = 3 and TEST_STAGE = 3

## Work Notes

- Model: The rooms are nodes and the direct passages between rooms are edges. Direction matters because the workshop model uses two-way connections, so each connection needs to work in both directions. The model does not represent the distance or travel time between rooms.
- Monday check: I made a copy of the workshop graph and removed the connection from Reception back to Entrance. The validator detected the missing reciprocal connection. I repaired it by adding Entrance back to Reception's neighbor list and confirmed that the model passed validation.
- Traversal: I implemented breadth-first search (BFS) using a deque and depth-first search (DFS) using a stack. BFS processes rooms in the order they are discovered, while DFS follows one path deeper before returning to other pending rooms. Both traversals reached all connected rooms from Entrance but did not reach the disconnected Annex. Both examined 26 adjacency entries. I also added focused tests to verify teh expected traversal order, prevent repeated processing, confirm the adjacency count, and make sure the original graph was not changed. 
- Personal restriction: My assigned case was Case B, which blocks Office and Packing. The unrestricted shortest-hop route from Entreance to Loading was enrance -> Receiption -> Office -> Loading, which has 3 hops. With both Office and Parking blocked, no permitted route to Loading remains because Office and Packign are teh two rooms with direct connections to Loading.  I verified that the route function returend no path for Case B. I also tested Cases A and C for additional verification. Case A blocks Office and produces the alternate 6-hop route.  Case C blocks Packing, but the original 3-hop route through Office remains. Collaboration: I worked individually on the assignment. 


## Assistance

I used the supplied network_data.py graph, validation helpers in network_support.py, starter code, assignment instructions, and lecture materials while completing the assignment. I also used AI to help explain the requirements and algorithms, troubleshoot errors, help develop the shortest-hop and blocked-node tests.  I entered and reviewed the code myself, ran both test_assignments.py and main.py after each stage to verify the results. The final runs completed successfully with STAGE = 3 and TEST_STAGE = 3. 

## Instructor Comments

### Quality Work

- Your Case B explanation correctly identifies why blocking Office and Packing leaves no route to Loading.
- Your route checks cover the baseline and all three restriction cases while preserving the original graph.

### Suggested Improvements

- Move the BFS snapshot call outside the neighbor loop so each processed room produces one snapshot after all its neighbors are handled.
- Test the snapshot contents and an isolated room to confirm that every visited room produces exactly one snapshot.


### Resubmission Corrections

After reviewing the feedback, I corrected the placement of the BFS snapshot in main.py.

Previously, record_step() was called inside teh neighbor loop. This caused a snapshot to be recorded each time a neighbor was examined instead of once for each room that was processed.

I moved record_step() outside teh neighbor loop so that BFS now creates one snapshot after all neighbors of the current room have been handled.

### Additional Testing

I added focused tests for the BFS snapshots.

THe new tests verify that:

* The number of snapshots equals the number of rooms visited by BFS.
* After processing A, the pending queue contains B and C.
* After processing B, only C remains in the queue.
* After processing C, the queue is empty.
* An isolated room with no neighbors still produces exactly one snapshot.
* The isolated room examines zero adjacency entries.

After making these changes, I ran test_assignments.py and received the message "AL08 Checks passed."

### What I Learned

This feedback helped me understand that the placement of a statement inside or outside a loop can change how often an operation occurs.

The neighbor loop is responsible for examining all of the current room's connections. A BFS snapshot, however, should represent the state after the entire room has been processed.

I also learned why testing an isolated node is useful. An isolated room has no neighbors, so the neighbor loop never runs. Recording the snapshot after that loop ensures the isolated room still receives one snapshot.

These corrections improved the teaching trace without changing the BFS traversal order or the shortest-route algorithm.