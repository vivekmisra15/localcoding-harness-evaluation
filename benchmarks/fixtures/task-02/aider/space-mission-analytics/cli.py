import argparse
from mission_data import load_missions
from mission_filter import filter_missions, summarize_missions

def main():
    parser = argparse.ArgumentParser(description='Space Mission Analytics')
    subparsers = parser.add_subparsers(dest='command')

    list_parser = subparsers.add_parser('list', help='List all missions')
    list_parser.set_defaults(func=list_missions)

    count_parser = subparsers.add_parser('count', help='Count all missions')
    count_parser.set_defaults(func=count_missions)

    summary_parser = subparsers.add_parser('summary', help='Summarize missions')
    summary_parser.add_argument('--agency', help='Filter by agency')
    summary_parser.add_argument('--status', help='Filter by status')
    summary_parser.set_defaults(func=summary_missions)

    args = parser.parse_args()
    args.func(args)

def list_missions(args):
    missions = load_missions()
    for mission in missions:
        print(mission)

def count_missions(args):
    missions = load_missions()
    print(f"Total missions: {len(missions)}")

def summary_missions(args):
    missions = load_missions()
    filtered_missions = filter_missions(missions, agency=args.agency, status=args.status)
    summary = summarize_missions(filtered_missions)
    print(f"Matching missions: {summary['matching_missions']}")
    print(f"Successful missions: {summary['successful_missions']}")
    print(f"Success rate: {summary['success_rate']:.1f}%")

if __name__ == '__main__':
    main()
