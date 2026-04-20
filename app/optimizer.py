from typing import List
from app.models import Order, Truck


class OptimizationResult:
    def __init__(self):
        self.best_mask = 0
        self.best_payout = 0


def optimize_load(truck: Truck, orders: List[Order]):
    if not orders:
        return build_empty_result(truck)

    # Pre-filter: same lane
    base_origin = orders[0].origin
    base_destination = orders[0].destination

    filtered = [
        o for o in orders
        if o.origin == base_origin and o.destination == base_destination
    ]

    n = len(filtered)
    best_mask = 0
    best_payout = 0

    for mask in range(1 << n):
        total_weight = 0
        total_volume = 0
        total_payout = 0
        hazmat_flag = None
        valid = True

        for i in range(n):
            if mask & (1 << i):
                o = filtered[i]

                # Hazmat constraint
                if hazmat_flag is None:
                    hazmat_flag = o.is_hazmat
                elif hazmat_flag != o.is_hazmat:
                    valid = False
                    break

                total_weight += o.weight_lbs
                if total_weight > truck.max_weight_lbs:
                    valid = False
                    break

                total_volume += o.volume_cuft
                if total_volume > truck.max_volume_cuft:
                    valid = False
                    break

                total_payout += o.payout_cents

        if valid and total_payout > best_payout:
            best_payout = total_payout
            best_mask = mask

    return build_response(truck, filtered, best_mask, best_payout)


def build_empty_result(truck: Truck):
    return {
        "truck_id": truck.id,
        "selected_order_ids": [],
        "total_payout_cents": 0,
        "total_weight_lbs": 0,
        "total_volume_cuft": 0,
        "utilization_weight_percent": 0,
        "utilization_volume_percent": 0,
    }


def build_response(truck, orders, mask, payout):
    selected = []
    total_weight = 0
    total_volume = 0

    for i in range(len(orders)):
        if mask & (1 << i):
            o = orders[i]
            selected.append(o.id)
            total_weight += o.weight_lbs
            total_volume += o.volume_cuft

    return {
        "truck_id": truck.id,
        "selected_order_ids": selected,
        "total_payout_cents": payout,
        "total_weight_lbs": total_weight,
        "total_volume_cuft": total_volume,
        "utilization_weight_percent": round(100 * total_weight / truck.max_weight_lbs, 2),
        "utilization_volume_percent": round(100 * total_volume / truck.max_volume_cuft, 2),
    }