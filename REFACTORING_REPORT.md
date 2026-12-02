# Refactoring Report: Workout Report Module

Module: `fitness_app/report.py`

The first version of the workout report was written quickly to make it work, with unit tests in `fitness_app/test_report.py`. This report documents the design smells found in it and the SOLID principles used to fix them. The tests stayed green after every change.

## Task 1: Identifying Design Smells

While reviewing the `build_report` function in `fitness_app/report.py`, I identified two main design smells: Opacity and Needless Repetition. Variable names such as `t`, `c` and `r` do not clearly explain their purpose, making the code difficult to understand. Accessing data through expressions such as `r[i][2]` also requires the developer to check the original list structure to understand what the value represents. The numbers `1.0`, `0.3` and `2.5` are used without any name or explanation. Another problem is the repeated calorie calculation, which uses almost identical formulas with different coefficients. These issues make the code harder to read and maintain. A developer unfamiliar with the function would need additional time to understand its logic before making changes, increasing the risk of introducing errors.

### Before: original code

```python
def build_report(w, kg, f):
    t = 0
    c = 0
    r = []
    for x in w:
        n = x.activity_type.name
        if n == "Running":
            k = float(x.distance_km) * kg * 1.0
        elif n == "Cycling":
            k = float(x.distance_km) * kg * 0.3
        elif n == "Swimming":
            k = float(x.distance_km) * kg * 2.5
        else:
            raise ValueError("bad type " + n)
        t = t + float(x.distance_km)
        c = c + k
        r.append([str(x.activity_date), n, float(x.distance_km), round(k)])
    if f == "text":
        s = "Workouts: " + str(len(r)) + "\n"
        s = s + "Total distance: " + str(round(t, 2)) + " km\n"
        s = s + "Total calories: " + str(round(c)) + " kcal"
        return s
    elif f == "csv":
        s = "date,activity,distance_km,calories\n"
        for i in range(len(r)):
            s = s + r[i][0] + "," + r[i][1] + "," + str(r[i][2]) + ","
            s = s + str(r[i][3]) + "\n"
        return s
    elif f == "json":
        d = []
        for i in range(len(r)):
            d.append({"date": r[i][0], "activity": r[i][1],
                      "distance_km": r[i][2], "calories": r[i][3]})
        return json.dumps(d)
    else:
        raise ValueError("bad format " + f)
```

### Before: pylint result

Score: 8.82/10. Messages: missing function docstring (C0116), unnecessary `elif` after `return` (R1705), and iterating with `range(len(...))` instead of `enumerate` (C0200, twice).

## Tasks 2 to 4: After the Refactoring

| Problem found | Principle or rule applied | Change made |
|---------------|---------------------------|-------------|
| One function both calculated totals and formatted the output, so it had two reasons to change | Single Responsibility Principle (SRP) | Split into `estimate_calories` and `summarise_workouts` (calculation) and separate exporters (presentation); `build_report` only connects them |
| Adding a new export format meant editing an `if/elif` chain in the core function (Rigidity) | Open-Closed Principle (OCP) | An abstract `Exporter` class with `TextExporter`, `CsvExporter` and `JsonExporter`; a new format is a new class plus one entry in `EXPORTERS` |
| Single-letter names and list indexes such as `r[i][2]` (Opacity) | Boy Scout Rule | Clear names such as `total_distance_km` and `weight_kg`; rows stored as a `WorkoutRow` dataclass, so the code reads `row.distance_km` |
| Unexplained numbers `1.0`, `0.3` and `2.5` (Opacity) | Boy Scout Rule | Named constant `KCAL_PER_KG_PER_KM` with a comment |
| The calorie formula was written three times (Needless Repetition) | Boy Scout Rule | One formula in `estimate_calories` |
| Vague error messages such as "bad type" | Boy Scout Rule | Clear messages such as "Unknown activity type: Yoga" |

### After: pylint result

Score: 10.00/10 (before: 8.82/10). The exporter classes intentionally have one method each, because each one is an interchangeable strategy for one format, so the `too-few-public-methods` check is disabled in the module with a comment explaining why.

### Tests

All nine unit tests passed after each refactoring step, which shows that the external behaviour of `build_report` did not change.

## Task 5: Reduction in Opacity

After refactoring, I believe the code communicates its purpose much more clearly. Names such as `estimate_calories`, `summarise_workouts` and `total_distance_km` explain what the code does without requiring further investigation. Using `row.distance_km` instead of `r[i][2]` makes accessing data easier to understand. The calculation coefficients now have meaningful names and comments, and every function and class has a docstring. The calorie calculation is also located in one place. These improvements reduce the mental gymnastics required by the next developer, allowing them to understand and modify the code without spending unnecessary time interpreting its logic.

## Reflection Questions

### 1. Why is it better to refactor code in "tiny transformations" during every iteration rather than waiting for a "Big Bang" cleanup at the end of the project?

During today's exercise, I refactored the code in small steps, first applying SRP and then OCP. I ran the tests after each transformation, and all nine tests passed on three separate occasions. If a test had failed, I could have easily identified which change caused the problem. Making many changes at once would make finding errors more difficult and time-consuming. Waiting until the end of the project also allows technical debt to accumulate, making each new feature harder to implement. As mentioned in the lecture, "Teams don't clean up at the end; they keep code clean every hour". I believe regular refactoring is a more effective approach.

### 2. How does applying the Open-Closed Principle (OCP) help your team "harness change for the customer's competitive advantage" in future sprints?

After applying OCP to FitnessTracker, adding a new export format, such as Markdown or PDF, would only require a new class and one additional entry in `EXPORTERS`. I would not need to modify `build_report`, the calculation logic or the existing export formats. The existing tests would help confirm that previous functionality still works. This reduces the risk of introducing errors and makes new customer requirements easier to implement. Different developers could also work on separate exporters with fewer conflicts. As a result, the customer could receive new functionality in the next sprint rather than waiting for significant changes to the existing code.

Sources: Week 8 and Week 12 lecture slides; Martin (2013).
