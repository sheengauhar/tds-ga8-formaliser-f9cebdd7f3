"""Reproducible Z3 model for TDS GA8 instance FG-F9CEBDD7F3."""
from z3 import If, Int, Optimize, Or, Sum, sat

INSTANCE = "FG-F9CEBDD7F3"
DATA = {'_warning': 'STALE SNAPSHOT -- exported before exemptions (Section G) were applied. The brief '
             'governs.',
 'machines': ['M1', 'M2', 'M3', 'M4', 'M5', 'M6'],
 'jobs': ['J1',
          'J2',
          'J3',
          'J4',
          'J5',
          'J6',
          'J7',
          'J8',
          'J9',
          'J10',
          'J11',
          'J12',
          'J13',
          'J14',
          'J15',
          'J16',
          'J17',
          'J18'],
 'capacity': 4,
 'cost': {'J1': {'M1': 8, 'M2': 12, 'M3': 1, 'M4': 12, 'M5': 8, 'M6': 10},
          'J2': {'M1': 9, 'M2': 9, 'M3': 9, 'M4': 10, 'M5': 2, 'M6': 13},
          'J3': {'M1': 1, 'M2': 13, 'M3': 9, 'M4': 10, 'M5': 10, 'M6': 7},
          'J4': {'M1': 10, 'M2': 7, 'M3': 10, 'M4': 8, 'M5': 11, 'M6': 2},
          'J5': {'M1': 11, 'M2': 12, 'M3': 10, 'M4': 7, 'M5': 1, 'M6': 8},
          'J6': {'M1': 10, 'M2': 13, 'M3': 7, 'M4': 2, 'M5': 8, 'M6': 9},
          'J7': {'M1': 10, 'M2': 1, 'M3': 7, 'M4': 8, 'M5': 7, 'M6': 9},
          'J8': {'M1': 1, 'M2': 8, 'M3': 12, 'M4': 11, 'M5': 8, 'M6': 12},
          'J9': {'M1': 1, 'M2': 13, 'M3': 12, 'M4': 8, 'M5': 11, 'M6': 11},
          'J10': {'M1': 11, 'M2': 7, 'M3': 8, 'M4': 11, 'M5': 11, 'M6': 3},
          'J11': {'M1': 13, 'M2': 7, 'M3': 11, 'M4': 1, 'M5': 8, 'M6': 7},
          'J12': {'M1': 11, 'M2': 3, 'M3': 9, 'M4': 9, 'M5': 7, 'M6': 11},
          'J13': {'M1': 1, 'M2': 13, 'M3': 7, 'M4': 13, 'M5': 13, 'M6': 2},
          'J14': {'M1': 1, 'M2': 13, 'M3': 11, 'M4': 13, 'M5': 10, 'M6': 7},
          'J15': {'M1': 12, 'M2': 10, 'M3': 13, 'M4': 3, 'M5': 11, 'M6': 13},
          'J16': {'M1': 7, 'M2': 10, 'M3': 2, 'M4': 10, 'M5': 7, 'M6': 8},
          'J17': {'M1': 9, 'M2': 1, 'M3': 10, 'M4': 7, 'M5': 8, 'M6': 10},
          'J18': {'M1': 12, 'M2': 10, 'M3': 1, 'M4': 9, 'M5': 12, 'M6': 12}},
 'eligibility': {'J1': ['M1', 'M3', 'M6'],
                 'J2': ['M2', 'M3', 'M4', 'M5'],
                 'J3': ['M1', 'M3', 'M5', 'M6'],
                 'J4': ['M1', 'M3', 'M4', 'M6'],
                 'J5': ['M2', 'M5', 'M6'],
                 'J6': ['M2', 'M4', 'M5'],
                 'J7': ['M2', 'M6'],
                 'J8': ['M1', 'M5'],
                 'J9': ['M5', 'M6'],
                 'J10': ['M3', 'M4', 'M5', 'M6'],
                 'J11': ['M1', 'M3', 'M4'],
                 'J12': ['M1', 'M2', 'M4', 'M5'],
                 'J13': ['M1', 'M6'],
                 'J14': ['M1', 'M5', 'M6'],
                 'J15': ['M1', 'M2', 'M4'],
                 'J16': ['M1', 'M3', 'M4'],
                 'J17': ['M2', 'M3', 'M4'],
                 'J18': ['M2', 'M3', 'M4']},
 'conflicts': [['J1', 'J9'], ['J11', 'J3'], ['J13', 'J9'], ['J17', 'J8'], ['J1', 'J8']],
 'precedence': [['J17', 'J11'], ['J3', 'J15'], ['J14', 'J2'], ['J9', 'J17']],
 'exact_cardinality': {'line': 'M2', 'count': 3},
 'objective_target': 29}
JOBS = ["J1", "J2", "J3", "J4", "J5", "J6", "J7", "J8", "J9", "J10", "J11", "J12", "J13", "J14", "J15", "J16", "J17", "J18"]
LINES = ["M1", "M2", "M3", "M4", "M5", "M6"]
rank = {line: i + 1 for i, line in enumerate(LINES)}

# Section G overrides the stale export and restores J9's Section B eligibility on M1.
eligible = {job: list(lines) for job, lines in DATA["eligibility"].items()}
eligible["J9"] = ["M1", "M5", "M6"]
where = {job: Int(job) for job in JOBS}
solver = Optimize()
for job in JOBS:
    solver.add(Or(*[where[job] == rank[line] for line in eligible[job]]))
for line in LINES:
    count = Sum([If(where[j] == rank[line], 1, 0) for j in JOBS])
    solver.add(count <= DATA["capacity"])
solver.add(Sum([If(where[j] == rank["M2"], 1, 0) for j in JOBS]) == 3)
for a, b in DATA["conflicts"]:
    solver.add(where[a] != where[b])
for higher, lower in DATA["precedence"]:
    solver.add(where[higher] < where[lower])
cost = Sum([Sum([If(where[j] == rank[m], DATA["cost"][j][m], 0) for m in LINES]) for j in JOBS])
solver.add(cost <= DATA["objective_target"])
solver.minimize(cost)
assert solver.check() == sat
model = solver.model()
assignment = {job: LINES[model.eval(where[job]).as_long() - 1] for job in JOBS}
objective = sum(DATA["cost"][job][line] for job, line in assignment.items())
print({"instance": INSTANCE, "assignment": assignment, "objective": objective})
