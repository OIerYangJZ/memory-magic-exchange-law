import csv
import sys


def numerical_table():
    output = csv.writer(sys.stdout, lineterminator="\n")
    output.writerow(("tag", "test", "parameters", "quantity", "value"))

    def emit(test, parameters, **quantities):
        case = ",".join(f"{key}={value}" for key, value in parameters.items())
        for key, value in quantities.items():
            output.writerow(("[NUMERICAL]", test, case, key, value))

    return emit
