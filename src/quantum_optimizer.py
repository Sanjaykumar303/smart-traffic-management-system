# quantum_optimizer.py

def optimize_traffic(lane_weights, waiting_times):

    cycle_time = 120

    priority_scores = {}

    for lane in lane_weights:

        weight = lane_weights[lane]
        wait = waiting_times[lane]

        priority = weight + (wait * 0.5)

        priority_scores[lane] = priority

    total_priority = sum(priority_scores.values())

    signal_times = {}

    for lane, score in priority_scores.items():

        if total_priority == 0:
            signal_times[lane] = 0
        else:
            signal_times[lane] = round((score / total_priority) * cycle_time)

    sorted_lanes = sorted(signal_times.items(),
                          key=lambda x: x[1],
                          reverse=True)

    return sorted_lanes