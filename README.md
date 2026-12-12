
# Campus Shuttle Crowd Ranker — Merge Sort

**CISC 121 Final Project | Fall 2026 | Queen's University**

## Chosen Problem

Campus shuttle stops experience different levels of crowding
throughout the day. Transportation staff must determine
which shuttle stops require additional transportation
services based on the number of passengers waiting.

The Campus Shuttle Crowd Ranker solves this problem by
sorting shuttle stops from the highest crowd count to the
lowest crowd count using Merge Sort.

The application provides an interactive visualization of
the sorting process, a final ranked table, and a
recommendation identifying where an additional shuttle
should be sent.

The application uses simulated and user-entered data rather
than real-time campus crowd measurements.

## Chosen Algorithm — Merge Sort

Merge Sort is a divide-and-conquer sorting algorithm that
divides a dataset into smaller groups, recursively sorts
each group, and merges the groups into a final ordered list.

Merge Sort was selected for this application because:

- It efficiently handles unsorted datasets.
- It has a predictable time complexity of O(n log n).
- It is stable, meaning that shuttle stops with equal
  crowd counts maintain their original relative order.
- Its splitting, comparison, and merging operations
  can be visually demonstrated.
- It can sort records containing both names and numerical
  crowd counts.

The algorithm sorts the shuttle stops in descending order
so that the stops with the highest crowd counts receive
the highest priority.

The sorting algorithm was implemented manually in Python.
No built-in sorting functions are used to perform the
application's sorting operations.

Python's built-in sorted() function is used only in an
automated test to independently verify the algorithm.

### Time and Space Complexity

| Complexity | Merge Sort |
|---|---|
| Best-case time | O(n log n) |
| Average-case time | O(n log n) |
| Worst-case time | O(n log n) |
| Auxiliary space | O(n) |
| Stable sorting | Yes |
| Requires sorted input | No |

These complexities describe the underlying Merge Sort
algorithm. Recording intermediate animation snapshots
introduces additional time and memory overhead.

### Preconditions and Assumptions

The application requires:

- At least one shuttle stop.
- A maximum of 20 shuttle stops.
- A non-empty name for every shuttle stop.
- Unique shuttle stop names, ignoring capitalization.
- Crowd counts that are non-negative integers.
- Crowd counts that do not exceed 10,000.
- One shuttle stop per line, using the format:
  Stop Name, Crowd Count.

The input dataset does not need to be sorted beforehand.

These requirements are checked through input validation
before the sorting algorithm is executed. Invalid input
produces a helpful error message.

The application assumes that the shuttle stop with the
highest crowd count should receive the next available
shuttle. Other factors, such as transportation schedules,
travel distances, and shuttle capacity, are outside the
scope of this simulation.

If multiple stops have the same highest crowd count,
the application preserves their original input order and
informs the user of the tie.

If every crowd count is zero, the application recommends
that no additional shuttle is needed.

---

## Demo

### 1. Successful Merge Sort

The original dataset is successfully sorted in descending
order, with Queen's Centre ranked first at 45 people.

The green bars indicate that the sorting algorithm has
finished, and the final ranking table displays the
shuttle stops in their correct order.

![Successful Merge Sort](screenshots/successful-sort.png)

*Figure 1: Successful sorting of the original dataset.*

### 2. Interactive Merge Sort Animation

The application records intermediate sorting operations
and displays them as an animated visualization.

In the example below, the algorithm compares West Campus,
with 62 people, against Kingston Hall, with 67 people,
during step 16 of the 22-step simulation.

The orange bars highlight the two records currently
being compared.

![Merge Sort Animation](screenshots/merge-animation.png)

*Figure 2: Visualization of a comparison during Merge Sort.*

### 3. Randomized Dataset

The Generate Random Data feature creates different crowd
counts for the shuttle stops.

In this example, the application correctly ranks the
randomly generated dataset, with Queen's Centre ranked
first at 72 people.

This demonstrates that the algorithm is not restricted
to the original example dataset.

![Randomized Dataset](screenshots/random-data.png)

*Figure 3: Successful sorting of randomly generated data.*

### 4. Input Validation

The application rejects invalid data before executing
the sorting algorithm.

In this example, a negative crowd count of -10 was
entered for Stauffer Library. The application correctly
displays an error explaining that crowd counts cannot
be negative.

![Input Validation](screenshots/invalid-input.png)

*Figure 4: Error handling for an invalid crowd count.*

### Visualization Colour Legend

| Colour | Meaning |
|---|---|
| Blue | Original or unhighlighted values |
| Purple | A group being split |
| Orange | Two crowd counts being compared |
| Green | A selected value or completed ranking |

The interface also displays a written description of
the current algorithm step to help users understand
the visualization.

---

## Problem Breakdown & Computational Thinking

### 1. Decomposition

The overall problem was divided into smaller,
manageable tasks:

1. Collect shuttle stop names and crowd counts.
2. Validate the user input.
3. Convert the input into a list of tuples.
4. Divide the dataset into smaller groups.
5. Recursively sort each group.
6. Compare and merge the sorted groups.
7. Record intermediate sorting operations.
8. Display an animated visualization.
9. Display the final ranked table.
10. Recommend the highest-priority shuttle stop.

Breaking the application into smaller functions makes
the code easier to develop, understand, test, and maintain.

### 2. Pattern Recognition

Merge Sort repeatedly applies the same operations to
different portions of the dataset.

During the division stage, each list is repeatedly
divided into two smaller halves until the lists contain
at most one element.

During the merging stage, the algorithm repeatedly
compares the current crowd count from each half.

The record with the larger crowd count is added to the
result, and the corresponding index is advanced.

This pattern continues until all records have been merged
into one sorted list.

### 3. Abstraction

The application represents each shuttle stop using only
two essential pieces of information:

- Shuttle stop name.
- Number of people waiting.

Information such as geographic coordinates, individual
passenger identities, shuttle schedules, and vehicle
capacity is excluded because it is not necessary for
demonstrating the sorting algorithm.

The graphical user interface displays coloured bars,
crowd counts, comparison messages, and final rankings.

Internal variables, memory operations, and recursive
function calls are not directly displayed to the user,
keeping the visualization beginner-friendly.

### 4. Algorithm Design

The application follows an input, processing, and
output structure.

**Input**

The user manually enters shuttle stop names and crowd
counts or generates a randomized dataset.

**Processing**

The application validates the input and converts it
into a list of tuples.

Merge Sort recursively divides the list into smaller
groups and merges the groups in descending order.

Intermediate sorting operations are recorded and
displayed through an animated visualization.

**Output**

The application displays:

- An interactive sorting visualization.
- A description of the current sorting operation.
- A final ranked table.
- A recommendation identifying the highest-priority
  shuttle stop.

### Data Types and Structures

The application uses a list of tuples to represent
the shuttle stop dataset.

Example:

```python
stops = [
    ("Stauffer Library", 32),
    ("West Campus", 24),
    ("Queen's Centre", 45),
    ("Kingston Hall", 10),
    ("University Avenue", 18)
]
```

Each tuple contains:

| Element | Data Type | Purpose |
|---|---|---|
| Shuttle stop name | String | Identifies the stop |
| Crowd count | Integer | Determines sorting priority |

Additional lists store intermediate sorting operations,
merged results, and the final ranking.

A set is used during input validation to identify
duplicate shuttle stop names.

### Application Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Enter or generate shuttle data]
    B --> C[Validate input]
    C --> D{Valid input?}
    D -- No --> E[Display error message]
    E --> B
    D -- Yes --> F[Create list of tuples]
    F --> G[Execute Merge Sort and record steps]
    G --> H[Display animated visualization]
    H --> I[Display final ranked table]
    I --> J{Highest crowd count is zero?}
    J -- Yes --> K[No additional shuttle needed]
    J -- No --> L[Recommend highest-ranked stop]
    K --> M([End])
    L --> M
```

### Merge Sort Algorithm Flowchart

```mermaid
flowchart TD
    A([Merge Sort]) --> B{Zero or one element?}
    B -- Yes --> C[Return list]
    B -- No --> D[Divide list into two halves]
    D --> E[Recursively sort left half]
    E --> F[Recursively sort right half]
    F --> G{Both halves have remaining items?}
    G -- Yes --> H[Compare current crowd counts]
    H --> I{Left count at least right count?}
    I -- Yes --> J[Append left item and advance index]
    I -- No --> K[Append right item and advance index]
    J --> G
    K --> G
    G -- No --> L[Append remaining items]
    L --> M[Return merged list]
```

---

## Algorithm Implementation

The application is divided into seven primary functions.

| Function | Description |
|---|---|
| merge_sort() | Recursively divides and sorts the dataset |
| merge() | Compares and merges smaller sorted groups |
| parse_input() | Validates input and creates a list of tuples |
| create_chart() | Generates the coloured bar visualization |
| generate_data() | Generates randomized crowd counts |
| run_simulation() | Executes sorting, animation, and recommendations |
| build_app() | Constructs the Gradio user interface |

### How Merge Sort Works

The algorithm first checks whether the list contains
zero or one element. If so, the list is already sorted
and is returned immediately.

Otherwise, the list is divided into two halves, and
Merge Sort is recursively applied to each half.

The merge function then compares the crowd counts
from both sorted halves.

The shuttle stop with the larger crowd count is
appended to the result, and its corresponding index
is advanced.

When one half has no remaining records, the remaining
records from the other half are appended.

The final result is a list of shuttle stops sorted
in descending order of crowd count.

### Stability

The merge function uses the following comparison:

```python
if left[i][1] >= right[j][1]:
```

When two crowd counts are equal, the record from the
left half is selected first.

This preserves the original relative ordering of
records with equal crowd counts, making the
implementation stable.

---

## Graphical User Interface

The graphical user interface was developed using
the Python Gradio library.

### Application Features

- Editable shuttle stop names and crowd counts.
- Random crowd count generation.
- Reset example button.
- Adjustable animation delay.
- Colour-coded sorting visualization.
- Written explanations of individual sorting steps.
- Final ranked table.
- Shuttle allocation recommendation.
- Input validation and helpful error messages.
- Stable ordering for equal crowd counts.

The interface is designed to be accessible to users
without prior knowledge of sorting algorithms.

---

## Steps to Run Locally

### Requirements

- Python 3
- Gradio
- Git, if cloning the repository

The required Python dependency is listed in
[requirements.txt](requirements.txt).

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd CISC121Assignment
```

### Step 2: Create a Virtual Environment

```bash
python3 -m venv .venv
```

### Step 3: Activate the Virtual Environment

For macOS or Linux:

```bash
source .venv/bin/activate
```

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
python app.py
```

### Step 6: Open the Application

Open the following URL in a web browser:

http://localhost:7860

### How to Use the Application

1. Enter shuttle stop names and crowd counts.
2. Use one shuttle stop per line.
3. Alternatively, select Generate Random Data.
4. Adjust the animation delay if desired.
5. Select Run Merge Sort.
6. Observe the splitting, comparison, and merging steps.
7. Review the final ranking and shuttle recommendation.

Example input:

```text
Stauffer Library, 32
West Campus, 24
Queen's Centre, 45
Kingston Hall, 10
University Avenue, 18
```

---

## Testing & Verification

The application was verified using manual browser testing
and Python's unittest framework.

Testing focused on algorithm correctness, input
validation, edge cases, and shuttle recommendations.

A total of 22 automated tests were executed successfully.

### Automated Test Summary

| Test Category | Passed | Total |
|---|---:|---:|
| Merge Sort algorithm | 8 | 8 |
| Input validation | 10 | 10 |
| Simulation and recommendations | 4 | 4 |
| **Total** | **22** | **22** |

**Automated test success rate: 100%**

### Merge Sort Tests

| Test Case | Expected Result | Actual Result |
|---|---|---|
| Unsorted data | Descending order | Passed |
| Already sorted data | Order unchanged | Passed |
| Reverse sorted data | Descending order | Passed |
| Equal crowd counts | Stable ordering | Passed |
| Single shuttle stop | Original stop returned | Passed |
| Empty list | Empty list returned | Passed |
| Zero crowd counts | Stable ranking | Passed |
| Built-in reference comparison | Matching results | Passed |

### Input Validation Tests

| Test Case | Expected Result | Actual Result |
|---|---|---|
| Valid input | Correct list of tuples | Passed |
| Negative count | Input rejected | Passed |
| Non-numeric count | Input rejected | Passed |
| Empty input | Input rejected | Passed |
| Duplicate stop names | Input rejected | Passed |
| Decimal count | Input rejected | Passed |
| Missing comma | Input rejected | Passed |
| Missing stop name | Input rejected | Passed |
| Count exceeding 10,000 | Input rejected | Passed |
| More than 20 stops | Input rejected | Passed |

### Simulation Tests

| Test Case | Expected Result | Actual Result |
|---|---|---|
| Highest crowd count | Correct stop recommended | Passed |
| All zero crowd counts | No extra shuttle needed | Passed |
| Equal highest counts | Tie explained | Passed |
| Invalid input | Error message displayed | Passed |

### Manual Test 1 — Original Dataset

The original dataset was entered into the application
to verify that Merge Sort correctly ranked the records.

| Shuttle Stop | Original Crowd Count |
|---|---:|
| Stauffer Library | 32 |
| West Campus | 24 |
| Queen's Centre | 45 |
| Kingston Hall | 10 |
| University Avenue | 18 |

Expected and actual ranking:

| Rank | Shuttle Stop | Crowd Count |
|---:|---|---:|
| 1 | Queen's Centre | 45 |
| 2 | Stauffer Library | 32 |
| 3 | West Campus | 24 |
| 4 | University Avenue | 18 |
| 5 | Kingston Hall | 10 |

Expected recommendation: Queen's Centre.

Result: Passed. The application produced the correct
descending ranking.

### Manual Test 2 — Randomized Dataset

A randomly generated dataset was tested to verify
that the application correctly handles different
crowd counts.

| Shuttle Stop | Generated Crowd Count |
|---|---:|
| Stauffer Library | 53 |
| West Campus | 62 |
| Queen's Centre | 72 |
| Kingston Hall | 67 |
| University Avenue | 31 |

Expected and actual ranking:

| Rank | Shuttle Stop | Crowd Count |
|---:|---|---:|
| 1 | Queen's Centre | 72 |
| 2 | Kingston Hall | 67 |
| 3 | West Campus | 62 |
| 4 | Stauffer Library | 53 |
| 5 | University Avenue | 31 |

Expected recommendation: Queen's Centre.

Result: Passed. The randomly generated dataset was
correctly sorted.

### Manual Test 3 — Invalid Crowd Count

Input:

```text
Stauffer Library, -10
West Campus, 25
```

Expected result: The application rejects the negative
crowd count and displays an error.

Actual result:

```text
Input error: Line 1: crowd count cannot be negative.
```

Result: Passed.

### Manual Test 4 — Sorting Visualization

The randomized dataset was used to observe the
intermediate sorting operations.

During step 16 of the simulation, the application
highlighted West Campus (62) and Kingston Hall (67)
in orange while comparing their crowd counts.

Expected result: The compared records are highlighted
and the comparison is described.

Actual result: Both records were highlighted correctly
and the corresponding comparison message was displayed.

Result: Passed.

### Running the Automated Tests

To execute all 22 automated tests:

```bash
python -m unittest test_app -v
```

To execute the tests and save their results:

```bash
python -m unittest test_app -v 2>&1 | tee test-results.txt
```

### Automated Testing Evidence

The automated test suite produced the following result:

```text
Ran 22 tests in 0.001s

OK
```

![Automated Test Results](screenshots/automated-tests.png)

*Figure 5: Successful execution of all 22 automated tests.*

The complete automated testing output is available in
[test-results.txt](test-results.txt).

---

## Project Structure

```text
CISC121Assignment/
├── app.py
├── requirements.txt
├── README.md
├── test_app.py
├── test-results.txt
├── .gitignore
└── screenshots/
    ├── successful-sort.png
    ├── merge-animation.png
    ├── random-data.png
    ├── invalid-input.png
    └── automated-tests.png
```

All shuttle stop data is generated within the application
or entered manually by the user. Therefore, no external
CSV or JSON dataset is required.

---

## Render Link

**Live application:** [TO BE ADDED AFTER DEPLOYMENT](https://cisc121assignment.onrender.com/)

**GitHub repository:** [YOUR_GITHUB_REPOSITORY_URL](https://github.com/pb-owen/CISC121Assignment)

---

## Limitations and Future Improvements

The application uses simulated crowd estimates rather
than live passenger data.

The recommendation is based solely on crowd count
and does not account for shuttle capacity, travel
distance, or transportation schedules.

Potential future improvements include:

- Integration with real-time shuttle crowd measurements.
- Importing shuttle stop data from CSV files.
- Adding pause and resume controls to the animation.
- Supporting multiple available shuttles.
- Incorporating travel distance and vehicle capacity
  into the shuttle allocation recommendation.

---

## Author & AI Acknowledgment

**Author:** Owen Pitcher-Bond

**Course:** CISC 121

**Institution:** Queen's University

**Term:** Fall 2026

### AI Acknowledgment

OpenAI ChatGPT was used to assist with algorithm development, Python
Gradio interface development, documentation verification, and troubleshooting.

I set up the project environment, implemented the
troubleshooting fixes in VS Code, executed the application,
performed manual testing, captured screenshots, and
created the automated test suite to verify the application's
functionality.

### References

- CISC 121 Project Guidelines, Fall 2026,
  Queen's University.
- Python documentation: https://docs.python.org/3/
- Gradio documentation: https://www.gradio.app/docs
- Mermaid documentation: https://mermaid.js.org/
- OpenAI ChatGPT: https://chatgpt.com/
