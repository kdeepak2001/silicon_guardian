def generate_report(safety_results):
    """
    Generates a simple hardware audit report
    from safety check results.
    """
    report_lines = []
    report_lines.append("SILICON-GUARDIAN HARDWARE AUDIT REPORT")
    report_lines.append("-----------------------------------")

    for result in safety_results:
        report_lines.append(result)

    return "\n".join(report_lines)
