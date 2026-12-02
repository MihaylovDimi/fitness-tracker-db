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
