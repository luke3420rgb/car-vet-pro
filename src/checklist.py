def build_ppi_checklist(
    make: str,
    model: str,
    mileage: int,
    rust_belt_history: bool = True,
    is_hybrid_or_etorque: bool = False,
) -> dict[str, list[str]]:
    checklist = {
        "General & History": [
            "Verify VIN on dashboard, door jamb, and frame matches title/CARFAX.",
            "Scan all OBD-II modules for stored or pending fault codes.",
            "Confirm all open NHTSA recalls have parts available at local dealer.",
        ],
        "Tires, Brakes & Suspension": [
            f"Measure tread depth on all tires (including spare) at {mileage:,} miles.",
            "Check brake pad thickness and rotor lip wear.",
            "Highway test drive (65+ mph) over bumps to check alignment and steering play.",
        ],
    }

    if rust_belt_history:
        checklist["Rust & Corrosion Audit"] = [
            "Inspect frame rails, crossmembers, and weld seams for structural rust.",
            "Check aluminum body panels/hinges (doors, hood, tailgate) for galvanic paint bubbling.",
            "Inspect brake lines, fuel lines, and exhaust hangers for heavy scaling.",
        ]

    if is_hybrid_or_etorque:
        checklist["Mild-Hybrid / eTorque System"] = [
            "Listen for bearing whine from belt-starter generator at idle.",
            "Inspect underbody 48V battery pack skid plate for impact dents or water intrusion.",
            "Test Auto Start/Stop transitions for smooth restart.",
        ]

    if make.upper() == "JEEP" and "WRANGLER" in model.upper():
        checklist["Jeep Wrangler 4x4 Specifics"] = [
            "Engage 4H and 4L on loose gravel; verify smooth transfer case shifting.",
            "Test front/rear electronic lockers and electronic sway-bar disconnect (Rubicon).",
            "Check windshield seal for water leaks and verify ADAS camera calibration if replaced.",
        ]

    return checklist
