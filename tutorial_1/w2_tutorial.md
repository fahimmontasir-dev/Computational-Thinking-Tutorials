# TUTORIAL 1: MOVIE THEATER ADMISSION SYSTEM

## 1. Identify the Components

### 1.1 Inputs

The system requires three inputs:

- `age`: The user's age.
- `accompanied_by_adult`: Whether the user is accompanied by an adult (True/False).
- `valid_ticket`: Whether the user has a valid ticket (True/False).

### 1.2 Process

The system checks the following conditions:

1. Check whether the user is 13 years old or older.
2. Check whether the user is accompanied by an adult.
3. Check whether the user has a valid ticket.
4. Use logical operators OR and AND to determine admission eligibility.

**Logical Expression:**

`Admission = (Age >= 13 OR Accompanied_By_Adult) AND Valid_Ticket`

A person must either be at least 13 years old or accompanied by an adult. However, everyone must have a valid ticket.

### 1.3 Output

The system displays one of two results:

- Admission Allowed
- Admission Denied

## 2. Design the Algorithm

### 2.1 Flowchart

The flowchart represents the admission process:

1. Start.
2. Enter the user's age.
3. Check whether the user is accompanied by an adult.
4. Check whether the user has a valid ticket.
5. Evaluate the admission conditions.
6. Display the admission result.
7. End.

### 2.2 Truth Table

Let:

- A = User is 13 years old or older.
- B = User is accompanied by an adult.
- C = User has a valid ticket.
- Y = Admission result.

| A | B | C | A OR B | Y = (A OR B) AND C |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 | 1 |
| 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 1 |

**Note:** 1 = True, 0 = False.

### 2.3 Step-by-Step Algorithm

1. Start the program.
2. Ask the user to enter their age.
3. Ask whether they are accompanied by an adult.
4. Ask whether they have a valid ticket.
5. Check if the user is at least 13 years old OR accompanied by an adult.
6. Check whether the user has a valid ticket.
7. If both conditions are satisfied, display "Admission Allowed".
8. Otherwise, display "Admission Denied".
9. Stop the program.

### 2.4 Pseudocode

```text
START

INPUT age
INPUT accompanied_by_adult
INPUT valid_ticket

IF (age >= 13 OR accompanied_by_adult = TRUE)
   AND valid_ticket = TRUE THEN

    DISPLAY "Admission Allowed"

ELSE

    DISPLAY "Admission Denied"

END IF

STOP
```

## 3. Evaluate Expression

### 3.1 Test with Input Samples

| Test | Age | Accompanied by Adult? | Valid Ticket? | Expected Output |
|---|---:|---|---|---|
| 1 | 15 | No | Yes | Admission Allowed |
| 2 | 10 | Yes | Yes | Admission Allowed |
| 3 | 10 | No | Yes | Admission Denied |
| 4 | 15 | No | No | Admission Denied |
| 5 | 10 | Yes | No | Admission Denied |

These test cases demonstrate that a valid ticket is compulsory for everyone, regardless of age or adult supervision.

## Conclusion

The movie theater admission system uses logical operators AND and OR to determine whether a person is eligible to enter.

The truth table and test cases demonstrate that a person must either be at least 13 years old or accompanied by an adult, and everyone must have a valid ticket.