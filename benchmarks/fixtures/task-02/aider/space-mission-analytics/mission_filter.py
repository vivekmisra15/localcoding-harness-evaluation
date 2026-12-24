from mission_data import Mission

def filter_missions(missions, agency=None, status=None):
    filtered_missions = []
    for mission in missions:
        if agency and agency.lower() != mission.agency.lower():
            continue
        if status and status.lower() != mission.status.lower():
            continue
        filtered_missions.append(mission)
    return filtered_missions

def summarize_missions(missions):
    total_missions = len(missions)
    successful_missions = sum(1 for mission in missions if mission.status.lower() == 'success')
    success_rate = (successful_missions / total_missions) * 100 if total_missions > 0 else 0
    return {
        'matching_missions': total_missions,
        'successful_missions': successful_missions,
        'success_rate': success_rate
    }
