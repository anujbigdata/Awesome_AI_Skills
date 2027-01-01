#!/usr/bin/env python3
"""Render an Android instrumentation JaCoCo XML report as an Android-Studio-style table.

Usage:
    python3 render_coverage.py <report.xml> --module :feature:notes
    python3 render_coverage.py <report.xml> --module :app --package com.example.auth
"""

import argparse
import sys
import xml.etree.ElementTree as ET

COUNTERS = [("CLASS", "Class"), ("METHOD", "Method"), ("LINE", "Line"), ("BRANCH", "Branch")]


def aggregate(nodes):
    """Sum JaCoCo counters across one or more XML nodes."""
    totals = {counter_type: [0, 0] for counter_type, _ in COUNTERS}
    seen = set()
    for node in nodes:
        for counter in node.findall("counter"):
            counter_type = counter.get("type")
            if counter_type not in totals:
                continue
            seen.add(counter_type)
            missed = int(counter.get("missed", "0"))
            covered = int(counter.get("covered", "0"))
            totals[counter_type][0] += covered
            totals[counter_type][1] += missed + covered
    result = {}
    for counter_type, _ in COUNTERS:
        covered, total = totals[counter_type]
        if counter_type not in seen:
            result[counter_type] = (None, 0, 0)
        else:
            percent = (covered / total * 100.0) if total else None
            result[counter_type] = (percent, covered, total)
    return result


def top_level_class(jacoco_name):
    """Fold nested and synthetic classes into their top-level class name."""
    return jacoco_name.split("/")[-1].split("$")[0]


def format_metrics(metrics):
    """Render the four counters as 'Class 100%  Method 92%  Line 88%  Branch 75%'."""
    cells = []
    for counter_type, label in COUNTERS:
        percent, _, _ = metrics[counter_type]
        value = f"{percent:3.0f}%" if percent is not None else " n/a"
        cells.append(f"{label} {value}")
    return "  ".join(cells)


def readable_package(jacoco_name):
    """'com/example/feature/notes' -> 'com.example.feature.notes'."""
    return jacoco_name.replace("/", ".") if jacoco_name else "(default package)"


def main():
    parser = argparse.ArgumentParser(
        description="Render JaCoCo instrumentation coverage XML as an Android-Studio-style table."
    )
    parser.add_argument("xml", help="Path to the JaCoCo report.xml / coverage.xml")
    parser.add_argument("--module", required=True, help="Module label to print, e.g. :feature:notes")
    parser.add_argument(
        "--package",
        action="append",
        default=[],
        help="Limit class detail to packages containing this substring (repeatable).",
    )
    args = parser.parse_args()

    try:
        tree = ET.parse(args.xml)
    except FileNotFoundError:
        print(
            f"No coverage XML at {args.xml}.\n"
            "Did createDebugAndroidTestCoverageReport run for this module, and does it "
            "have instrumentation tests (src/androidTest or androidDeviceTest)?",
            file=sys.stderr,
        )
        return 1
    except ET.ParseError as error:
        print(f"Could not parse {args.xml}: {error}", file=sys.stderr)
        return 1

    report = tree.getroot()
    module_metrics = aggregate([report])
    print(f"MODULE {args.module}  —  {format_metrics(module_metrics)}")

    if module_metrics["LINE"][2] == 0:
        print("  (no covered classes — the .ec execution data was empty or all classes were excluded)")
        return 0

    packages = sorted(report.findall("package"), key=lambda node: node.get("name", ""))
    for package in packages:
        package_name = package.get("name", "")
        readable = readable_package(package_name)
        if args.package and not any(needle in readable for needle in args.package):
            continue

        print()
        print(f"  {readable}")
        print(f"    {format_metrics(aggregate([package]))}")

        groups = {}
        for clazz in package.findall("class"):
            groups.setdefault(top_level_class(clazz.get("name", "")), []).append(clazz)
        for class_label in sorted(groups):
            metrics = aggregate(groups[class_label])
            print(f"      {class_label:<32}  {format_metrics(metrics)}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
