from datasheet_layer import extract_datasheet_limits
from schematic_layer import read_schematic_values
from safety_layer import check_voltage_safety
from report_layer import generate_report


def main():
    datasheet_limits = extract_datasheet_limits()
    schematic_values = read_schematic_values()

    safety_results = check_voltage_safety(
        datasheet_limits,
        schematic_values
    )

    report = generate_report(safety_results)
    print(report)


if __name__ == "__main__":
    main()
