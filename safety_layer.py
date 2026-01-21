def check_voltage_safety(datasheet_limits, schematic_values):
    """
    Compares schematic voltage with datasheet limits
    using a mandatory 10% safety margin.
    """
    results = []

    vcc_max = datasheet_limits.get("VCC_MAX")

    if vcc_max is None:
        results.append("Insufficient Data: VCC_MAX not found in datasheet")
        return results

    safe_limit = vcc_max * 0.9  # 10% derating

    schematic_vcc = schematic_values.get("VCC")

    if schematic_vcc is None:
        results.append("Insufficient Data: VCC not found in schematic")
        return results

    if schematic_vcc > safe_limit:
        results.append(
            f"Violation: VCC={schematic_vcc}V exceeds safe limit {safe_limit}V"
        )
    else:
        results.append(
            f"OK: VCC={schematic_vcc}V is within safe limit {safe_limit}V"
        )

    return results
