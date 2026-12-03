## Example A

1. Give the returned list in its actual order
    - Answer - "A05", "B09", "C12"
        - Why is it this way?  The first asks if it is already seen, If the answer is "NO", the action is to add to seen
        Once it is already seen, the value changes to "Yes" and then it is added to repeats.  So, the first repeat order is A05 - B09 - C12

2. Explain the different roles of seen and reported, and why A05's third occence does not add another entry.
    - Answer - seen keeps track of item IDs that have already occured. reported keeps track of repeated IDs that have already been added to the result. A05's third occurrence is alrady in both sets, so it is not added to the result again. 
        - Think of it like this: seen asks for: have I encountered this ID before?
        Reported asks: Have I already reported this ID as a duplicate?
        After the second A05: 
        seen - C12, A05, B09
        reported - A05
        repeats - A05
        When A05 occurs a third time:
            -if item in seen:  EQUALS Yes
            -then if item not in repored: EQUAL FALSE
        This is why A05 appears only once in the result.

3. Compared with repeatedly checking earlier input entries, explain one work advantage of stored membership as the input grows.
    - Answer Using a set lets the algorithm quickly check whether an item has alrady been seen. Repeatedly scanning earlier entries requires more comparisons as the input grows.

4. Identify the additional storage cost of this approach.
    - The faster membership checks require additional membory because the algorithm stores item IDs in the seen and reported sets in addition to the result list
        - In Big-O language, that additional storage can grow with the number of district IDs, so we describe it as: O(n)

## Example B

1. What is the forward route? 
    - Answer - Lobby - Office - Courtyard - Lab - This follows the permitted connections in the supplied graph while avoiding Studio.
        The call is workshop_parents(WORKSHOP, "Lobby", "Lab", ["Studio])
        Normally, one possible connection is: Lobby - Studio - Lab
        BUT studio is blocked, so BFS has to use the other side:
        Lobby - Office - Courtyard - Lab

2. Explain how the parent-map membership check prevents repeated discovery through two-way connections.
    - The parents dictionary contains every area that has already been discovered. Before adding a neighbor to the queue, BFS checks whether the neighbor is already in parents. This prevents two way connections from repeatedly adding previously discovered areas to the queue. 
        Remember that connections works both ways: For example Lobby = Office
        BFS begins with: Parents = {"lobby": none}. 
        When BFS processes Lobby, it discovers Office and records: parents["office"] = "lobby"
        Later, when it processes Office, one of Office's neighbors is Lobby. 
        But this check: if neighbor not in parents: asks Have I already discovered Lobby? 
        The answer is Yes, it's already in parents so BFS does not put Lobby into the queue again.
    
3. Does this route establish the fastest trip? Explain using what the graph represents.
    - Answer: No, BFS find a route with the fewest connections in this unweighted graph, but the graph does not contain travel times or distances. Therefore, the result does not prove that it is the fastest trip.
        The graph only represents connections between areas. It doesn't contain walking distance, travel time, hallway length, etc. BFS can find a route with the fewest connections but we can't conclude it is the fastest route.
    
## Example C

1. For R40, give the matched weight, union weight and score using STUDY_WEIGHTS.
    - Answer: R40: matched weight = 3, union weight = 4, score = 0.75
        Calculate R40:  R40 contains ["loops", "practice", "files"]
                        The learner's profile is: ["loops", "practice"]
        Step A: Find the shared tags
            The intersection is: loops, practice
            Now apply the weights: 
                loops = 1 becuase it isn't explicily weighted
                practice = 2
            So: Matched weight = 1 + 2 = 3
        Step B: Find the union
            The union contains: loops, practice, files
            Their weights are: 
                loops = 1
                practice = 2
                files = 1
            Therefore: union weight = 1 + 2 + 1 = 4
        Step C: Calculate the score
            The formula is: matched weight / union weight
            So: 3 / 4 = 0.75

2. Give the recommended two IDs, in order, with these weights.
    Answer: The top two are R40, R20
        Calculate all 4 to determine why
        R40
            Shared: loops, practice
            Matched weight = 3
            Union weight = 4
            Score = 3/4 = 0.75
        
        R10
            Shared: loops
            Matched Weight = 1
            Union Weight = loops + practice OR 1 + 2 = 3
            Score: 1 / 3 = 0.333

        R20
            Shared: practice
            Matched Weight = 2
            Untion Weight = loops + practice OR 1 + 2 = 3
            Score: 2 / 3 = 0.667
        
        R30
            Shared: loops, practice
            Matched Weight: 1 + 2 = 3
            Union Weight: 
                loops = 1
                practice = 2
                debugging = 1
                testing = 1
                TOTAL = 5
            Score = 3 / 5 = 0.60

3. Now use an empty weights dictionary so every tag weighs 1. Give the new top and explain how the tie rule determines the second place.
    Answer - R40, R10 -- R10, R20, and R30 each score .50 but R10 wins second place because the supplied tie-breaking rule uses asending ID.

            Calculate all 4 to determine why
        R40
            Shared: loops, practice
            Matched weight = 2
            Union weight = loops, practice, files OR 1 + 1 + 1 = 3
            Score = 2/3 = 0.667
        
        R10
            Shared: loops
            Matched Weight = 1
            Union Weight = loops + practice OR 1 + 1 = 2
            Score: 1 / 2 = 0.50

        R20
            Shared: practice
            Matched Weight = 1
            Untion Weight = loops + practice OR 1 + 1 = 2
            Score: 1 / 2 = 0.50
        
        R30
            Shared: loops, practice
            Matched Weight: 1 + 1 = 2
            Union Weight: 
                loops = 1
                practice = 1
                debugging = 1
                testing = 1
                TOTAL = 1
            Score = 2 / 4 = 0.50

4. Would the highest score prove a resource will help this learner? Identify one relevant things theese inputs do not capture.
    Answer - No, the highest score only shows the best match according to the supplied tags and weights. It does not prove that the resource will help the learner. For example, the inputs do not capture the resource's quality or whether its difficulty level is appropriate.
        The score only reflects the information represented by the supplied tags, learner profile, and weights. 
        A high score doesn't tell us whether the resource is actually:
            understandable to this learner
            accurate
            high quality
            engagine
            at the correct difficulty level
            or even effective at teaching the topic
