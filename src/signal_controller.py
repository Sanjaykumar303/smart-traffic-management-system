from quantum_optimizer import optimize_traffic
from traffic_ui import show_signal_cycle
from dashboard import show_dashboard


def generate_signal(lane_weights, waiting_times, emergency_lane=None):

    if emergency_lane:

        print("\nEmergency Vehicle Detected 🚑\n")

        signal_cycle = [(emergency_lane,60)]

        for lane in lane_weights:

            if lane == emergency_lane:
                print(f"{lane} → GREEN (Priority Signal)")
            else:
                print(f"{lane} → RED")

    else:

        signal_cycle = optimize_traffic(lane_weights, waiting_times)

        print("\nQuantum Optimized Traffic Signal Cycle\n")

        for lane, time in signal_cycle:
            print(f"{lane} → GREEN ({time}s)")

    # Show UI simulation
    show_signal_cycle(signal_cycle)

    # Show dashboard
    show_dashboard(lane_weights, waiting_times, signal_cycle)