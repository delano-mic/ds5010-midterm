# Midterm Project Report

## Reflection on the Coding Process

### What was easy?

The coding was familiar to me. Even missing some of the pythonic background, it was generally familiar enough that getting my ideas working wasn't too difficult. This was also the case with regards to pythons OO patterns. The only practical difference I encountered was minor related to accessor methods which, I actually preffered Pythons flexibility here desipite maybe being less safe.

### What was hard?

It took me a bit to land on an approach. I originally thought I'd take a linear algebra approach. But, I looked ahead to the issues I'd likely have enountered with that approach and decided to go with a more brute force approach which I am familiar with. I'll save the linear solutions until after I take that class ;)

### Did this assignment serve its purpose? Why or why not?

Yes, I think so. I think I was able to exhibit my ability to solve the problem with the given parameters.

---

## Optimization Algorithm Explanation (Non-Technical)

The appoach I took was a brute force approach that evaluated all possible blend combinations of given the resource constraints. For each blend combination, I calculated the efficiency given the selected strategy. If the combination was better than the current best, I updated the best combination. By looking at everything it ensured that I could find the best possible blend combination.

---

## Approach and Validation

### Why did you choose this approach?

I understood how to solve the problem with the approach. It was familiar to me from prior experience.

### How did you confirm that the results you were getting were good?

I used test data that simplified the possible results. i also used unit tests to verify the functionality of the code.

### How did you decide what a "good" result looked like?

Testing. I evaluated basic tests to ensure that the results being produced matched pen and paper math. I also evaluated the large scale results similarly.

---

## Self-Grade

### What grade do you think you should receive here?

A.

### Why?

I think I've exhibited my ability to solve the problem fully within the given parameters. The code is well structured and clean. It also works.

---

## Analysis Question

**Problem Context:**
Using the warehouse quantities and recipe ratios from the "For example" section in the assignment.

**Scenario:**
The Roaster's accountant (and warehouse manager) just sent an update. They have an additional $500 in their budget and they have a little more space than they realized to put a small quantity of extra beans. They're considering making one of the following purchases:

- 500 lbs of Rwanda
- 3000 lbs of Ethiopia
- 1200 lbs of Honduras

### Which purchase would you recommend using your Income-focused Strategy algorithm?

#### Default Data
The default data produces a total income of $381,000.00 with the following blend bill:

- Blend 1: 85 batches of 100.0 lbs. Income: $127500.00
- Blend 2: 0 batches of 100.0 lbs. Income: $0.00
- Blend 3: 195 batches of 100.0 lbs. Income: $253500.00

#### Rwanda Purchase of 500 lbs
This purchase can produce a total income of $404,200.00 with the following blend bill:

- Blend 1: 71 batches of 100.0 lbs. Income: $106500.00
- Blend 2: 0 batches of 100.0 lbs. Income: $0.00
- Blend 3: 229 batches of 100.0 lbs. Income: $297700.00

#### Ethiopia Purchase of 3000 lbs
This purchase can produce a total income of $398,200.00 with the following blend bill:

- Blend 1: 171 batches of 100.0 lbs. Income: $256500.00
- Blend 2: 0 batches of 100.0 lbs. Income: $0.00
- Blend 3: 109 batches of 100.0 lbs. Income: $141700.00

#### Honduras Purchase of 1200 lbs
This purchase can produce a total income of $381,000.00 with the following blend bill:

- Blend 1: 85 batches of 100.0 lbs. Income: $127500.00
- Blend 2: 0 batches of 100.0 lbs. Income: $0.00
- Blend 3: 195 batches of 100.0 lbs. Income: $253500.00

Purchasing Rwanda beans would yield the highest income.

### Why?

The Rwanda purchase would yield the highest income because it leads to the most profitable blend combination.