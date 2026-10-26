import argparse
import sys
import os
from tabulate import tabulate
from .db import (
    DEFAULT_DB_PATH,
    get_all_frameworks,
    get_controls_by_framework,
    get_mapping_stats
)
from .mapper import CrossFrameworkMapper
from .search import ControlSearchEngine
from .evaluator import LocalRAGGapAssessor
from .reporter import AuditReporter

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="GRC Control Cross-Mapper & Local RAG Gap Assessor (ISO 27001, NIST CSF 2.0, SOC 2, DORA)"
    )
    subparsers = parser.add_subparsers(dest="command", help="Available subcommands")

    # Command: map
    map_p = subparsers.add_parser("map", help="Lookup cross-framework mappings for a specific control ID")
    map_p.add_argument("control_id", help="Control ID (e.g. ISO-A.5.15, NIST-PR.AA-05, SOC2-CC6.1, DORA-Art.9)")

    # Command: search
    search_p = subparsers.add_parser("search", help="Search controls across all frameworks by keyword or topic")
    search_p.add_argument("query", help="Search terms (e.g. 'access control', 'encryption', 'incident')")
    search_p.add_argument("--framework", "-f", help="Filter by framework (ISO27001, NIST_CSF_V2, SOC2_TSC, DORA)")
    search_p.add_argument("--limit", "-l", type=int, default=10, help="Maximum results to return")

    # Command: assess
    assess_p = subparsers.add_parser("assess", help="Run local RAG gap assessment against a policy file or text")
    assess_p.add_argument("--policy", "-p", required=True, help="Path to policy file or raw text string")
    assess_p.add_argument("--name", "-n", default="Corporate Security Policy", help="Descriptive name of the policy")
    assess_p.add_argument("--output", "-o", choices=["markdown", "json", "terminal"], default="terminal", help="Output format")
    assess_p.add_argument("--save", "-s", help="Save output to specified file path")
    assess_p.add_argument("--offline", action="store_true", help="Force fast deterministic rule-based evaluation without calling Ollama")

    # Command: stats
    subparsers.add_parser("stats", help="Display framework and mapping database statistics")

    # Command: frameworks
    subparsers.add_parser("frameworks", help="List all supported GRC frameworks and control counts")

    return parser

def main():
    parser = build_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    if args.command == "map":
        mapper = CrossFrameworkMapper()
        cw = mapper.get_crosswalk(args.control_id)
        if not cw:
            print(f"Error: Control '{args.control_id}' not found in database.")
            sys.exit(1)
        print(AuditReporter.crosswalk_to_terminal(cw))

    elif args.command == "search":
        search_engine = ControlSearchEngine()
        results = search_engine.search(args.query, framework_id=args.framework, limit=args.limit)
        if not results:
            print(f"No controls found matching query: '{args.query}'")
            return
        
        table_rows = []
        for ctrl, score in results:
            table_rows.append([
                ctrl.control_id,
                ctrl.framework_id,
                ctrl.category,
                ctrl.title,
                round(score, 1)
            ])
        print(f"\nFound {len(results)} controls matching '{args.query}':\n")
        print(tabulate(table_rows, headers=["Control ID", "Framework", "Category", "Title", "Relevance"], tablefmt="grid"))

    elif args.command == "assess":
        policy_text = args.policy
        if os.path.exists(args.policy):
            with open(args.policy, "r", encoding="utf-8", errors="ignore") as f:
                policy_text = f.read()

        assessor = LocalRAGGapAssessor(force_offline=args.offline)
        mode_str = "offline deterministic engine" if args.offline else "local Ollama LLM / deterministic fallback"
        print(f"Running compliance gap assessment on: '{args.name}' using {mode_str}...")
        report = assessor.assess_policy(policy_text=policy_text, policy_name=args.name)

        if args.output == "markdown":
            formatted = AuditReporter.to_markdown(report)
        elif args.output == "json":
            formatted = AuditReporter.to_json(report)
        else: # terminal
            formatted = AuditReporter.to_markdown(report)

        if args.save:
            with open(args.save, "w", encoding="utf-8") as f:
                f.write(formatted)
            print(f"Audit report saved to: {args.save}")
        else:
            print("\n" + formatted)

    elif args.command == "stats":
        stats = get_mapping_stats()
        print("\n=== GRC CONTROL CROSS-MAPPER DATABASE METRICS ===")
        print(f"Total Frameworks: {stats['total_frameworks']}")
        print(f"Total Controls:   {stats['total_controls']}")
        print(f"Total Cross-Walk Mappings: {stats['total_mappings']}")
        print("\nControls per Framework:")
        for fw, cnt in stats["controls_per_framework"].items():
            print(f"  - {fw}: {cnt} controls")
        print("\nMappings per Relationship Type:")
        for mt, cnt in stats["mappings_per_type"].items():
            print(f"  - {mt}: {cnt} mappings")

    elif args.command == "frameworks":
        fws = get_all_frameworks()
        table_rows = []
        for f in fws:
            table_rows.append([f.framework_id, f.name, f.version, f.authority])
        print("\nSupported GRC Frameworks:\n")
        print(tabulate(table_rows, headers=["Framework ID", "Name", "Version", "Authority"], tablefmt="grid"))

if __name__ == "__main__":
    main()
