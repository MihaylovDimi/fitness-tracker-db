"""Workout report for the FitnessTracker."""
import json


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
