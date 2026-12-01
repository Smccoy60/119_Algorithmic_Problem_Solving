# AL07: Greedy Claims and Memoization Evidence

Name: Sarah Imhoff
Partner(s): Mark VanDenBeckens
My contribution: Mark and I used paried programmign for both Tuesday and Thursday.  We switched roles about every 20 minutes while working on the programming and test assignments so that we both had time coding and reviewign/testing the work. 

## Run

```powershell
py -3.14 main.py
py -3.14 main.py --n 5
py -3.14 test_assignment.py
```

The --n option is used after enabling Thursday's stage.

## Work Notes

- Payment finding: With coin values [1, 4, 6] and a target of 8, the greedy method chose 6 + 1 + 1, which used 3 coins. The reference method found 4 + 4, which only used 2 coins. THis showed us that choosing the largest coin first does not always produce the fewest coins.
- Saved-answer finding: For Fibonacci 5, the memoized version returend the same answer of 5 while reusing answers that had already been clauclated.  It used 9 function calls, had 3 cache hits, and stored 6 distinct inputs. This showed us how memoization reduces repeated work, but it requires additional storage for the saved results.
- Pair question/decision: During paired programming, we discussed whether a greedy result of None meant tha tno exact payment was possible. Test [4, 6] with a target of 8 showed that greedy gets stuck after choosing 6, even though 4 + 4 is a valid solution. THis helped us decide that we needed the reference method to tell the difference between greedy getting stuck and no solution actually existing.

## Assistance

We used the supplied AL07 starter files, coin cases, validation and reference solver, investigation display, assignmetn directions, and class slides.

## Instructor Comments

### Quality Work

- Your counterexamples distinguish a greedy miss from an impossible payment.
- Your memoization comparison clearly shows saved calls and the storage tradeoff.

### Suggested Improvements

- Add a focused test showing that an already-cached zero is recognized as a cache hit.

### Resubmission Correction

After reviewing the feedback, I added a focused test to verify that an already-cached Fibonacci value of zero is recognized as a cache hit.

My original calculate_cached() function already handled this correctly, but I had not included a specific test to demonstrate that behavior. 

### Additional Testing

I created a cache containing the saved value {0: 0} and initialized the call and hit counters to zero.

I then called calculate_cached() with n = 0.

The test verified that: 

- The function returned the correct answer of 0.
- The function call counter increased to 1.
- The cache hit counter increated to 1.
- The original cached value remained unchanged.

After adding the test, I ran test_assignment.py and received the message "AL07 checks passed."

### What I Learned

This feedback helped me understand the different between checkign whether a dictionary contains a key and checking whether its value is true.

In Python, zero is considered false in a Boolean expression.  However, zero can still be a valid answer stored in a dictionary. 

Using "if n in cache" correctly checks whether the answer has already been saved, even when the saved value is zero.

I also learned that testing boundary cases helps demonstrate that an algorithm works correctly in situations that might otherwise be overlooked. 

This correction improved my test coverage without requiring changes to the original memoization algorithm. 
